"""CL800 poll wait (replaces the plain `sleep N` of poll_loop_r2.sh).  poll_loop_r2 started polls 66-68 s apart
(ssh_log #3326-#3336) although next_sleep asked for ~57 s waits: in the background task `sleep` overran by ~8 s.
This waits for a DEADLINE on the wall clock instead: next start = START + period - 0.5 s, approached in sleeps of at most
1 s, each followed by a clock check, so an overrunning sleep can delay the next start by at most one short sleep's
overrun beyond the deadline margin.  Period and overrun flag come from next_sleep.sleep_for (unchanged rule of ruling
b1577e1e section 2: 60 s start to start in the identity phase, 1800 s afterwards).
wait_until(start, judge_next, clock, sleeper) -> (overrun_bool, period, waited_until)
usage: python -I -B wait_until.py START_EPOCH JUDGE_NEXT   (waits, then prints "WAITED ... OVERRUN <0|1>")"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from next_sleep import sleep_for  # noqa: E402

MARGIN = 0.5
CHUNK = 1.0


def wait_until(start, judge_next, clock=time.time, sleeper=time.sleep):
    _, overrun, period = sleep_for(start, clock(), judge_next)
    deadline = start + period - MARGIN
    while True:
        rem = deadline - clock()
        if rem <= 0:
            break
        sleeper(min(CHUNK, rem))
    return overrun, period, clock()


if __name__ == '__main__':
    t0 = float(sys.argv[1])
    ov, p, t = wait_until(t0, sys.argv[2])
    print('WAITED until %.3f start %.3f gap %.3f PERIOD %d OVERRUN %d' % (t, t0, t - t0, int(p), int(ov)))
