"""Keeps my own reading of the disk out of the way of S5. Every 5 s it reads how much processor the S5 processes got (/proc/<pid>/stat, nothing else of theirs)
and writes one number of MB/s into a file that only my programs look at: the floor at once when the slowest of them got less than 80 %, half as much again and 3 more
when all got 88 % or more. Measured on 2026-12-24 00:28 with my programs off its cores: reading 92 to 106 MB/s leaves S5 at 100 %, unless S5 is reading that disk itself.
Supersedes govern241.py (kept): it looked every 20 s, halved, and went up by 1 MB/s.
When none of them is there any more it writes the ceiling. It starts, ends and signals nothing. A file STOP_GOVERN beside it ends it.
Usage: govern241_r2.py <file> <share: MB/s in all divided by this> <floor> <ceiling> <hours> <pid>..."""
import os
import sys
import time
from pathlib import Path

out, share, floor, top, hours, pids = Path(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6:]
HERE, TICK = Path(__file__).resolve().parent, os.sysconf('SC_CLK_TCK') if hasattr(os, 'sysconf') else 100
PROC = Path(os.environ.get('GOVERN_PROC', '/proc'))      # another folder in the try on the PC
STEP = float(os.environ.get('GOVERN_STEP', '5'))


def ticks():
    """pid -> (start time of the process, processor ticks): a number that is given to another process does not count as S5"""
    got = {}
    for p in pids:
        try:
            x = (PROC / p / 'stat').read_text().rsplit(')', 1)[1].split()
            got[p] = (x[19], int(x[11]) + int(x[12]))
        except (OSError, IndexError):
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
    got = [100. * (b[p][1] - a[p][1]) / TICK / dt for p in b if p in a and b[p][0] == first.get(p)]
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
    seen.extend(got)
    if new != rate and (new in (floor, top) or rate in (floor, top)) or said is None or time.time() - said > 600:
        print(time.strftime('%F %T'), 'S5 processor %', ' '.join('%.0f' % x for x in got) or 'none is there', '-> %.1f MB/s in all | S5 since the last line %.0f' % (new, sum(seen) / max(1, len(seen))), flush=True)
        seen = []
        said = time.time()
    rate = new
    put(rate)
print(time.strftime('%F %T'), 'EXIT 0', flush=True)
