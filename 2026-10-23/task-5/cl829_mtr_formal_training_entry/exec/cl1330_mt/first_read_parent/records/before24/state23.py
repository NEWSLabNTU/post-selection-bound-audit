"""The hand-over of a seed whose process died before its last state named every sealed record, through parent41.py on the 25-window set.
  c_pass     died while C was read: closed only with an order, C named as missing; 07, 08 and the joint step follow
  all_there  C refused by itself, died before the first state: closed without an order
  product    F_product sealed by finish(), died in the analyses after it: an order, the joint step names what is missing
  sealed     the open record sealed by finish(), died before the next state: closed without an order, all accepted
  memory     the first state could not be written for want of memory, the person ends the process: closed without an order
  spare      everything but F and C sealed on the spare disk, died before the next state: closed without an order
  changed    a byte of a sealed record differs: refused; a cut line in the log: passed over; a record without its line: an order
The joint verdict of a run without a fault on this set is 2: all accepted, some values held back.
Usage: state23.py <folder with code/ and rehearsal/> <parts.json> <rehearsal root> <case>"""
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
faults, mine = dict(c_pass=([], ['die_in_C']), all_there=(['C_shard'], ['die_at_note']), product=(['write:F_product:2', 'bias_stream'], ['die_after_product']),
                    sealed=(['ends_stream'], ['die_after_finish:1']), memory=([], ['memory']), spare=(['root_records'], ['die_after_finish:2']),
                    changed=(['ends_stream'], ['die_after_finish:1']))[case]
k = 1
while (W / ('%s_%02d' % (case, k))).exists():
    k += 1
here = W / ('%s_%02d' % (case, k))
here.mkdir(mode=0o700)
hooks, note, more = Path(__file__).resolve().with_name('hooks23.py'), here / 'opened_labels.txt', {}
if case == 'spare':
    (here / 'spare').mkdir(mode=0o700)
    more = dict(spare_root=str(here / 'spare'))
release, sha = issue41.issue(here / 'issue', Q / 'code', J(sys.argv[2]), root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated='none', note=str(note), mine={'seed_20261006': mine}, hooks41=str(Q / 'rehearsal/hooks41.py'))), **more)
root, admin, bad = here / 'root', here / 'root/admin', 0
handed, states = admin / 'HANDED_20261006.json', lambda: sorted(admin.glob('STATE_20261006_*.json'))


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '\n       observed', got, '\n       expected', want)


def entry(answer=None):
    """The one line of the entry. answer: what the person says to every question."""
    p = subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'all'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    asked = []
    while p.poll() is None:
        for h in sorted(admin.glob('HOLD_*.json')) if admin.exists() else ():
            o = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            if not o.exists() and answer:
                try:
                    x = J(h)
                except ValueError:
                    continue
                asked.append((x['state'], x['allowed']))
                (root / 'orders/part').write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=answer, by='rehearsal')))
                os.replace(root / 'orders/part', o)
        time.sleep(.2)
    said = [json.loads(x) for x in p.stdout.read().splitlines()]
    return p.returncode, asked, said


def order():
    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(states()[-1].read_bytes()), action='accept', by='rehearsal')))


def last_word():
    return json.loads(sorted(admin.glob('20261006_*.out'))[-1].read_bytes().splitlines()[-1]).get('category')


def right(x):
    """Every record of the hand-over has the digest of its file, and nothing sealed is left out."""
    there = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}
    return there == x['handed']['receipts']


def chain(rc, acceptance, judged, joint, is_open, failure, folders):
    code, _, _ = entry()
    x = J(handed)
    check('the chain: exit, acceptance of 06, let through by a person, open, why C is not there',
          (code, x['acceptance'], x['judged'] != 'none', x['open'], x['handed']['failure']), (rc, acceptance, judged, is_open, failure))
    check('folders; the hand-over names every sealed record with its digest', ([Path(f).name for f in x['folders']], right(x)), (folders, True))
    check('three hand-overs; acceptance of the joint step', (len(list(admin.glob('HANDED_*.json'))), [J(p)['acceptance'] for p in sorted(admin.glob('JOINT_step_*.json'))]), (3, [joint]))
    check('label files opened, each once', (len(note.read_text().splitlines()), len(set(note.read_text().splitlines()))), (6, 6))


first = entry('end')
if case == 'memory':
    check('the person is asked once and ends it', (first[0], first[1], len(states())), (20, [('unexpected', ['end'])], 0))
else:
    check('the process of 06 is gone; states on disk; no hand-over', (first[0], first[1], len(states()), handed.exists()), (9, [], dict(c_pass=0, all_there=0, spare=2).get(case, 1), False))
if case in ('c_pass', 'product'):
    n = len(states())
    code, _, said = entry()
    check('the same line without an order: refused, the state is made from the files, 07 is not started',
          (code, last_word(), len(states()) - n, handed.exists(), len(list(admin.glob('ACCESS_*')))), (10, 'acceptance_refused', 1, False, 1))
    order()
    if case == 'c_pass':
        chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])
    else:
        chain(1, 1, True, 1, ['F_profile', 'C_profile'], None, ['stage_01', 'finish_01'])
elif case == 'changed':
    p, log = root / 'records_20261006/finish_01/F_endpoint_2', admin / 'STORE_20261006.jsonl'
    was, lines = p.read_bytes(), log.read_bytes()
    p.write_bytes(was[:-1] + bytes([was[-1] ^ 1]))
    check('one byte of a sealed record differs: refused, no state is made', (entry()[0], last_word(), len(states()), handed.exists()), (10, 'records_changed', 1, False))
    p.write_bytes(was)
    kept = [x for x in lines.splitlines(True) if b'"F_endpoint_2"' not in x]
    check('the line of that record is in the log once', len(lines.splitlines()) - len(kept), 1)
    log.write_bytes(b''.join(kept) + b'{"arm":"F_endpoint_2","at":"2026')
    check('its line cut off: not without a person', (entry()[0], last_word(), J(states()[-1])['unlogged'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint_2'], [], False))
    order()
    chain(0, 0, True, 2, [], None, ['stage_01', 'finish_01'])
else:
    chain(0, 3 if case == 'all_there' else 0, False, 3 if case == 'all_there' else 2, [], 'Refused' if case == 'all_there' else None,
          dict(sealed=['stage_01', 'finish_01'], spare=['stage_01', 'finish_01', 'finish_02']).get(case, ['stage_01']))
print('failed=%d' % bad)
sys.exit(bad > 0)
