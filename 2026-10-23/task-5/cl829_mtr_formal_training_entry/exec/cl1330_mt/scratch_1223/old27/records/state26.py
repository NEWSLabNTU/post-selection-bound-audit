"""The hand-over of a seed whose C broke off and whose process died before a person had let it go, through parent41.py on the 25-window set.
  waits       gone while it waits for the answer about C: not closed without a person, C named
  first       gone before its first STATE: the same (state25 all_there, which was closed without a person before)
  in_again    given again, gone in the second C: the first stage counts, with the finish folder that belongs to it, C named
  whole       given again, whole, gone before the next STATE: the second stage counts, closed without a person
  completed   given again, a record of C sealed by finish(), gone before the next STATE: the same, with the folder that completes stage 2
  differs     given again, another number in F, gone while it waits: the first stage counts, C and the record are named
  not_whole   given again, C is there but a record of F is not, gone while it waits: the first stage counts, C named
  no_state    as differs, and every STATE is gone: still the first stage
  asks_late   the fit failed, given again, another F whose product needs finish(); gone while it waits: the product is there, F is named
  broken      given again, another F, and then its fit fails; gone while it waits: the first stage counts, C and F are named
Usage: state26.py <folder with code/, rehearsal/ and records/> <parts.json> <rehearsal root> <case>"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

Q, W, case = Path(sys.argv[1]).resolve(), Path(sys.argv[3]).resolve(), sys.argv[4]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
import generated41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
faults, mine, answers, held, noted = dict(
    waits=(['write:C:1'], ['die_waiting:1'], [], 1, 1), first=(['write:C:1'], ['die_at_state:1'], [], 0, 0),
    in_again=(['C_breaks:1', 'bias_stream'], ['die_in_again'], ['stage'], 1, 2), whole=(['write:C:1'], ['die_at_state:2'], ['stage'], 1, 1),
    completed=(['write:C:1', 'write:C_product:2'], ['die_after_finish:1'], ['stage'], 1, 1),
    not_whole=(['write:C:1'], ['late', 'die_waiting:2'], ['stage'], 2, 1),
    asks_late=(['stage', 'moved_truth', 'write:F_product:2'], ['die_waiting:2'], ['stage'], 2, 2),
    broken=(['write:C:1', 'moved_truth'], ['second_fit', 'die_waiting:2'], ['stage'], 2, 1),
    differs=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1), no_state=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1))[case]
MADE = 'none' if sys.argv[2].endswith('parts.json') else json.loads(Path(sys.argv[2]).read_bytes())      # parts.json of files on the disk, or generated.json
PARTS = J(sys.argv[2]) if MADE == 'none' else generated41.Generated(**MADE).entries()
k = 1
while (W / ('%s_%02d' % (case, k))).exists():
    k += 1
here = W / ('%s_%02d' % (case, k))
here.mkdir(mode=0o700)
hooks, note = Path(__file__).resolve().with_name('hooks26.py'), here / 'opened_labels.txt'
release, sha = issue41.issue(here / 'issue', Q / 'code', PARTS, root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk' if MADE == 'none' else 'generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated=MADE, note=str(note), mine={'seed_20261006': mine}, hooks41=str(Q / 'rehearsal/hooks41.py'),
              hooks24=str(hooks.with_name('hooks24.py')))))
root, admin, bad = here / 'root', here / 'root/admin', 0
handed, states = admin / 'HANDED_20261006.json', lambda: sorted(admin.glob('STATE_20261006_*.json'))


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '\n       observed', got, '\n       expected', want)


def entry(answers=()):
    p = subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'all'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while p.poll() is None:
        for h, action in zip(sorted(admin.glob('HOLD_*.json')) if admin.exists() else (), answers):
            o = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            if not o.exists():
                try:
                    J(h)
                except ValueError:
                    continue
                (root / 'orders/part').write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=action, by='rehearsal')))
                os.replace(root / 'orders/part', o)
        time.sleep(.2)
    p.communicate()
    return p.returncode


def last_word():
    return json.loads(sorted(admin.glob('20261006_*.out'))[-1].read_bytes().splitlines()[-1]).get('category')


code = entry(answers)
check('the process of 06 is gone; questions, states, no hand-over', (code, len(list(admin.glob('HOLD_*'))), len(states()), handed.exists()), (9, held, noted, False))
if held == 2:
    check('why it waits the second time', [J(sorted(admin.glob('HOLD_*'))[-1])[k] for k in ('state', 'differs')] + [J(sorted(admin.glob('HOLD_*'))[-1])['fault']['category']],
          dict(not_whole=['C_failed', [], 'F_not_whole'], broken=['F_differs', ['F'], 'none'], asks_late=['F_differs', ['F'], 'F_differs']).get(case, ['F_differs', ['F_statistics'], 'F_differs']))
if case == 'not_whole':
    check('the record that is missing', J(sorted(admin.glob('HOLD_*'))[-1])['fault']['records'], ['F_profile'])
if case == 'no_state':
    for p in states():
        shutil.move(str(p), str(here / p.name))
alone, C_there = case in ('whole', 'completed'), case in ('whole', 'completed', 'asks_late')
folders = dict(in_again=['stage_01', 'finish_01'], whole=['stage_02'], completed=['stage_02', 'finish_01_of_02'], asks_late=['stage_02', 'finish_01_of_02']).get(case, ['stage_01'])
if not alone:
    code = entry()
    x = J(states()[-1])
    check('not without a person: C is named, and a record of F that came out otherwise', (code, last_word(), x['open'], x.get('changed', []), x['differs'], handed.exists(), len(list(admin.glob('ACCESS_*')))),
          (10, 'acceptance_refused', [] if C_there else ['C'], [], dict(asks_late=['F'], differs=['F_statistics'], no_state=['F_statistics'], broken=['F']).get(case, []), False, 1))
    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(states()[-1].read_bytes()), action='accept', by='rehearsal')))
code, x = entry(), J(handed)
there = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}
check('the chain: exit, acceptance of 06, let through, open, why C is not there', (code, x['acceptance'], x['judged'] != 'none', x['open'], x['handed']['failure']),
      (0, 0, not alone, [], None) if C_there else (0, 3, True, ['C'], 'OSError'))
check('folders; every sealed record there with its digest', ([Path(f).name for f in x['folders']], x['handed']['receipts'] == there), (folders, True))
check('three hand-overs; acceptance of the joint step', (len(list(admin.glob('HANDED_*.json'))), [J(p)['acceptance'] for p in admin.glob('JOINT_step_*.json')]), (3, [2 if C_there else 3]))
check('label files opened, each once', (len(note.read_text().splitlines()), len(set(note.read_text().splitlines()))), (6, 6))
print('failed=%d' % bad)
sys.exit(bad > 0)
