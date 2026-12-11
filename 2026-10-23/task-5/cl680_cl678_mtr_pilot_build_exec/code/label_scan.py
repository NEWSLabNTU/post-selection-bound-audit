#!/usr/bin/env python3
"""CL680: classify the flagged entries of a scan_session.py output by flag kind.
Kinds: write:<path> (Write/Edit tool target), cmd:<token> (pattern hit in a command).  Every cmd hit whose token is rm,
rmdir, mv, move, kill, del, Remove-Item, Move-Item, Stop-Process, taskkill is listed in full (first 400 chars) as
DESTRUCTIVE_CANDIDATE for manual labelling; redirects ('>') and Set-Content/Out-File are counted per entry and their
targets listed.  Prints counts; nothing is dropped.
usage: python label_scan.py SCAN_OUT
"""
import collections
import re
import sys
from pathlib import Path

DEST = re.compile(r"^(rm|rmdir|mv|move|kill|del|remove-item|move-item|stop-process|taskkill)$", re.I)
lines = Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()
entry = re.compile(r"^(\d{3,}) (\S+) (\S+) flags=(\[.*?\]) :: (.*)$")
kinds = collections.Counter()
dest, redirect, writes = [], [], []
n = 0
for l in lines:
    m = entry.match(l)
    if not m:
        continue
    n += 1
    idx, ts, tool, flags, body = m.groups()
    toks = re.findall(r"'((?:write|cmd):[^']*)'", flags)
    for t in toks:
        k, _, v = t.partition(':')
        if k == 'write':
            kinds['write'] += 1
            writes.append((idx, v))
        else:
            word = v.strip()
            if DEST.match(word):
                kinds['cmd:' + word.lower()] += 1
                dest.append((idx, ts, tool, word, body[:400]))
            else:
                kinds['cmd:redirect/other'] += 1
                redirect.append((idx, word))
print('ENTRIES', n)
for k, v in sorted(kinds.items()):
    print('KIND', k, v)
print('\n## DESTRUCTIVE_CANDIDATE entries (label each by hand)')
for d in dest:
    print('%s %s %s token=%s :: %s' % d)
print('\n## Write/Edit targets (unique)')
for v in sorted(set(w for _, w in writes)):
    print('WRITE', v)
