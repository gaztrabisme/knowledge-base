"""Read-only figure/catalog generation; independent of ordinary search ranking."""
import json
import os
import sqlite3
from pathlib import Path

from .figure_sources import file_hash

ROOT = Path(__file__).resolve().parents[1]


class FigureReader:
    def __init__(self, manifest=None):
        manifest = Path(manifest or os.environ.get('FP_REPRESENTATION_MANIFEST',
                        ROOT / 'data/catalog-fp/representation.json'))
        self.manifest = json.loads(manifest.read_text())
        self.home = Path(self.manifest['home'])
        relative=Path(self.manifest['database'])
        database = self.home / relative
        if relative.is_absolute() or len(relative.parts)!=1 or database.is_symlink() or database.resolve().parent!=self.home.resolve():
            raise ValueError('generation database escapes storage home')
        self.database=database
        if file_hash(database) != self.manifest['sha256']:
            raise ValueError('representation generation hash differs')
        self.db = sqlite3.connect(database.resolve().as_uri() + '?mode=ro', uri=True)
        self.db.row_factory = sqlite3.Row

    def close(self):
        self.db.close()

    def mapping(self, chunk_id):
        row = self.db.execute('SELECT * FROM locators WHERE chunk_id=?', (chunk_id,)).fetchone()
        return dict(row) if row else None

    def on_page(self, source_id, locator, privacy_scope='owner-private'):
        kind = locator.get('kind')
        if kind not in ('pdf-page', 'epub-resource'):
            return []
        key = str(locator['page']) if kind == 'pdf-page' else locator['resource']
        rows = self.db.execute('SELECT record FROM figures WHERE source_id=? AND page_key=? AND privacy_scope=? ORDER BY figure_id',
                               (source_id, key, privacy_scope))
        return [self.summary(json.loads(row[0])) for row in rows]

    @staticmethod
    def summary(record):
        occurrence = record['occurrence']
        summary = dict(figure_occurrence_id=record['figure_id'], source_id=record['source_id'],
                    source_revision=record['source_revision'], caption=occurrence['caption'],
                    caption_status=occurrence['caption_status'], blob_sha256=record['blob_sha256'],
                    locator=occurrence['locator'])
        if record.get('failure'):
            summary['failure'] = record['failure']
        return summary

    def read(self, figure_occurrence_id, source_revision, privacy_scope):
        row = self.db.execute('SELECT record FROM figures WHERE figure_id=? AND privacy_scope=?',
                              (figure_occurrence_id, privacy_scope)).fetchone()
        if row is None:
            raise KeyError('figure not found in requested privacy scope')
        record = json.loads(row[0])
        if record['source_revision'] != source_revision:
            raise ValueError('figure source revision conflict')
        if record.get('failure'):
            return {**self.summary(record), 'privacy_scope':privacy_scope,
                    'source_hash':source_revision.removeprefix('sha256:'),
                    'asset_path':None, 'asset_sha256':None, 'context':'',
                    'nearby_spans':record['occurrence']['nearby_spans']}
        relative = Path(record['blob_path'])
        path = self.home / relative
        if relative.is_absolute() or '..' in relative.parts or not path.resolve().is_relative_to(self.home.resolve()):
            raise ValueError('figure blob escapes storage')
        if relative.parts[:2] != ('figures', privacy_scope):
            raise ValueError('figure blob privacy scope differs')
        if any(p.is_symlink() for p in (self.home/'figures',self.home/'figures'/privacy_scope,path)):
            raise ValueError('figure blob uses a symlink')
        if file_hash(path) != record['blob_sha256']:
            raise ValueError('figure blob hash differs')
        context='\n'.join(r[0] for r in self.db.execute('SELECT text FROM nearby WHERE figure_id=? ORDER BY rowid',
                                                    (figure_occurrence_id,)))
        return {**self.summary(record), 'privacy_scope':privacy_scope,
                'source_hash':record['source_revision'].removeprefix('sha256:'),
                'asset_path':str(path), 'asset_sha256':record['blob_sha256'],
                'context':context,'nearby_spans':record['occurrence']['nearby_spans']}

    def enrich_hit(self, hit, *, chunk_id, source_id, content_sha256, privacy_scope):
        """Gateway seam: enrich a text hit after ranking; never changes scores."""
        mapping = self.mapping(chunk_id)
        if mapping and mapping['status'] == 'mapped':
            if mapping['source_id'] != source_id or mapping['content_sha256'] != content_sha256:
                raise ValueError('hit source/text differs from locator source')
            locator = json.loads(mapping['locator'])
            return {**hit, 'locator':locator,
                    'figures':self.on_page(source_id, locator, privacy_scope)}
        return {**hit, 'figures':[]}


def figure_read(figure_occurrence_id: str, source_revision: str,
                privacy_scope: str = 'owner-private') -> dict:
    """MCP-compatible callable; gateway owns authentication and response envelope.

    Deliberately not registered on the existing MCP server. EPUB occurrences use
    archive-locator/v1; P4b must retain that shape when adapting its PDF-first API.
    """
    reader = FigureReader()
    try:
        return reader.read(figure_occurrence_id, source_revision, privacy_scope)
    finally:
        reader.close()
