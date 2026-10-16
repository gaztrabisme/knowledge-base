"""Read-only Mac load checks. Process arguments are inspected, never returned."""
import re
import shlex
import subprocess
import sys
from pathlib import Path


class Refusal(RuntimeError):
    """A safe, explicit reason a latency receipt cannot be accepted."""


def parse_memory_pressure(output):
    match = re.search(r'System-wide memory free percentage:\s*(\d+)%', output)
    if not match or not 0 <= int(match[1]) <= 100:
        raise Refusal('memory_pressure did not report a valid free percentage')
    return int(match[1])


# Resident inference/training services count as holders even when momentarily idle.
# This is deliberately conservative: no API calls or requests to any model server.
TENANTS = {
    'omlx': r'\bomlx\b',
    'ollama': r'\bollama\b',
    'mlx': r'\bmlx[_-](?:lm|vlm|audio|whisper)\b',
    'llama.cpp': r'\bllama[._-](?:server|cli|cpp)\b',
    'LM Studio': r'\b(?:LM Studio|lmstudio|llmster)\b',
    'training/image model': r'\b(?:torchrun|ComfyUI|stable[-_ ]diffusion|diffusionbee)\b',
}

CHECKER = Path(__file__).with_name('check_latency.py').resolve()


def find_gpu_tenants(output):
    tenants = []
    process_count = 0
    for line in output.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) != 2 or not parts[0].isdigit():
            continue
        process_count += 1
        command = parts[1]
        # Match executable/script/module identity, never prompts, grep patterns,
        # or other arbitrary arguments (which can also contain credentials).
        if command.startswith(('/Applications/LM Studio.app/',
                               str(Path.home() / 'Applications/LM Studio.app/') + '/')):
            tenants.append({'pid': int(parts[0]), 'kind': 'LM Studio'})
            continue
        # ps renders argv without quoting every argument. Read only the launch
        # identity; parsing arbitrary trailing text as shell syntax is unreliable.
        lexer = shlex.shlex(command, posix=True)
        lexer.whitespace_split = True
        try:
            identity = next(lexer)
        except (ValueError, StopIteration):
            raise Refusal('GPU tenant process inventory has an unparseable executable') from None
        if re.fullmatch(r'pythonw?(?:\d+(?:\.\d+)*)?', Path(identity).name, re.IGNORECASE):
            try:
                target = next(lexer, '')
                while target.startswith('-') and target != '-m':
                    target = next(lexer, '')
                identity = next(lexer, '') if target == '-m' else target
            except ValueError:
                identity = ''
            is_checker = identity and Path(identity).resolve() == CHECKER
            if is_checker:
                continue
            # A generic Python worker can hold MPS without naming its framework
            # in argv. Fail closed; its owner must finish it before benchmarking.
            tenants.append({'pid': int(parts[0]), 'kind': 'Python worker (possible GPU tenant)'})
            continue
        for kind, pattern in TENANTS.items():
            if re.search(pattern, identity, re.IGNORECASE):
                tenants.append({'pid': int(parts[0]), 'kind': kind})
                break
    if not process_count:
        raise Refusal('GPU tenant process inventory is unreadable')
    return tenants


def mac_health():
    if sys.platform != 'darwin':
        raise Refusal('this gate requires the Mac and memory_pressure')
    try:
        memory = subprocess.run(['/usr/bin/memory_pressure'], capture_output=True,
                                text=True, check=True, timeout=10)
        processes = subprocess.run(['/bin/ps', '-ww', '-axo', 'pid=,command='], capture_output=True,
                                   text=True, check=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        raise Refusal('cannot read memory_pressure or GPU tenant process inventory') from None
    if not processes.stdout.strip():
        raise Refusal('GPU tenant process inventory is empty')
    return {'free_percent': parse_memory_pressure(memory.stdout),
            'gpu_tenants': find_gpu_tenants(processes.stdout),
            'gpu_guard': 'conservative resident inference/training process inventory'}


def require_quiet(health):
    free = health['free_percent']
    if not isinstance(free, (int, float)) or not 0 <= free <= 100:
        raise Refusal('memory free percentage is unknown')
    if free < 20:
        raise Refusal(f'memory_pressure free {free}% is below 20%; wait for a quiet window')
    if health['gpu_tenants']:
        holders = ', '.join(f"{t['kind']} pid {t['pid']}" for t in health['gpu_tenants'])
        raise Refusal(f'Mac GPU tenant present ({holders}); wait for its owner to release it')
