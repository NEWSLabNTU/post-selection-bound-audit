"""CL436 AutoBot second-use hook and protected writeback."""

import io
import json
from pathlib import Path

import numpy as np

from womdr.common import Stop, sha256_bytes


def write_readback(writer, records):
    """Round-trip only the projected records through the holder's protected Writer."""
    stored = []
    for record in records:
        rel = 'mechanism/AutoBot/seed/%d/SECOND_USE_31F.npz' % record['seed']
        metadata = {key: record[key] for key in ('seed', 'axis', 'rows', 'choices', 'gate_sources')}
        encoded = json.dumps(metadata, ensure_ascii=False, allow_nan=False).encode('utf-8')
        arrays = dict(record['qr'])
        arrays['window_id'] = np.asarray(arrays['window_id'], dtype=np.str_)
        arrays['metadata_utf8'] = np.frombuffer(encoded, dtype=np.uint8)
        path = writer.npz(rel, arrays, 'KJL')

        raw = Path(path).read_bytes()
        if sha256_bytes(raw) != writer.written[rel]:
            raise Stop('mechanism_writeback_digest')
        with np.load(io.BytesIO(raw), allow_pickle=False) as archive:
            back = json.loads(archive['metadata_utf8'].tobytes())
            back['qr'] = {key: archive[key] for key in archive.files if key != 'metadata_utf8'}
        stored.append(back)
    return stored


class AutoBotMechanismHook:
    """Use as the existing ArmsHook slot in the holder's three-seed sequence."""

    name = 'arms'

    def __init__(self, measured_next, ids, products, ports, eng):
        self.measured_next = measured_next
        self.observer = measured_next.mechanism('AutoBot', ids, products, ports, eng)

    def prepare(self, seed, cfg, cache, metas, *, s0_rows=None):
        self.observer.hook.root30 = self.root30
        return self.observer.hook.prepare(seed, cfg, cache, metas, s0_rows=s0_rows)

    def run(self, ctx):
        return self.observer.attach(ctx).run(ctx)

    def finish(self, protected_writer):
        out, reports = self.observer.finish()
        original = out.protected
        stored = write_readback(protected_writer, original)
        self.measured_next.readback(original, stored, out.tolerances_mm)
        return reports
