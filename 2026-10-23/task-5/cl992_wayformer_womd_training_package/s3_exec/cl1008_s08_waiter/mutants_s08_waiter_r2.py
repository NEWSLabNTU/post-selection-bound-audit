# CL1008 side B, r2: supersedes mutants_s08_waiter.py (7a1da346...); the W1 nonzero mutant follows the r2 rule
# (M_W1_rc3, requested by the coordinator); M_W1_first, M_W1_reset and M_W1_gap are the executor's additions.
# CL1008 side B: single-point violations.  Each mutant is s08_waiter.py with one exact substitution (count asserted)
# that breaks one property; the rehearsal driver then runs the case for that property against the mutant, and the
# case must FAIL (the check detects the violation).  Mutants are written under ROOT; the waiter itself is untouched.
# usage: python3 -I -S -B mutants_s08_waiter.py WAITER DRIVER ROOT
import os, subprocess, sys

WAITER, DRIVER, ROOT = sys.argv[1:4]
os.mkdir(ROOT)
src = open(WAITER).read()
MUT = [  # (id, property, case, old, new)
    ('M_W1_rc3', 'W1 continues after three nonzero exits in a row', 'A02',
     "stop('W1', fails, 'P1 script exit nonzero %d times in a row' % len(fails))", 'break'),
    ('M_W1_first', 'W1 stops at the first nonzero exit', 'A16', 'if len(fails) >= P1_NONZERO_LIMIT:', 'if len(fails) >= 1:'),
    ('M_W1_reset', 'W1 counts nonzero exits not in a row', 'A17', '    fails = []  # an exit 0 ends the run of nonzero exits', '    pass'),
    ('M_W1_gap', 'W1 reruns without the gap', 'A02', 'time.sleep(a.p1_poll)  # retry gap after a nonzero exit', 'pass'),
    ('M_W1_mark', 'W1 unknown output continues', 'A03',
     "stop('W1', rc, 'P1 output holds neither P1_TERMINAL_CKPT_VERIFIED nor WAIT_FINAL_RECEIPT')", 'break'),
    ('M_W2_release', 'W2 ignores t_release', 'A04', 'if r and not pids:', 'if not pids:'),
    ('M_W2_gpu', 'W2 ignores GPU1 after release', 'A05', 'if r and not pids:', 'if r:'),
    ('M_W2_window', 'W2 skips the side-A window', 'A06', 'while not present and now() - t0 < a.mtr_window:', 'while False:'),
    ('M_W2_busy', 'W2 enters with GPU1 busy', 'A07', '    if not pids:\n        break\n', '    break\n'),
    ('M_W3_mark', 'W3 ignores the pass line', 'A08', "if 'READCHECK_CONTENT_PASS' not in text:", 'if False:'),
    ('M_W3_rc', 'W3 ignores the exit code', 'A09', "stop('W3', rc, 'read-check script exit nonzero')", 'pass'),
    ('M_W4_rc', 'W4 continues after nonzero', 'A10', "stop('W4', rc, 'launch script exit nonzero')", 'pass'),
    ('M_W6_delay', 'W6 without the delay', 'A01', 'time.sleep(a.status_delay)', 'pass'),
    ('M_W7_deadline_W1', 'no deadline', 'A11', 'if now() >= a.deadline_unix:', 'if False:'),
    ('M_W7_deadline_W2', 'no deadline', 'A12', 'if now() >= a.deadline_unix:', 'if False:'),
    ('M_W7_single', 'second instance allowed', 'A13', 'os.mkdir(a.run_dir)', 'os.makedirs(a.run_dir, exist_ok=True)'),
    ('M_digest', 'digest not compared', 'A14', 'if got != want:', 'if False:'),
]
bad = []
for mid, prop, cid, old, new in MUT:
    n = src.count(old)
    if n != 1:
        print('MUTANT %s SUBSTITUTION_COUNT %d' % (mid, n)); bad.append(mid); continue
    mp = os.path.join(ROOT, mid + '.py')
    with open(mp, 'x') as f:
        f.write(src.replace(old, new))
    r = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', DRIVER, mp, os.path.join(ROOT, mid + '_run'), cid],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    out = r.stdout.decode('utf-8', 'replace')
    with open(os.path.join(ROOT, mid + '.driver.out'), 'x') as f:
        f.write(out)
    line = next((l for l in out.splitlines() if l.startswith('CASE %s ' % cid)), 'CASE %s <no verdict, driver rc %d>' % (cid, r.returncode))
    detected = line.startswith('CASE %s FAIL' % cid)
    if not detected:
        bad.append(mid)
    print('MUTANT %s (%s) case %s: %s -> %s' % (mid, prop, cid, line[:160], 'DETECTED' if detected else 'NOT DETECTED'))
    sys.stdout.flush()
print('MUTANTS %s %d/%d detected' % ('PASS' if not bad else 'FAIL', len(MUT) - len(bad), len(MUT)))
