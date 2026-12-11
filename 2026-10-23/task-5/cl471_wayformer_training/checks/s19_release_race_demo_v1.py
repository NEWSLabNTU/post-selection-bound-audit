"""Re-derivation of review finding RELEASE_R4-1 in the isolated world (usage through checks/s14_ns_run_v2.sh).  Fixed before its run.
World change of this run only: the stand-in nvidia-smi hangs on queries (exec sleep 100), so the daemon's first query times out at 60 s,
the round is logged as a loop error and the daemon sleeps 120 s.  After a correct switch (migrate r2, stop r2, start r4), about 45 s after
the daemon's waiting line, a waiting line stamped 200 s ago is appended (it stands for a round whose waiting line is 150 s old while the
query is still hanging) and release r4 is sent once.  fresh_waiting then passes; quiet sees the child until it is killed at 60 s, after
which the daemon writes the loop error and sleeps.  If the finding holds, the release RELEASES and the newest log line is then a loop error.
Prints the release's rc and last line and the newest log line after it.  This demonstrates; it changes nothing outside the namespace."""
import datetime
import time

import s14_world_lib_v3 as w

WAIT = ' conditions A(lzf sums)=False B(gate1)=True'
HANG = '#!/bin/sh\ncase "$*" in\n  *query*) exec sleep 100 ;;\n  *) echo "GPU 0: stand-in"; echo "GPU 1: stand-in" ;;\nesac\nexit 0\n'


def lines():
    return [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]


w.fresh(prods=w.products(20))
for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh'):
    rc, out = w.send(rel)
    print('STEP %s rc=%d %s' % (rel, rc, out[-1] if out else ''))
w.put('/opt/stub/nvidia-smi', HANG, 0o755)
rc, out = w.send('remote/start_v3_2_r4.sh')
print('STEP start r4 rc=%d %s' % (rc, out[-1] if out else ''))
first = [x for x in lines() if x.endswith(WAIT)][-1]
t_line = datetime.datetime.strptime(first.split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()
while time.time() < t_line + 45:
    time.sleep(0.5)
old = time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(time.time() - 200))
w.append(w.NEWLOG, '%s%s\n' % (old, WAIT))
rc, out = w.send('remote/release_hold_r4.sh')
print('DEMO release r4 sent %.1f s after the waiting line: rc=%d last=%r' % (time.time() - t_line, rc, out[-1] if out else ''))
print('DEMO newest log line after the release: %r' % (lines()[-1] if lines() else ''))
print('DEMO_RESULT finding_RELEASE_R4_1_shown=%s' % (rc == 0 and bool(out) and out[-1].startswith('RELEASED ') and ' loop error ' in lines()[-1]))
w.end_all()
