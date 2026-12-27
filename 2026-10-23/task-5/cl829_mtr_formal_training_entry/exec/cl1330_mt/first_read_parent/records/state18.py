"""Two cases of the second look, after its driver real.py, through parent41.py on the 25-window set.
  stale_state  an analysis of 06 fails until <flag> exists: accept, then check; it is then sealed in finish_03 and the process dies in the
               acceptance. The same line must close 06 from the last state and go on to the joint step.
  no_product   F_product cannot be written: 'accept' must not be offered, nor taken for the closing.
  gap          an analysis of 06 never succeeds and the process dies in its second finish(): a person can still let 06 through.
Usage: state18.py <folder with code/ and rehearsal/> <parts.json> <rehearsal root> <case>"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

Q, W, case = Path(sys.argv[1]).resolve(), Path(sys.argv[3]).resolve(), sys.argv[4]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
faults, mine, script = dict(stale_state=([], ['until_flag'], ['accept', 'FLAG+check']), no_product=(['write:F_product:999'], [], ['end']), gap=(['lasting'], ['die_in_finish'], []))[case]
k = 1
while (W / ('%s_%02d' % (case, k))).exists():
    k += 1
here = W / ('%s_%02d' % (case, k))
here.mkdir(mode=0o700)
hooks, note = Path(__file__).resolve().with_name('hooks18.py'), here / 'opened_labels.txt'
release, sha = issue41.issue(here / 'issue', Q / 'code', J(sys.argv[2]), root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated='none', note=str(note), mine={'seed_20261006': mine}, flag=str(here / 'flag'), hooks41=str(Q / 'rehearsal/hooks41.py'))))
root, bad = here / 'root', 0


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '\n       observed', got, '\n       expected', want)


def entry():
    return subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'all'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)


p, seen = entry(), []
while p.poll() is None:
    for h in sorted((root / 'admin').glob('HOLD_*.json')) if (root / 'admin').exists() else ():
        try:
            x = None if h.name in [n for n, *_ in seen] else J(h)
        except ValueError:
            x = None
        if x:
            act = script[len(seen)]
            seen.append((h.name, x['state'], x['allowed']))
            if act.startswith('FLAG+'):
                (here / 'flag').touch()
                act = act[5:]
            new = root / 'orders' / 'part'
            new.write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=act, by='rehearsal')))
            os.replace(new, root / 'orders' / h.name.replace('HOLD', 'ORDER'))
    time.sleep(.2)
admin = root / 'admin'


def let_through():
    st = sorted(admin.glob('STATE_20261006_*.json'))[-1]
    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(st.read_bytes()), action='accept', by='rehearsal')))
    p = entry()
    p.wait()
    return p.returncode


if case == 'no_product':
    check('asked once; accept is not offered', seen, [('HOLD_20261006_01.json', 'records_open', ['finish', 'end'])])
    check('exit, no hand-over', (p.returncode, (admin / 'HANDED_20261006.json').exists()), (20, False))
    check('the same line, with a right order for the closing: refused, 07 is not started', (let_through(), (admin / 'HANDED_20261006.json').exists(), len(list(admin.glob('ACCESS_*')))), (10, False, 1))
    check('label files opened', len(note.read_text().splitlines()), 2)
elif case == 'gap':
    check('nobody was asked; the process died', (seen, p.returncode, (admin / 'HANDED_20261006.json').exists()), ([], 9, False))
    p = entry()
    p.wait()
    check('without an order the closing refuses', (p.returncode, (admin / 'HANDED_20261006.json').exists()), (10, False))
    rc = let_through()
    x = J(admin / 'HANDED_20261006.json')
    check('with it 06 is closed, 07 and 08 follow, the joint step names what is missing', (rc, x['acceptance'], x['judged'] != 'none', x['open'], len(list(admin.glob('HANDED_*.json')))), (1, 1, True, ['F_endpoint'], 3))
    check('label files opened, each once', (len(note.read_text().splitlines()), len(set(note.read_text().splitlines()))), (6, 6))
else:
    states = sorted(admin.glob('STATE_20261006_*.json'))
    check('asked twice', [y[1:] for y in seen], [('records_open', ['finish', 'accept', 'end']), ('acceptance_refused', ['check', 'accept', 'end'])])
    check('the process died; the last state names the folder with the record made last', (p.returncode, (admin / 'HANDED_20261006.json').exists(), Path(J(states[-1])['folders'][-1]).name, J(states[-1])['open']), (9, False, 'finish_03', []))
    p = entry()
    p.wait()
    x = J(admin / 'HANDED_20261006.json')
    check('the same line closes 06 and goes on to the end', (p.returncode, x['acceptance'], x['judged'], x['closed'][:15]), (0, 0, 'none', 'from the sealed'))
    check('label files opened, each once', (len(note.read_text().splitlines()), len(set(note.read_text().splitlines()))), (6, 6))
print('failed=%d' % bad)
sys.exit(bad > 0)
