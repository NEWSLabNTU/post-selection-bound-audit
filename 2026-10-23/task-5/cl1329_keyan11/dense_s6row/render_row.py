"""Render the real s6row-r1 request (receive_row.prepare: every pin checked, nothing sent) into a new local file for
the synthetic trials; print its digest, size and binding (research 11, 2026-12-23).
usage (from T5): python -I -B cl1329_keyan11/dense_s6row/render_row.py <new file>"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_row as pc  # noqa: E402

f, _, _, data, bind = pc.prepare()
with open(sys.argv[1], 'xb') as out:
    out.write(data)
print('request', hashlib.sha256(data).hexdigest(), 'bytes', len(data), 'binding', bind)
