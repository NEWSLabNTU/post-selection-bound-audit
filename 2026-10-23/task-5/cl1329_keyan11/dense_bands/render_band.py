"""Render the real bandx-r1 request of one model (receive_band.prepare: every pin checked, nothing sent) into a new local
file for the synthetic trials; print its digest, size and binding (research 11, 2026-12-23).
usage (from T5): python -I -B cl1329_keyan11/dense_bands/render_band.py <dt|ab|wf> <new file>"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_band as pc  # noqa: E402

f, _, _, data, bind = pc.prepare(sys.argv[1])
with open(sys.argv[2], 'xb') as out:
    out.write(data)
print('model', sys.argv[1], 'request', hashlib.sha256(data).hexdigest(), 'bytes', len(data), 'binding', bind)
