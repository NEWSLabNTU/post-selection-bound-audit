# -*- coding: utf-8 -*-
"""Step 0: check the SHA-256 of every basis file named in SUPP01 section 2. Exit 1 on any difference."""
import hashlib, re, sys, datetime, pathlib
T5 = pathlib.Path('D:/Codex/2026-10-23/task-5')
SUPP = T5/'cl_mainline_novelty_gate_20261223/SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md'
SUPP_SHA = '5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
bad = 0
print('time', datetime.datetime.now().isoformat(timespec='seconds'))
s = sha(SUPP); ok = s == SUPP_SHA; bad += not ok
print('SUPP01', 'OK' if ok else 'MISMATCH', s)
txt = SUPP.read_text(encoding='utf-8')
n = 0
for line in txt.splitlines():
    m = re.match(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$', line)
    if m:
        n += 1
        p = T5/m.group(2).replace('\\', '/')
        s = sha(p); ok = s == m.group(3); bad += not ok
        print(m.group(1), 'OK' if ok else 'MISMATCH', p.name, s)
    m = re.match(r'^(C\d+) \| line \| T5\\(.+?) \| (\d+) \| contains "(.+)"\s*$', line)
    if m:
        n += 1
        p = T5/m.group(2).replace('\\', '/')
        L = p.read_text(encoding='utf-8').splitlines()[int(m.group(3))-1]
        ok = m.group(4) in L; bad += not ok
        print(m.group(1), 'OK' if ok else 'MISMATCH', p.name, 'line', m.group(3))
print('claims checked', n, 'bad', bad)
sys.exit(1 if bad or n != 11 else 0)
