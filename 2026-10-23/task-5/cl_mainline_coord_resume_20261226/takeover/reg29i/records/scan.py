"""Only the current Codex worker's explicit operation transcript through script creation."""
from pathlib import Path
import hashlib
import json
import re
import sys

here = Path(__file__).resolve().parent
def ident(path, expected):
    seen = hashlib.sha256(path.read_bytes()).hexdigest()
    print(path.name, 'observed=', seen, 'expected=', expected)
    if seen != expected:
        raise AssertionError(path.name)


ident(Path(__file__), sys.argv[1])
ident(here / 'ops.json', sys.argv[2])
ident(here / 'first.txt', 'b8b48e9a0c205e9ea6a707900c06ee99ec0ec80c89bec1fb95c1d1d5b8961ecc')
calls = json.loads((here / 'ops.json').read_text(encoding='utf-8-sig'))
print('1 = independent registry contract')
print('2 = sole local fixture run and outputs')
print('3 = scope and plan')
risk = re.compile(r'(?:^|[;\s|&])(?:rm|mv|rmdir|del|erase|move|remove-item|clear-content|move-item|set-content|ssh|scp|sudo|git\s+(?:push|reset|clean)|stop-process|kill|taskkill)(?=\s|$)|(?:^|\s)>{1,2}(?=\s)', re.I)
n = 0
for i,(cmd, rc) in enumerate(calls, 1):
    print('operation', i, 'exit', rc, cmd)
    if risk.search(cmd) or ('out-file' in cmd.lower() and '-noclobber' not in cmd.lower()):
        print('REVIEW operation', i)
        n += 1
print('operation count observed=', len(calls), 'expected=14')
print('flagged observed=', n, 'expected=0')
checks = (here / 'first.txt').read_text(encoding='utf-8-sig').splitlines()
for row in checks:
    if row.startswith('before '):
        key = row[7:].split(' observed=', 1)[0]
        role = 'premise 1,2'
        if key.endswith(('APPOINTMENTS_29H.md','APPOINTMENTS_29H.txt','PLAN.md')):
            role = 'premise 3'
        if key.endswith(('SKILL.md', 'v4.md', 'host29h.py', 'HANDOFF_P09_EDGE_29H_r2.md')):
            role = 'context'
        print(role, 'input', key)
    if row.startswith('created '):
        key = row[8:].split(' observed=', 1)[0]
        print('tool' if key.endswith('.input') else 'premise 2', 'created', key)
print('premise 2 saved stdout and stderr records/first.txt')
print('tool records/ops.json records/scan.py records/scan.txt')
print('No SSH commands, no remote files, no missing input claimed.')
print('Excluded tail by construction: ledger addition, hashes, this scanner and no-clobber capture.')
print('No claim about other sessions, hidden tool operations, or server behavior.')
if len(calls) != 14 or n:
    raise AssertionError('operation list')
ident(Path(__file__), sys.argv[1])
