#!/usr/bin/env python3
"""CL711: render the server scripts from cl711/remote/*.template.sh.
Digests are computed here from the files themselves (no hand-copied values): the count script, the Wayformer read config
(CL447 evidence copy), plan_a.json.  Writes new files only (mode 'x'), LF line ends, then scans each output for the
243 wrapper's deny words and for leftover placeholders.
usage: python make_cl711_scripts.py
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = HERE.parent
EX = C.parent
T5 = EX.parent
main = (C / 'code/cl711_map_counts.py').read_bytes()
wf = (T5 / 'cl447_wayformer_train_h5_build/evidence/inputs/wayformer_read_config.json').read_bytes()
plan = (EX / 'plans/plan_a.json').read_bytes()
sha = lambda b: hashlib.sha256(b).hexdigest()
common = {'__B64_MAIN__': base64.b64encode(main).decode(), '__SHA_MAIN__': sha(main),
          '__B64_WF__': base64.b64encode(wf).decode(), '__SHA_WF__': sha(wf), '__PLAN_SHA__': sha(plan)}
print('SHA main %s wf_cfg %s plan %s' % (common['__SHA_MAIN__'], common['__SHA_WF__'], common['__PLAN_SHA__']))
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
jobs = [('c1_deploy_selftest.template.sh', 'c1_deploy_selftest.sh', {}),
        ('c2_launch.template.sh', 'c2_launch_smoke.sh', {'__TAG__': 'smoke', '__LIMIT_ARGS__': '--limit-scenes 5'}),
        ('c2_launch.template.sh', 'c2_launch_out.sh', {'__TAG__': 'out', '__LIMIT_ARGS__': ''}),
        ('c3_status.template.sh', 'c3_status_smoke.sh', {'__TAG__': 'smoke'}),
        ('c3_status.template.sh', 'c3_status_out.sh', {'__TAG__': 'out'})]
ok = True
for src, dst, extra in jobs:
    t = (C / 'remote' / src).read_text(encoding='utf-8').replace('\r\n', '\n')
    for k, v in {**common, **extra}.items():
        t = t.replace(k, v)
    left = re.findall(r'__[A-Z0-9_]+__', t)
    deny = [m.group(0) for m in DENY.finditer(t.replace(common['__B64_MAIN__'], '').replace(common['__B64_WF__'], ''))]
    deny_b64 = bool(DENY.search(common['__B64_MAIN__'])) or bool(DENY.search(common['__B64_WF__']))
    out = C / 'remote' / dst
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print('WROTE %s sha %s placeholders_left %s deny_words %s deny_in_base64 %s' % (
        dst, sha(out.read_bytes()), left, deny, deny_b64))
    ok &= not left and not deny and not deny_b64
print('RENDER', 'OK' if ok else 'BAD')
sys.exit(0 if ok else 1)
