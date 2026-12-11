#!/usr/bin/env python3
"""CL447, note after supplement 15: the retired wrapper copy is left as it was and nothing sends with it.

  N1 every file of SHA256SUMS_SUPPLEMENT_15.txt is unchanged (the report and the copy itself included)
  N2 the original ssh_log.py has the SHA recorded when the copy was made
  N3 no script under remote/ names the copy; the active watch script names the original
  N4 no tool call after the supplement 15 delivery ran the copy
Not checked: other sessions' scripts, processes or transcripts.
argv: <cl447 dir> <task-5 dir> <transcript .jsonl>
"""
import glob
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
B, T5, TRANSCRIPT = sys.argv[1:4]
COPY = 'ssh_log_cl447_s15.py'
bad = 0


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-52s %s %s' % (name, 'OK' if ok else 'STOP', info))


n = changed = 0
sums = open(os.path.join(B, 'SHA256SUMS_SUPPLEMENT_15.txt'), encoding='utf-8').read().splitlines()
for line in sums:
    h, p = line.split(None, 1)
    path = os.path.join(B, p.lstrip('*'))
    n += 1
    changed += not (os.path.isfile(path) and sha(path) == h)
check('N1 supplement 15 files unchanged', changed == 0, '%d compared, %d changed' % (n, changed))
made = open(os.path.join(B, 'records/s15/wrapper_copy_v2.txt'), encoding='utf-8').read()
want = re.search(r'^original ([0-9a-f]{64})', made, re.M).group(1)
check('N2 original wrapper unchanged', sha(os.path.join(T5, 'cl131_post_seed2_tools/phase_b/ssh_log.py')) == want, want)
scripts = [p for p in glob.glob(os.path.join(B, 'remote', '*')) if os.path.isfile(p)]
named = [os.path.basename(p) for p in scripts if COPY.encode() in open(p, 'rb').read()]
check('N3 no remote script names the copy', not named, '%d files read %s' % (len(scripts), named))
watch = open(os.path.join(B, 'remote/watch_v3g_v3.sh'), encoding='utf-8').read()
check('N3 active watch uses the original', 'phase_b/ssh_log.py' in watch and COPY not in watch)
delivered = [l.split()[0] for l in sums if l.endswith('REPORT_CL447_SUPPLEMENT_15_DELETIONS.md')][0]
start, calls = None, []
docs = []
for line in open(TRANSCRIPT, encoding='utf-8'):
    try:
        docs.append(json.loads(line))
    except ValueError:
        pass
for i, d in enumerate(docs):
    c = (d.get('message') or {}).get('content')
    if d.get('type') == 'assistant' and isinstance(c, list):
        if any(isinstance(x, dict) and x.get('type') == 'text' and delivered in x.get('text', '') for x in c):
            start = i
if start is None:
    check('N4 delivery message found', False)
else:
    for d in docs[start + 1:]:
        c = (d.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else []:
            if isinstance(x, dict) and x.get('type') == 'tool_use' and x.get('name') in ('Bash', 'PowerShell'):
                calls.append(x['input'].get('command', ''))
    used = sum(bool(re.search(re.escape(COPY) + r'["\']?\s+10\.', c)) for c in calls)
    check('N4 the copy was not run since the delivery', used == 0, '%d shell calls read, %d runs' % (len(calls), used))
print('NOTE_CHECK', 'STOP' if bad else 'CHECKS_PASS')
sys.exit(1 if bad else 0)
