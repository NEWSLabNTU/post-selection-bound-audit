#!/usr/bin/env python3
"""CL447 watch v8: what was checked after it was started (read-only, local).

v5, from v4 by make_package_v3.py: ended after a judged first poll by reporting a later one is accepted (exit 0, 1, 2,
    3, 5; still never 4, 6, 7); the process listing is waited for, never terminated.
v4, from v3 by code/watch_v8/make_derived_v2.py: C5 also needs rc 0 and the state markers.
v3, from check_start_v2.py by code/watch_v8/make_post_start_checks_v1.py: v8 for v7, and C3 also needs READY.

v2, supersedes check_start_v1.py (kept, never run).  Why changed (pre-run review):
  ruling-3: a first poll that rightly ends with a report left no process, and v1 scored that as a failed start.  Now it is
            accepted only for exit 2, 3 or 5 with the matching line naming that poll; exit 4, 6, 7, none or 1 still stop.
  ruling-4 (= runtime-3): a watch started by a relative or backslash path, or an unversioned one, was not seen.

  C1 the files the ruling says not to change have the bytes recorded before this work began
  C2 v7 and its rehearsal scripts have the bytes frozen before the rehearsal
  C3 the saved rehearsal output says PASS and has no BAD line
  C4 the only watch script running on this machine is v7, or v7 ended with a report as above and none is running
  C5 v7's first poll took the complete logged stderr: its .txt has the SHA in the wrapper's meta
Not checked: anything on 243.
Launch command this is written for: bash "D:/.../remote/watch_v3g_v7.sh"; echo "exit $?"
argv: <cl447 dir> <task-5 dir> <before .sha256> <frozen .sha256> <rehearsal output> <first poll prefix> <watch output>
"""
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
B, T5, BEFORE, FROZEN, REH, POLL, WOUT = sys.argv[1:8]
bad = 0


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-56s %s %s' % (name, 'OK' if ok else 'STOP', info))


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


for label, listed in (('C1', BEFORE), ('C2', FROZEN)):
    rows = [x.split(None, 1) for x in open(listed, encoding='utf-8').read().splitlines() if x.strip()]
    check('%s listed files' % label, bool(rows), len(rows))
    for h, p in rows:
        p = p.lstrip('*')
        check('%s %s' % (label, os.path.basename(p)), sha(os.path.join(B, p)) == h, h[:8])
t = open(REH, encoding='utf-8', errors='replace').read().replace('\r', '')
check('C3 release READY', t.rstrip('\n').split('\n')[-1] == 'RELEASE READY_TO_START')
check('C3 rehearsal', re.search(r'^REHEARSAL PASS .*bad=0$', t, re.M) and not re.search(r'\sBAD(\s|$)', t))
ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'bash.exe' } | "
      "ForEach-Object { '{0} {1}' -f $_.ProcessId, ($_.CommandLine -replace '\\s+', ' ') }")
proc = subprocess.Popen(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', ps], stdin=subprocess.DEVNULL,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
try:
    out = proc.communicate(timeout=60)[0].decode('utf-8', 'replace')
except subprocess.TimeoutExpired:
    check('C4 process list readable', False, 'pid %d still runs; left running' % proc.pid)
    print('START_CHECK STOP')
    sys.stdout.flush()
    os._exit(1)
check('C4 process list readable', proc.returncode == 0 and out.strip())
running = []
for line in out.splitlines():
    m = re.search(r'bash(?:\.exe)?["\\]*\s+["\\]*(?:[^\s"\']*[/\\])?watch_v3g(?:_(v\d+))?\.sh', line)
    if m:
        running.append('%s:%s' % (line.split(' ', 1)[0], m.group(1) or 'unversioned'))
said = open(WOUT, encoding='utf-8', errors='replace').read().replace('\r', '').replace('\\', '/')
m = re.search(r'^exit (\d+)$', said, re.M)
if running or not m:
    check('C4 only v8 is running', running and all(x.endswith(':v8') for x in running), running)
else:
    code = m.group(1)
    line = {'0': 'PROGRESS', '2': 'DRIVER_GONE', '3': 'EVENT', '5': 'RELAY_CASE'}.get(code)
    first, judged = os.path.basename(POLL), os.path.isfile(POLL + '.cases_new')
    named = [x.split('/')[-1] for x in said.split('\n') if line and x.startswith(line + ' ')]
    ok = any((n == first and code != '0') or (n > first and judged) for n in named)
    ok = ok or (code == '1' and judged and 'WATCH_24H' in said.split('\n'))
    check('C4 v8 ended with a report (EXITED_WITH_REPORT)', ok, 'exit %s' % m.group(1))
m = re.search(r'STATE_SOURCE ssh#(\d+) ', open(POLL + '.source', encoding='utf-8').read())
if m:
    d = os.path.join(T5, 'cl131_post_seed2_tools/phase_b/ssh_log', '%04d_10.4.42.243' % int(m.group(1)))
    meta = json.load(open(os.path.join(d, 'meta.json'), encoding='utf-8'))
    check('C5 first poll was judged (rc 0, markers)', meta.get('rc') == 0
          and '=== progress' in open(POLL + '.txt', encoding='utf-8', errors='replace').read())
    check('C5 first poll = logged stderr', meta['host'] == '10.4.42.243' and sha(POLL + '.txt') == meta['stderr_sha256'],
          'ssh#%s' % m.group(1))
else:
    check('C5 first poll = logged stderr', False, 'no source line')
print('START_CHECK', 'STOP' if bad else 'CHECKS_PASS')
sys.exit(1 if bad else 0)
