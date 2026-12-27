"""Can read53.py say no? One finished pair of small runs of pre06_53.py that passes, and copies of it with one thing changed. Each case names the asked things that must not hold.
Usage: test_read53.py <folder of a passing pair of runs> <kept rows> <new folder for the copies>"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
base, kept, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
J = lambda p: json.loads(p.read_bytes())
out.mkdir()


def folder(here, which):
    return Path(J(here / which / 'root/admin/HANDED_20261006.json')['folders'][-1])


def change(p, name, k, by):
    """Adds by to one number of one array of a record."""
    b = bytearray(p.read_bytes())
    i = b.index(b'\n') + 1
    for a, s in json.loads(bytes(b[:i]))['arrays']:
        if a == name:
            v = np.frombuffer(b, '<f8', 1, i + 8 * k)[0] + by
            b[i + 8 * k:i + 8 * k + 8] = np.array([v], '<f8').tobytes()
        i += 8 * int(np.prod(s))
    p.write_bytes(bytes(b))


def place(p, here, acted):
    """Where in gain the value of the first window stands in which S acted: at the replacement S chose, or beside it."""
    import read53_records as r
    s, g = r.record(p / 'F_statistics')[1], r.record(p / 'F_gain')[1]
    size = g['replacements'].astype(int)
    first, at = np.cumsum(size) - size, np.flatnonzero((s['S_choice'] >= 0) & (size > 1))
    i = at[0]
    j = int(s['S_choice'][i])
    return int(first[i] + (j if acted else (j + 1) % size[i]))


def swap(a, b):
    def f(here):
        m = J(here / 'MADE.json')
        shutil.rmtree(here / a)
        shutil.copytree(here / b, here / a)
        m[a]['truth'] = m[b]['truth']
        (here / 'MADE.json').write_text(json.dumps(m))
        h = here / a / 'root/admin/HANDED_20261006.json'
        x = J(h)
        x['folders'] = [str(Path(str(here / a)) / Path(p).relative_to(here / b)) for p in x['folders']]
        h.write_text(json.dumps(x))
    return f


def refused(here):
    p = sorted((here / 'blank/root/admin').glob('CHECK_20261006_*.json'))[-1]
    x = J(p)
    x['out'] = 'HELD  NOT TO BE USED, F_pick: other draws than item 12a\n' + x['out']
    p.write_text(json.dumps(x))


GAIN = 'F_gain at the place S chose against W1: within 1e-7 mm'
EVERY = 'F_gain of every replacement against the definition, worked out anew: within 1e-7 mm'
THERE = 'the two records are there, at the first try'
CASES = {
    'as it is': (lambda h: None, []),
    'a gain moved by 5e-8 mm, inside the limit': (lambda h: change(folder(h, 'planted') / 'F_gain', 'gain', place(folder(h, 'planted'), h, True), 5e-8), []),
    'the blank truth in the place of the planted one': (swap('planted', 'blank'), ['W4', 'W2']),
    'the planted truth in the place of the blank one': (swap('blank', 'planted'), ['W4', 'W2']),
    'the gain at the chosen place moved by 2e-7 mm': (lambda h: change(folder(h, 'planted') / 'F_gain', 'gain', place(folder(h, 'planted'), h, True), 2e-7), [GAIN, EVERY]),
    'a gain beside the chosen place moved by 2e-7 mm': (lambda h: change(folder(h, 'blank') / 'F_gain', 'gain', place(folder(h, 'blank'), h, False), 2e-7), [EVERY]),
    'F_gain is not there': (lambda h: (folder(h, 'blank') / 'F_gain').unlink(), [THERE]),
    'F_pick came at the second try': (lambda h: (folder(h, 'planted') / 'F_pick').rename(folder(h, 'planted') / 'F_pick_1'), [THERE]),
    'the acceptance says a kept record is not to be used': (refused, ['lines of the acceptance that name F_gain or F_pick']),
    'there was a stop': (lambda h: (h / 'planted/root/admin/HOLD_20261006_01.json').write_text('{}'), ['the stops']),
}
bad = 0
for k, (name, (f, want)) in enumerate(CASES.items()):
    here = out / ('%02d' % k)
    shutil.copytree(base, here)
    for which in ('planted', 'blank'):
        h = here / which / 'root/admin/HANDED_20261006.json'
        x = J(h)
        x['folders'] = [str(here / Path(p).resolve().relative_to(base)) for p in x['folders']]
        h.write_text(json.dumps(x))
    f(here)
    p = subprocess.run([sys.executable, '-B', '-s', str(HERE / 'read53.py'), str(here), kept], capture_output=True, text=True, encoding='utf-8')
    end = (p.stdout.splitlines() or [''])[-1]
    m = re.fullmatch(r'NOT AS ASKED (\d+) (\[.*\])', end)
    got = json.loads(m[2].replace("'", '"')) if m else p.stderr[-600:]
    ok = got == want and p.returncode == (1 if want else 0)
    bad += not ok
    print('ok ' if ok else 'BAD', name, '| observed', got, '| expected', want, flush=True)
print('RESULT', 'all %d as expected' % len(CASES) if not bad else '%d WRONG' % bad)
sys.exit(bad > 0)
