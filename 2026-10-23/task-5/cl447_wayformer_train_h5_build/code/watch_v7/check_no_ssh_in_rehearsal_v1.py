#!/usr/bin/env python3
"""CL447 watch v7: the rehearsal sent nothing.  Over the rehearsal's time span (the mtimes of the frozen list and of the
rehearsal's output), the wrapper's real index has no call with the 243 state script's request SHA.
Other sessions' calls with other scripts are only counted.  argv: <phase_b dir> <state script> <frozen list> <output>"""
import datetime as dt
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
W, STATE, FROZEN, OUT = sys.argv[1:5]
sha = hashlib.sha256(open(STATE, 'rb').read()).hexdigest()
tz = dt.datetime.now().astimezone().tzinfo
a, b = (dt.datetime.fromtimestamp(os.path.getmtime(p), tz).replace(microsecond=0) for p in (FROZEN, OUT))
mine = other = 0
for line in open(os.path.join(W, 'ssh_log', 'index.jsonl'), encoding='utf-8', errors='replace'):
    try:
        d = json.loads(line)
        t = dt.datetime.fromisoformat(d['start'])
    except (ValueError, KeyError):
        continue
    if a <= t <= b:
        if d.get('request_sha256') == sha:
            mine += 1
        else:
            other += 1
print('window %s .. %s; calls with the state script: %d; other calls (other scripts): %d'
      % (a.isoformat(), b.isoformat(), mine, other))
print('NO_SSH_CHECK', 'CHECKS_PASS' if mine == 0 else 'STOP')
sys.exit(1 if mine else 0)
