"""CL528, CANDIDATE: NOT APPROVED, NOT RUN.  Why did the world smoke's item "pgrep sees the daemon" differ (records/s11_world_smoke_1.txt)?

To be run only after the reviewer allows it, once, through checks/s11_ns_run_v1.sh in a new output directory, inside the isolated namespace.
It judges nothing and cannot turn the failed item into a pass: it prints what the item did not print.
  - pgrep's version;
  - for five argument forms of the same question: rc, raw stdout, raw stderr;
  - every process of the namespace: pid, uid, command line.
Exit 0 means only that the printing finished."""
import os
import subprocess

import s11_world_lib_v1 as w

w.fresh()
PATTERN = '[f]ormal_daemon[^ ]*[.]py'
FORMS = (['--version'],
         ['-u', 'thsxw', '-fc', PATTERN],
         ['-u', 'thsxw', '-f', '-c', PATTERN],
         ['-u', '0', '-f', '-c', PATTERN],
         ['-f', '-a', PATTERN])
for args in FORMS:
    p = subprocess.run(['pgrep'] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print('PGREP %r rc=%d stdout=%r stderr=%r' % (args, p.returncode, p.stdout[:800], p.stderr[:800]), flush=True)
for pid in sorted(w.alive()):
    try:
        uid = os.stat('/proc/%d' % pid).st_uid
    except FileNotFoundError:
        continue
    print('PROC pid=%d uid=%d argv=%r' % (pid, uid, w.argv(pid)), flush=True)
w.end_all()
print('DIAG_PRINTED', flush=True)
