"""The hand-over of a seed whose process died before its last state named every sealed record, through parent41.py on the 25-window set.
  c_pass     died while C was read: closed only with an order, C named as missing; 07, 08 and the joint step follow
  all_there  C refused by itself, died before the first state: closed only with an order, C named as missing
  product    F_product sealed by finish(), died in the analyses after it: an order, the joint step names what is missing
  sealed     the open record sealed by finish(), died before the next state: closed without an order, all accepted
  memory     the first state could not be written for want of memory, the person ends the process: closed without an order
  spare      everything but F and C sealed on the spare disk, died before the next state: closed without an order
  changed    a byte of a sealed record differs: an order; a cut line in the log: passed over; a record without its line: an order
  damaged    died before HANDED; F_product damaged: refused for good; F_endpoint damaged: an order, the other tables go on
  journal    died before HANDED; the journal of F damaged: an order; the joint tables are written, their acceptance refuses
  gone       a record on the spare disk, the disk is not there: said, no hand-over; the disk is back: closed without an order
  noroot     everything but F and C on the spare disk, which is not there: refused by name; the disk is back: closed without an order
  back       died while C was read, a record away and back again: C is still named as missing
  noC        the journal of C and all states gone: an order, C named; its tables go on, for the digest stands in the header of C_product
  noF        the journal of F gone, no state: the same; the joint tables are written, their acceptance refuses
  statekey   a letter of a name in the last STATE differs: passed over by name, an order, all goes on
  digit      a digit of the digest of F_product in the last STATE differs: the same
  logline    a letter of one line of the log differs, all states whole: closed without an order
  stages     a second stage that died just behind F_product (made by copying): the first one is used, only C is missing
  mount      the folder of the spare disk itself not there: the parent says where to look; it is back: closed without an order
The joint verdict of a run without a fault on this set is 2: all accepted, some values held back.
After state24.py, for edit25. Usage: state25.py <folder with code/ and rehearsal/> <parts.json> <rehearsal root> <case>"""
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
faults, mine = dict(c_pass=([], ['die_in_C']), all_there=(['C_shard'], ['die_at_note']), product=(['write:F_product:2', 'bias_stream'], ['die_after_product']),
                    sealed=(['ends_stream'], ['die_after_finish:1']), memory=([], ['memory']), spare=(['root_records'], ['die_after_finish:2']),
                    changed=(['ends_stream'], ['die_after_finish:1']), damaged=([], ['die_at_handed']), journal=([], ['die_at_handed']), noC=([], ['die_at_handed']),
                    noF=([], ['die_at_note']), statekey=([], ['die_at_handed']), digit=([], ['die_at_handed']), logline=([], ['die_at_handed']), stages=([], ['die_in_C']),
                    mount=(['write:F_endpoint:4'], ['die_at_handed']),
                    gone=(['write:F_endpoint:4'], ['die_at_handed']), noroot=(['root_records'], ['die_after_finish:2']), back=([], ['die_in_C']))[case]
MADE = 'none' if sys.argv[2].endswith('parts.json') else json.loads(Path(sys.argv[2]).read_bytes())      # parts.json of files on the disk, or generated.json
PARTS = J(sys.argv[2]) if MADE == 'none' else generated41.Generated(**MADE).entries()
k = 1
while (W / ('%s_%02d' % (case, k))).exists():
    k += 1
here = W / ('%s_%02d' % (case, k))
here.mkdir(mode=0o700)
hooks, note, more = Path(__file__).resolve().with_name('hooks24.py'), here / 'opened_labels.txt', {}
if case in ('spare', 'gone', 'noroot', 'mount'):
    (here / 'spare').mkdir(mode=0o700)
    more = dict(spare_root=str(here / 'spare'))
release, sha = issue41.issue(here / 'issue', Q / 'code', PARTS, root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk' if MADE == 'none' else 'generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated=MADE, note=str(note), mine={'seed_20261006': mine}, hooks41=str(Q / 'rehearsal/hooks41.py'))), **more)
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


def flip(p):
    b = p.read_bytes()
    p.write_bytes(b[:-1] + bytes([b[-1] ^ 1]))


def last_said():
    return json.loads(sorted(admin.glob('20261006_*.out'))[-1].read_bytes().splitlines()[-2])


def order():
    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(states()[-1].read_bytes()), action='accept', by='rehearsal')))


def last_word():
    return json.loads(sorted(admin.glob('20261006_*.out'))[-1].read_bytes().splitlines()[-1]).get('category')


def right(x):
    """Every record of the hand-over has the digest of its file, and nothing sealed is left out."""
    there = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}
    other = sorted(k for k in there.keys() | x['handed']['receipts'].keys() if there.get(k) != x['handed']['receipts'].get(k))
    return other == x.get('changed', [])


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
    check('the process of 06 is gone; states on disk; no hand-over', (first[0], first[1], len(states()), handed.exists()), (9, [], dict(c_pass=0, all_there=0, spare=2, back=0, noroot=2, gone=4, damaged=2, journal=2, noC=2, noF=0, statekey=2, digit=2, logline=2, stages=0, mount=4).get(case, 1), False))      # one after each stage or finish, one before the acceptance
if case in ('c_pass', 'all_there', 'product'):
    n = len(states())
    code, _, said = entry()
    check('the same line without an order: refused, the state is made from the files, 07 is not started',
          (code, last_word(), len(states()) - n, handed.exists(), len(list(admin.glob('ACCESS_*')))), (10, 'acceptance_refused', 1, False, 1))
    order()
    if case != 'product':
        chain(0, 3, True, 3, ['C'], 'the_process_ended' if case == 'c_pass' else 'Refused', ['stage_01'])
    else:
        chain(1, 1, True, 1, ['F_profile', 'C_profile'], None, ['stage_01', 'finish_01'])
elif case == 'changed':
    p, log = root / 'records_20261006/finish_01/F_endpoint_2', admin / 'STORE_20261006.jsonl'
    was, lines = p.read_bytes(), log.read_bytes()
    flip(p)
    check('one byte of a sealed record differs: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], len(states()), handed.exists()), (10, 'acceptance_refused', ['F_endpoint_2'], 2, False))
    p.write_bytes(was)
    kept = [x for x in lines.splitlines(True) if b'"F_endpoint_2"' not in x]
    check('the line of that record is in the log once', len(lines.splitlines()) - len(kept), 1)
    log.write_bytes(b''.join(kept) + b'{"arm":"F_endpoint_2","at":"2026')
    check('its line cut off: not without a person', (entry()[0], last_word(), J(states()[-1])['unlogged'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint_2'], [], False))
    order()
    chain(0, 0, True, 2, [], None, ['stage_01', 'finish_01'])
elif case == 'damaged':
    stage, live = root / 'records_20261006/stage_01', J(states()[-1])['handed']['receipts']
    flip(stage / 'F_product')
    check('F_product damaged: refused, no state is made', (entry()[0], last_word(), len(states()), handed.exists()), (10, 'records_changed', 2, False))
    flip(stage / 'F_product')
    flip(stage / 'F_endpoint')
    check('F_endpoint damaged: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint'], [], False))
    order()
    chain(1, 1, True, 1, [], None, ['stage_01'])
    check('the digests are those the live process gave', J(handed)['handed']['receipts'] == live, True)
elif case == 'journal':
    flip(root / 'records_20261006/stage_01/F')
    check('F damaged: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F'], [], False))
    order()
    chain(1, 1, True, 1, [], None, ['stage_01'])        # all is written; check_extra42 takes the window names from the F journals and refuses this one
elif case in ('gone', 'noroot'):
    disk = here / 'spare' / case / 'records_20261006' if (here / 'spare' / case).exists() else here / 'spare/records_20261006'
    shutil.move(str(disk), str(here / 'away'))
    code = entry()[0]
    if case == 'gone':
        check('the disk is not there: said, named', (code, last_word(), last_said()['state'][:28], J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()),
              (10, 'acceptance_refused', 'the spare disk is not there:', ['F_endpoint_5'], [], False))
    else:
        check('the disk is not there: said', (code, last_word(), len(states()), handed.exists()), (10, 'spare_disk_absent', 2, False))
    shutil.move(str(here / 'away'), str(disk))
    chain(0, 0, False, 2, [], None, ['stage_01', 'finish_01', 'finish_02'])
elif case == 'back':
    p = root / 'records_20261006/stage_01/F_endpoint'
    shutil.move(str(p), str(here / 'F_endpoint'))
    check('a record away: named beside C', (entry()[0], last_word(), J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint', 'C'], False))
    shutil.move(str(here / 'F_endpoint'), str(p))
    check('it is back: C is still named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', ['C'], [], False))
    order()
    chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])
elif case == 'noC':
    for p in [root / 'records_20261006/stage_01/C', *states()]:
        shutil.move(str(p), str(here / p.name))
    check('no journal of C, no state: not without a person, C named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', [], ['C'], False))
    order()
    chain(0, 1, True, 2, [], None, ['stage_01'])
elif case == 'noF':
    shutil.move(str(root / 'records_20261006/stage_01/F'), str(here / 'F'))
    check('no journal of F, no state: not without a person, F named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', [], ['F'], False))
    order()
    chain(1, 1, True, 1, [], None, ['stage_01'])
elif case in ('statekey', 'digit'):
    p, live = states()[-1], J(states()[0])['handed']['receipts']
    was = p.read_bytes()
    if case == 'statekey':
        p.write_bytes(was.replace(b'"receipts"', b'"receiptz"'))
    else:
        d = live['F_product'].encode()
        p.write_bytes(was.replace(d, d[:-1] + (b'0' if d[-1:] != b'0' else b'1')))
    check('one letter differs', p.read_bytes() != was, True)
    check('that STATE is passed over by name, nothing else is wrong', (entry()[0], last_word(), J(states()[-1])['passed_over'], J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()),
          (10, 'acceptance_refused', [p.name], [], [], False))
    order()
    chain(0, 0, True, 2, [], None, ['stage_01'])
    check('the digests are those the live process gave', J(handed)['handed']['receipts'] == live, True)
elif case == 'logline':
    p = admin / 'STORE_20261006.jsonl'
    was = p.read_bytes()
    p.write_bytes(was.replace(b'"event"', b'"evenu"', 1))
    check('one letter differs', p.read_bytes() != was, True)
    chain(0, 0, False, 2, [], None, ['stage_01'])
elif case == 'stages':
    one, two, log = root / 'records_20261006/stage_01', root / 'records_20261006/stage_02', admin / 'STORE_20261006.jsonl'
    two.mkdir(mode=0o700)
    for k in ('F', 'F_product'):
        shutil.copyfile(one / k, two / k)
        with open(log, 'ab') as f:
            f.write(next(x for x in log.read_bytes().splitlines(True) if b'"arm":"%s"' % k.encode() in x))
    check('only C is missing', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], [Path(f).name for f in J(states()[-1])['folders']]), (10, 'acceptance_refused', ['C'], [], ['stage_01']))
    order()
    chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])
elif case == 'mount':
    shutil.move(str(here / 'spare'), str(here / 'away'))
    code, _, said = entry()
    check('the disk is not there: the parent says where to look', (code, said[-1]['category'], 'is the disk there?' in said[-1].get('look', ''), handed.exists()), (10, 'folder_absent', True, False))
    shutil.move(str(here / 'away'), str(here / 'spare'))
    chain(0, 0, False, 2, [], None, ['stage_01', 'finish_01', 'finish_02'])
else:
    chain(0, 0, False, 2, [], None,
          dict(sealed=['stage_01', 'finish_01'], spare=['stage_01', 'finish_01', 'finish_02']).get(case, ['stage_01']))
print('failed=%d' % bad)
sys.exit(bad > 0)
