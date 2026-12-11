"""CL800 tests of wait_until.wait_until with a fake clock whose sleeps overrun (as seen in the background task), against
ruling b1577e1e section 2: the next start is not later than START + 60 s in the identity phase (START + 1800 s later);
a poll that already took longer than the period returns at once with OVERRUN.
usage: python -I -B test_wait_until.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wait_until import wait_until  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
bad = 0


class Fake:
    def __init__(self, t, overrun_frac):
        self.t, self.f = t, overrun_frac

    def clock(self):
        return self.t

    def sleep(self, s):
        self.t += s * (1 + self.f)


def case(name, start, poll_dur, nx, frac, exp_overrun, max_gap, min_gap):
    global bad
    f = Fake(start + poll_dur, frac)
    ov, p, t = wait_until(start, nx, f.clock, f.sleep)
    gap = t - start
    ok = ov == exp_overrun and min_gap <= gap <= max_gap
    bad += not ok
    print('CASE %s gap=%.3f overrun=%s period=%d expected gap in [%.1f, %.1f] overrun=%s %s'
          % (name, gap, ov, p, min_gap, max_gap, exp_overrun, 'PASS' if ok else 'FAIL'))


case('identity_exact_sleeps', 1000.0, 4.0, 300, 0.0, False, 60.0, 59.0)
case('identity_sleeps_overrun_12pct', 1000.0, 4.0, 300, 0.12, False, 60.0, 59.0)
case('identity_sleeps_overrun_15pct_judge60', 1000.0, 2.0, 60, 0.15, False, 60.0, 59.0)
case('identity_poll_took_75s', 1000.0, 75.0, 300, 0.12, True, 75.0, 75.0)
case('later_phase_1800', 1000.0, 5.0, 1800, 0.12, False, 1800.0, 1799.0)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
