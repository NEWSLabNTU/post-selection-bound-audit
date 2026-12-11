#!/usr/bin/env python3
"""CL447, ruling CL545: what the one pre-run of diagnostic v2 was meant to verify.  Read-only, local.

Compared: the two hashes it printed for 243 against the local driver and config; host, rc, request and stdout hashes of
its own ssh_log entry.  Not compared: anything else it printed (judge_five does that).
argv: <cl447 dir> <phase_b dir> <saved stdout>   exit 0 same, 1 differs"""
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
B, PHB, OUT = sys.argv[1:4]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
said = open(OUT, 'rb').read().decode('utf-8', 'replace').replace('\r', '').split('\n')
bad = 0


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-28s %s %s' % (name, 'OK' if ok else 'STOP', info))


for name, local in (('wf_driver_v3g.py', 'code/wf_driver_v3g.py'), ('wf_config_v5g.json', 'deploy/wf_config_v5g.json')):
    got = [m.group(1) for m in (re.match(r'^([0-9a-f]{64})  \S+/%s$' % re.escape(name), x) for x in said) if m]
    check('243 = local %s' % name, got == [sha(os.path.join(B, local))], got)
m = [x for x in (re.match(r'^\[ssh_log\] #(\d+) host=10\.4\.42\.243 rc=0$', x) for x in said) if x]
check('one wrapper line, rc 0', len(m) == 1)
if len(m) == 1:
    d = os.path.join(PHB, 'ssh_log', '%04d_10.4.42.243' % int(m[0].group(1)))
    meta = json.load(open(os.path.join(d, 'meta.json'), encoding='utf-8'))
    check('entry host, rc', meta['host'] == '10.4.42.243' and meta['rc'] == 0)
    check('entry request', meta['request_sha256'] == sha(os.path.join(B, 'code/watch_v8/d243_write_to_expect_v2.sh')))
    check('entry stdout', meta['stdout_sha256'] == sha(os.path.join(d, 'stdout.txt')))
print('PRERUN_IDENTITY %s' % ('STOP' if bad else 'CHECKS_PASS'))
sys.exit(1 if bad else 0)
