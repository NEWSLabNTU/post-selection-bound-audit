"""Keeps my own reading of the disk out of the way of S5. Every 5 s it looks for how much of the time the S5 processes ran or stood ready to run
(/proc/<pid>/stat for the start time, /proc/<pid>/schedstat; nothing else of theirs). What is missing to 100 % they waited, for the disk or the card. It writes one number of
MB/s into a file that only my programs look at: the floor at once when the slowest of them has less than 80 %, half as much again and 3 more when all have 88 % or more.
Supersedes govern241_r2.py (kept), which took the processor share alone: builds of another user take the cores from S5 too, and no reading of mine changes that.
Usage: govern241_r3.py <file> <share: MB/s in all divided by this> <floor> <ceiling> <hours> <pid>..."""
import os
import sys
import time
from pathlib import Path

out, share, floor, top, hours, pids = Path(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6:]
HERE = Path(__file__).resolve().parent
PROC = Path(os.environ.get('GOVERN_PROC', '/proc'))      # another folder in the try on the PC
STEP = float(os.environ.get('GOVERN_STEP', '5'))


def ticks():
    """pid -> (start time of the process, seconds it ran, seconds it ran or was ready): a number that is given to another process does not count as S5"""
    got = {}
    for p in pids:
        try:
            x = (PROC / p / 'stat').read_text().rsplit(')', 1)[1].split()
            ran, ready = map(int, (PROC / p / 'schedstat').read_text().split()[:2])
            got[p] = (x[19], ran / 1e9, (ran + ready) / 1e9)
        except (OSError, IndexError, ValueError):
            pass
    return got


def put(rate):
    new = out.with_name(out.name + '.new')
    new.write_text('%.2f\n' % (rate / share))
    os.replace(new, out)


rate, first, a, end, said = floor, {p: x[0] for p, x in ticks().items()}, ticks(), time.time() + 3600 * hours, None
empty, seen = 0, []
put(rate)
print(time.strftime('%F %T'), 'watching', sorted(first), 'start at', rate, 'MB/s in all', flush=True)
while time.time() < end and not (HERE / 'STOP_GOVERN').exists():
    t = time.time()
    time.sleep(STEP)
    b, dt = ticks(), time.time() - t
    got, ran = [[100. * (b[p][k] - a[p][k]) / dt for p in b if p in a and b[p][0] == first.get(p)] for k in (2, 1)]
    a = b
    empty = 0 if got else empty + 1
    if not got:
        new = top if empty >= 3 else rate              # three looks in a row
    elif min(got) < 80:
        new = floor
    elif min(got) >= 88:
        new = min(top, 1.5 * rate + 3)
    else:
        new = rate
    seen.append((sum(got) / max(1, len(got)), sum(ran) / max(1, len(ran))))
    if new != rate and (new in (floor, top) or rate in (floor, top)) or said is None or time.time() - said > 600:
        print(time.strftime('%F %T'), 'S5 ran or ready %', ' '.join('%.0f' % x for x in got) or 'none is there', '-> %.1f MB/s in all | S5 since the last line: ran or ready %.0f, ran %.0f' % (new, *(sum(x) / len(x) for x in zip(*seen))), flush=True)
        seen = []
        said = time.time()
    rate = new
    put(rate)
print(time.strftime('%F %T'), 'EXIT 0', flush=True)
