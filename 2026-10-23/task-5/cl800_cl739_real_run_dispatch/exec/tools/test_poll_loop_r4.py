"""CL800 tests of poll_loop_r4's schedule (target + wait_for) with a fake clock whose sleeps overrun, and a simulated
sequence of rounds with varying poll durations: launch-to-launch gaps <= 60 s in the identity phase unless a round took
longer than 60 s (then the next starts at once); 1800 s afterwards.
usage: python -I -B test_poll_loop_r4.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_loop_r4 as L  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
bad = 0


class Fake:
    def __init__(self, t, frac):
        self.t, self.f = t, frac

    def clock(self):
        return self.t

    def sleep(self, s):
        self.t += s * (1 + self.f)


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CASE %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


check('target_identity_judge300', L.target(1000.0, '300'), (1059.0, 60.0))
check('target_identity_judge60', L.target(1000.0, '60'), (1059.0, 60.0))
check('target_later', L.target(1000.0, '1800'), (2799.0, 1800.0))
for frac in (0.0, 0.12, 0.2):
    fk = Fake(0.0, frac)
    starts = []
    for dur in (3, 8, 70, 2, 59.5, 65, 4):
        t0 = fk.t
        starts.append(t0)
        fk.t += dur
        dl, _ = L.target(t0, '300')
        L.wait_for(dl, fk.clock, fk.sleep)
    gaps = [round(b - a, 3) for a, b in zip(starts, starts[1:])]
    ok = all(g <= 60.0 or d > 60.0 for g, d in zip(gaps, (3, 8, 70, 2, 59.5, 65)))
    bad += not ok
    print('CASE simulated_gaps_overrun%.2f gaps=%s all<=60 except after rounds >60 s: %s' % (frac, gaps, 'PASS' if ok else 'FAIL'))
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
