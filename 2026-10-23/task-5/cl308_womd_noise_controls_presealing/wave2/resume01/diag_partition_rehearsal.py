"""Diagnosis for note 02 r2 B.2 of check_partition.py's KeyError in the rehearsal.  Raw values only; judges nothing.

usage: diag_partition_rehearsal.py DIR [DIR ...]     review_pos_* directories of records/, already saved
"""
import base64
import json
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parent.parent / 'records'
F = R.parent.parent / 'wave1' / 'fetched' / 'final' / 'gates'
for d in sys.argv[1:]:
    raw = (R / d / 'RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')
    print('#', d)
    for who, b64 in re.findall(r'^P (target|ref) B64_LAUNCHES.jsonl (\S+)$', raw, re.M):
        for x in base64.b64decode(b64).decode().splitlines():
            j = json.loads(x)
            print(' ', who, 'launch keys', sorted(j))
            print('    runtime_at_launch keys', sorted(j['runtime_at_launch']))
            i = j['adapter_env']['identity']
            print('    adapter_env.identity torch cuda cudnn', [i.get('torch'), i.get('cuda'), i.get('cudnn')])
v = json.loads((F / 'GATE_V_20261006.json').read_bytes())
print('GATE_V_20261006 runtime keys', sorted(v['bindings']['runtime']))
print('GATE_V_20261006 runtime torch cuda cudnn', [v['bindings']['runtime'][k] for k in ('torch', 'cuda', 'cudnn')])
