#!/usr/bin/env python3
"""CL680: rebuild a run_measured record directory (measure.json + samples.jsonl) from a saved SSH stdout.
The runner prints its record as one JSON line containing "schema": "cl680-p3-record-v1"; sample lines are the JSON
lines containing "elapsed".  Takes the last record line and all sample lines; writes OUT_DIR (must not exist).
usage: python extract_record.py STDOUT_TXT EXPECTED_STDOUT_SHA OUT_DIR
"""
import hashlib
import json
import sys
from pathlib import Path

src, want, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
raw = src.read_bytes()
got = hashlib.sha256(raw).hexdigest()
print('STDOUT_SHA observed %s expected %s %s' % (got, want, 'MATCH' if got == want else 'MISMATCH'))
assert got == want
lines = raw.decode('utf-8').splitlines()
rec = [l for l in lines if l.startswith('{') and '"cl680-p3-record-v1"' in l]
samples = [l for l in lines if l.startswith('{"t": ') and '"elapsed"' in l]
out.mkdir()
(out / 'measure.json').write_text(json.dumps(json.loads(rec[-1]), indent=1, sort_keys=True), encoding='utf-8')
(out / 'samples.jsonl').write_text('\n'.join(samples) + '\n', encoding='utf-8')
print('EXTRACTED record_lines=%d samples=%d -> %s' % (len(rec), len(samples), out))
