"""CL800 tests of next_sleep.sleep_for against ruling b1577e1e section 2 (start-to-start <= 60 s in the identity phase,
immediate restart and OVERRUN when a poll took longer; 1800 s start-to-start afterwards).
usage: python -I -B test_next_sleep.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from next_sleep import sleep_for  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
bad = 0
CASES = [  # name, start, now, judge NEXT, expected (sleep, overrun, period)
    ('identity_fast_poll_4s', 1000.0, 1004.0, 60, (56.0, False, 60.0)),
    ('identity_judge_said_300_still_60', 1000.0, 1004.0, 300, (56.0, False, 60.0)),
    ('identity_poll_exactly_60', 1000.0, 1060.0, 60, (0.0, False, 60.0)),
    ('identity_poll_overrun_75s', 1000.0, 1075.0, 300, (0.0, True, 60.0)),
    ('later_phase_1800', 1000.0, 1005.0, 1800, (1795.0, False, 1800.0)),
    ('later_phase_overrun', 1000.0, 2900.0, 1800, (0.0, True, 1800.0)),
]
for name, s, n, nx, exp in CASES:
    obs = sleep_for(s, n, nx)
    ok = obs == exp
    bad += not ok
    print('CASE %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))
# start-to-start spacing over a simulated sequence of poll durations never exceeds 60 s unless a poll overran
t, starts = 0.0, []
for dur in (3, 5, 70, 4, 59, 61, 2):
    starts.append(t)
    end = t + dur
    sl, ov, _ = sleep_for(t, end, 300)
    t = end + sl
gaps = [b - a for a, b in zip(starts, starts[1:])]
exp_gaps = [60.0, 60.0, 70.0, 60.0, 60.0, 61.0]
ok = gaps == exp_gaps
bad += not ok
print('CASE simulated_start_gaps observed=%s expected=%s %s' % (gaps, exp_gaps, 'PASS' if ok else 'FAIL'))
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
