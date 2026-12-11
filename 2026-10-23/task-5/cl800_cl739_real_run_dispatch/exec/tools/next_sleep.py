"""CL800 poll timing (ruling RULING_CL800_POLL_AND_START_r2.md b1577e1e, section 2): start-to-start spacing.
From the launch until both identity group processes have exited, consecutive polls START at most 60 s apart (not 60 s
after the previous one ends); a poll that itself took more than 60 s is followed at once and flagged OVERRUN.  After the
identity phase: at most every 1800 s, start to start.  The phase is read from judge_poll.py's NEXT (judge unchanged):
NEXT 1800 means the identity phase is over; NEXT 60 or 300 means it is not (both become 60 here).
sleep_for(start_epoch, now_epoch, judge_next) -> (sleep_seconds, overrun_bool, period)
usage: python -I -B next_sleep.py START_EPOCH NOW_EPOCH JUDGE_NEXT   (prints "SLEEP <s> PERIOD <p> OVERRUN <0|1>")"""
import sys

ATTENDED_PERIOD = 60.0     # annex r6 section 4 / ruling section 2: at most 60 s between poll starts
LATER_PERIOD = 1800.0      # dispatch r2 section 3 step 4: at most every 30 minutes after the identity phase


def sleep_for(start, now, judge_next):
    period = LATER_PERIOD if int(judge_next) == 1800 else ATTENDED_PERIOD
    elapsed = now - start
    return max(0.0, period - elapsed), elapsed > period, period


if __name__ == '__main__':
    s, o, p = sleep_for(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
    # whole seconds, rounded down, less 1 s for the loop's own overhead after NOW (awk, process start), so the next start
    # is never later than START + period because of the loop itself
    print('SLEEP %d PERIOD %d OVERRUN %d' % (int(max(0.0, s - 1.0)), int(p), int(o)))
