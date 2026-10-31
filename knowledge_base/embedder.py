"""Single source of truth for dense embedding — model registry + encode idiom.

Index-time (remote GPU) and query-time (Mac) MUST encode identically or the vector
spaces mismatch. Different model families expose different query/passage idioms:

  - Jina (v3/v5):  model.encode(texts, task="retrieval.query"|"retrieval.passage")
  - Qwen3 / Gemma: model.encode_query(texts) / model.encode_document(texts)
    (last-token and mean pooling respectively; both expose the query/doc prompts)

Footgun this prevents: Qwen3 SILENTLY accepts a `task=` kwarg and ignores it — so a
naive `encode(..., task=...)` path would embed Qwen3 queries with no query prompt and
nobody would error. Keying the idiom off the model id makes that impossible.

This module is intentionally dependency-light (no .config import) so it can be rsync'd
to the GPU box alongside the standalone indexer and stay byte-identical to the package.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer

# model id -> {dim, idiom}. idiom selects the query/passage encode call.
# The "::raw" variants are the late-chunking experiment's consistent space: query +
# passage both raw mean-pool of transformer token embeddings (no prompt/task), so a
# naive-raw index and a late-chunk index share one query encoder. The base model is
# loaded by stripping "::raw".
EMBEDDING_REGISTRY: dict[str, dict] = {
    "google/embeddinggemma-2": {"dim": 768, "idiom": "gemma2-prompts"},
    "google/embeddinggemma-2::256": {"dim": 256, "idiom": "gemma2-prompts"},
    "jinaai/jina-embeddings-v5-text-small-retrieval": {"dim": 1024, "idiom": "jina-task"},
    "jinaai/jina-embeddings-v3": {"dim": 1024, "idiom": "jina-task"},
    "Qwen/Qwen3-Embedding-0.6B": {"dim": 1024, "idiom": "encode-qd"},
    "google/embeddinggemma-300m": {"dim": 768, "idiom": "encode-qd"},
    "google/embeddinggemma-300m::raw": {"dim": 768, "idiom": "mean-raw"},
}

_DEFAULT_IDIOM = "jina-task"
_MAX_CHARS = 8000
GEMMA2_CHECKPOINT = "914f7f89142e33e77833254d9c9b90c3cef7303b"


def base_model_id(model_id: str) -> str:
    """Strip the experiment suffix to the loadable HF id."""
    return model_id.split("::", 1)[0]


def model_dim(model_id: str) -> int:
    return EMBEDDING_REGISTRY.get(model_id, {}).get("dim", 1024)


def model_idiom(model_id: str) -> str:
    return EMBEDDING_REGISTRY.get(model_id, {}).get("idiom", _DEFAULT_IDIOM)


def load_model(model_id: str, *, vision: bool = False, device: str | None = None) -> "SentenceTransformer":
    """Load a SentenceTransformer. trust_remote_code for Jina custom code (harmless
    for Qwen3/Gemma)."""
    from sentence_transformers import SentenceTransformer
    import os
    import torch
    if vision and model_id != "google/embeddinggemma-2":
        raise ValueError("vision requires the registered 768-dimensional Gemma model")
    if base_model_id(model_id) == "google/embeddinggemma-2":
        config = {"audio_config": None}
        if not vision:
            config["vision_config"] = None
        model = SentenceTransformer(
            base_model_id(model_id),
            revision=GEMMA2_CHECKPOINT,
            device=device or os.environ.get("KB_DEVICE", "cuda" if torch.cuda.is_available() else "cpu"),
            model_kwargs={"dtype": torch.float32, "attn_implementation": "sdpa"},
            config_kwargs=config,
        ).eval()
        model.max_seq_length = 8192
        assert model.prompts["SearchQuery"] == "task: search result | query: "
        assert model.prompts["Document"] == "title: none | text: "
        return model
    if base_model_id(model_id) == "jinaai/jina-embeddings-v5-text-small-retrieval":
        return SentenceTransformer(
            base_model_id(model_id), trust_remote_code=True,
            revision="6856e76bb72982e58de0620458a4e8b3614da340",
            device=device or os.environ.get("KB_DEVICE", "cuda" if torch.cuda.is_available() else "cpu"),
        )
    return SentenceTransformer(base_model_id(model_id), trust_remote_code=True, device=device)


def encode_figure(model, image):
    """M2's image-only input; caller must explicitly load Gemma with vision=True."""
    import numpy as np
    vector = np.asarray(model.encode({"image": image}, normalize_embeddings=True,
                        convert_to_numpy=True, show_progress_bar=False), dtype=np.float32)
    if vector.shape != (768,) or not np.isfinite(vector).all():
        raise ValueError("invalid Gemma image vector")
    if not np.isclose(np.linalg.norm(vector), 1, atol=1e-5):
        raise ValueError("image vector is not normalized")
    return vector


def gemma2_text_encode(model, texts, is_query, batch_size):
    """Treat media-marker literals in documentation as text, without rewriting bytes.

    Ordinary inputs retain SentenceTransformer.encode. For marker inputs, the
    pinned chat template renders only prefix+text; tokenize it as ordinary pieces
    and run the same transformer, mean pooling and Normalize modules directly.
    """
    import numpy as np
    import torch
    markers = ("<|image|>", "<|video|>", "<|audio|>")
    literal = [i for i, text in enumerate(texts) if any(m in text for m in markers)]
    prompt_name = "SearchQuery" if is_query else "Document"
    common = dict(prompt_name=prompt_name, show_progress_bar=False,
                  batch_size=batch_size, normalize_embeddings=True, convert_to_numpy=True)
    if not literal:
        return model.encode(texts, **common).astype(np.float32)
    literal_set = set(literal)
    regular = [i for i in range(len(texts)) if i not in literal_set]
    output = np.empty((len(texts), 768), dtype=np.float32)
    if regular:
        output[regular] = model.encode([texts[i] for i in regular], **common).astype(np.float32)
    prefix = model.prompts[prompt_name]
    for start in range(0, len(literal), batch_size):
        indices = literal[start:start + batch_size]
        features = model.tokenizer([prefix + texts[i] for i in indices],
                                   return_tensors="pt", padding=True, truncation=True,
                                   max_length=8192, split_special_tokens=True)
        features = {key: value.to(model.device) for key, value in features.items()}
        with torch.inference_mode():
            vectors = model.forward(features)["sentence_embedding"]
        output[indices] = vectors.float().cpu().numpy()
    assert np.isfinite(output).all()
    return output


def raw_mean_encode(model, texts: list[str], batch_size: int = 32) -> list[list[float]]:
    """Masked mean-pool of raw transformer token embeddings, L2-normalized — no
    prompt/task. Used for BOTH query and passage in the "::raw" late-chunking space so
    the spaces match the late-chunk passage path (mean-pool of a SPAN of the same raw
    token embeddings). Batched for index-time throughput."""
    import torch

    truncated = [t[:_MAX_CHARS] if len(t) > _MAX_CHARS else t for t in texts]
    out: list[list[float]] = []
    for i in range(0, len(truncated), batch_size):
        batch = truncated[i:i + batch_size] or [""]
        enc = model.tokenizer(batch, return_tensors="pt", truncation=True,
                              max_length=8192, padding=True)
        enc = {k: v.to(model.device) for k, v in enc.items()}
        with torch.no_grad():
            feats = model[0]({"input_ids": enc["input_ids"], "attention_mask": enc["attention_mask"]})
            h = feats["token_embeddings"].float()              # [B, T, H]
            mask = enc["attention_mask"].unsqueeze(-1).float()  # [B, T, 1]
            v = (h * mask).sum(1) / mask.sum(1).clamp(min=1e-9)
            v = torch.nn.functional.normalize(v, dim=1)
        out.extend(v.cpu().tolist())
    return out


def encode_texts(
    model, model_id: str, texts: list[str], is_query: bool, batch_size: int = 8
) -> list[list[float]]:
    """Encode texts to dense vectors using the model-appropriate query/passage idiom."""
    truncated = [t[:_MAX_CHARS] if len(t) > _MAX_CHARS else t for t in texts]
    idiom = model_idiom(model_id)

    if idiom == "gemma2-prompts":
        import numpy as np
        vecs = gemma2_text_encode(model, truncated, is_query, batch_size)
        vecs = vecs[:, :model_dim(model_id)]
        vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
        assert np.isfinite(vecs).all()
    elif idiom == "jina-task":
        task = "retrieval.query" if is_query else "retrieval.passage"
        vecs = model.encode(truncated, task=task, show_progress_bar=False, batch_size=batch_size)
    elif idiom == "encode-qd":
        fn = model.encode_query if is_query else model.encode_document
        vecs = fn(truncated, show_progress_bar=False, batch_size=batch_size)
    elif idiom == "mean-raw":
        # raw mean-pool space (late-chunking experiment); query and passage identical.
        return raw_mean_encode(model, truncated)
    else:
        raise ValueError(f"unknown encode idiom {idiom!r} for {model_id!r}")

    return vecs.tolist()
