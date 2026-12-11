"""CL739 supplement 09 r3 test stand-in (not part of the pipeline): a time limit delivered by a signal inside the
main process (setitimer + SIGALRM handler that raises), around the r3 injection: SIGALRM, SIGINT and SIGTERM
blocked, then a busy loop.  Used by P33 as a must-fail case: launched like the real chain, it does not end at its
2 s limit, because the handler never runs.  posix only."""
import signal
import sys


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout()


sys.stderr.write('[cl739] section 3 start (stand-in)\n')
sys.stderr.flush()
signal.signal(signal.SIGALRM, on_alarm)
signal.setitimer(signal.ITIMER_REAL, 2.0)
try:
    signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGALRM, signal.SIGINT, signal.SIGTERM})
    while True:
        pass
except Timeout:
    sys.stderr.write('[cl739] stand-in timed out\n')
    sys.exit(5)
