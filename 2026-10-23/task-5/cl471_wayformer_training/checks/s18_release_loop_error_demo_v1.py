"""Re-derivation of review finding RELEASE_R3-1 in the isolated world (usage through checks/s14_ns_run_v2.sh).  Fixed before its run.
After a correct switch (migrate r2, stop r2, start r3) and with 20 batches, v3.2's log gets a fresh loop-error line followed by a fresh waiting
line, which is what the daemon writes during a loop-error streak between :321 and :390.  Then release r3 is sent once.
Prints the release's rc and last line.  If the finding holds, release r3 RELEASES here (rc 0).  This demonstrates; it changes nothing."""
import time

import s14_world_lib_v3 as w

w.fresh(prods=w.products(20))
for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'):
    rc, lines = w.send(rel)
    print('STEP %s rc=%d %s' % (rel, rc, lines[-1] if lines else ''))
stamp = time.strftime('%Y-%m-%dT%H:%M:%S%z')
w.append(w.NEWLOG, "%s loop error OSError(28, 'No space left on device')\n" % stamp)
w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\n' % stamp)
rc, lines = w.send('remote/release_hold_r3.sh')
print('DEMO release r3 after a loop error and a fresh waiting line: rc=%d last=%r' % (rc, lines[-1] if lines else ''))
print('DEMO_RESULT finding_RELEASE_R3_1_shown=%s' % (rc == 0 and bool(lines) and lines[-1].startswith('RELEASED ')))
w.end_all()
