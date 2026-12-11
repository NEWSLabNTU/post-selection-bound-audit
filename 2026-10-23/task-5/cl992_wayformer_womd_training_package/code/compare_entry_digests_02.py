"""CL992 acceptance of S3 phase A: compare the entry_code_sha256 block that the 142 baseline config
formal-s20261008-v1.json carries (as printed in ssh142 log #2164) with the PC copy of the Wayformer entry.
Replaces compare_entry_digests_01.py (kept, with its output COMPARE_ENTRY_DIGESTS_01.txt): that parser stopped
at the line '"value": {' that follows '"entry_code_sha256": {' in the printed config, so it read 0 entries.
This version skips that one line; nothing else changes and no comparison value is altered.
usage: python -I -B compare_entry_digests_02.py <ssh142 #2164 stdout.txt> <PC entry dir>"""
import hashlib
import re
import sys
from pathlib import Path

log, entry = Path(sys.argv[1]), Path(sys.argv[2])
lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
start = next(i for i, s in enumerate(lines) if '"entry_code_sha256": {' in s)
body = lines[start + 1:]
if body and body[0].strip() == '"value": {':
    body = body[1:]
pairs = []
for s in body:
    m = re.match(r'\s*"([^"]+)": "([0-9a-f]{64})",?\s*$', s)
    if not m:
        break
    pairs.append(m.groups())
print('BLOCK starts at line', start + 1, 'entries', len(pairs))
same = 0
for name, want in pairs:
    p = entry / name
    got = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'ABSENT'
    ok = got == want
    same += ok
    print(name, want, got, 'MATCH' if ok else 'DIFF')
print('SUMMARY entries', len(pairs), 'match', same, 'diff', len(pairs) - same)
