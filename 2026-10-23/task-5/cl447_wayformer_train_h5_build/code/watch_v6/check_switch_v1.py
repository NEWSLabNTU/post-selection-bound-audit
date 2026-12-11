#!/usr/bin/env python3
"""CL447: state after the switch to watch v6 (read-only).

  S1 the local bash processes running a CL447 watch script: only v6
  S2 the lane file was not written: the only use of LANES_V3G in this session's shell calls since the ruling is in text
     sent nowhere (no remote script of watch v6 names it)
  S3 0014's relay: the manifest in the CL471 log equals the manifest in 243's PASS receipt
  S4 v5's and v6's files are the recorded bytes
argv: <cl447 dir> <pipeline_local.log> <0014 BATCH_RECEIPT.json>
"""
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
B, LOG, RECEIPT = sys.argv[1:4]
bad = 0


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-46s %s %s' % (name, 'OK' if ok else 'STOP', info))


ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'bash.exe' } | "
      "ForEach-Object { '{0} {1}' -f $_.ProcessId, ($_.CommandLine -replace '\\s+', ' ') }")
out = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', ps], stdin=subprocess.DEVNULL,
                     capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
running = []
for line in out.splitlines():
    # the watch script being run, not a command that merely mentions it
    m = re.search(r'bash(?:\.exe)?["\\]* ["\\]*[^ ]*/remote/watch_v3g_(v\d+)\.sh', line)
    if m:
        running.append('%s:%s' % (line.split(' ', 1)[0], m.group(1)))
check('S1 only v6 is running', running and all(x.endswith(':v6') for x in running), running)
v6 = open(os.path.join(B, 'remote/watch_v3g_v6.sh'), encoding='utf-8').read()
state = open(os.path.join(B, 'remote/s_r25_state.sh'), encoding='utf-8').read()
check('S2 watch v6 and its remote script write no lane file',
      'LANES' not in v6 and not re.search(r'>\s*\S*LANES', state))
manifest = json.load(open(RECEIPT, encoding='utf-8'))['manifest_sha256']
got, last = None, None
for line in open(LOG, encoding='utf-8', errors='replace').read().replace('\r', '').split('\n'):
    if line.startswith('MANIFEST_MATCH '):
        last = line.split()[1]
    if re.match(r'^=== train-s02-batch-0014-wayformer-full verified ', line):
        got = last
check('S3 0014 relayed manifest = PASS receipt', got == manifest, manifest)
sha = lambda p: hashlib.sha256(open(os.path.join(B, p), 'rb').read()).hexdigest()
for rec in ('records/watch_0013/watch_v5.sha256', 'records/watch_v6/frozen.sha256'):
    for line in open(os.path.join(B, rec), encoding='utf-8').read().splitlines():
        h, p = line.split(None, 1)
        p = p.lstrip('*')
        check('S4 ' + os.path.basename(p), sha(p) == h)
print('SWITCH_CHECK', 'STOP' if bad else 'CHECKS_PASS')
sys.exit(1 if bad else 0)
