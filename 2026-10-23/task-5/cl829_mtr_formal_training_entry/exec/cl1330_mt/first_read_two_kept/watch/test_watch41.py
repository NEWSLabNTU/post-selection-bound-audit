"""look41.py and answer41.py against the folders admin/ and orders/ of made-up runs, copied and cut back to a moment of the run. Every expected value is
written here before the run. Usage: test_watch41.py <run41 base> <new folder>"""
import json
import os
import shutil
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

HERE, BASE, OUT, bad = Path(__file__).resolve().parent, Path(sys.argv[1]), Path(sys.argv[2]), 0
OUT.mkdir()


def run(tool, *a):
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(HERE / tool), *map(str, a)], capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout, r.stderr


def check(what, observed, expected):
    global bad
    bad += observed != expected
    print('ok  ' if observed == expected else 'FAIL', what, '\n       observed', observed, '\n       expected', expected)


def cut(case, name, drop=()):
    """A copy of admin/ and orders/ without the files named by their beginnings."""
    src = max((p for p in BASE.glob(case + '_[0-9]*') if (p / 'root/admin/HANDED_20261008.json').exists()), key=lambda p: json.loads((p / 'root/admin/START_20261006_01.json').read_bytes())['at']) / 'root'      # the newest that is over, by its record
    print('taken', src.parent.name)
    new = OUT / name
    for k in ('admin', 'orders'):
        shutil.copytree(src / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return new


def says(text, word):
    return any(word in x for x in text.splitlines())


later = ('START_20261007', 'EXIT_20261007', 'ACCESS_20261007', 'STORE_20261007', 'STATE_20261007', 'HOLD_20261007', 'CHECK_20261007', 'HANDED_20261007', 'START_20261008', 'EXIT_20261008',
         'ACCESS_20261008', 'STORE_20261008', 'STATE_20261008', 'HOLD_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT')
over = ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006')
r = cut('plain', 'whole')
rc, out, err = run('look41.py', r)
check('a run that is over and well', (rc, sum('the next seed may start' in x for x in out.splitlines()), says(out, 'EVENT')), (0, 3, False))
r = cut('plain', 'after06', later)
rc, out, err = run('look41.py', r)
check('06 over, nothing else: the four points', (rc, says(out, 'seed 20261006: EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes -> the next seed may start')), (0, True))

p = r / 'admin/HANDED_20261006.json'
whole = json.loads(p.read_bytes())
for what, change in (('judged by a person', dict(judged='a' * 64)), ('acceptance 3', dict(acceptance=3)), ('something open', dict(open=['C']))):
    p.write_bytes(json.dumps(dict(whole, **change)).encode())
    rc, out, _ = run('look41.py', r)
    check('06 handed over, ' + what, (rc, says(out, 'STOP, REPORT TO THE OWNER')), (7, True))
p.write_bytes(json.dumps(whole).encode())
k = r / 'admin/CHECK_20261006_01.json'
seen = json.loads(k.read_bytes())
for what, old, new in (('the gate failed', 'gate passed', 'gate failed'), ('C was not due', 'F ACCEPTED, C accepted', 'F ACCEPTED, C accepted or not due (gate failed)')):
    assert old in seen['out']
    k.write_bytes(json.dumps(dict(seen, out=seen['out'].replace(old, new))).encode())
    rc, out, _ = run('look41.py', r)
    check('06 handed over, ' + what, (rc, says(out, 'STOP, REPORT TO THE OWNER')), (7, True))

r = cut('C_again', 'holds', later + over + ('STATE_20261006_02', 'STATE_20261006_03'))
order = json.loads((r / 'orders/ORDER_20261006_01.json').read_bytes())
(r / 'orders/ORDER_20261006_01.json').unlink()
rc, out, err = run('look41.py', r)
check('waits for a person', (rc, says(out, 'HOLD_20261006_01.json sha256 ' + order['hold']), says(out, 'stage: this session, at once, only once'), says(out, 'accept: ONLY THE OWNER')), (3, True, True, True))
rc, out, err = run('look41.py', r, 30)
check('with time given it comes back at once', rc, 3)
words = OUT / 'words.txt'
words.write_text('made up: 20261006 accept', 'utf-8')
rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'session')
check('accept by the session', (rc, says(err, 'only_the_owner'), (r / 'orders/ORDER_20261006_01.json').exists()), (1, True, False))
rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'end', 'owner', words)
check('a word the HOLD does not allow', (rc, says(err, 'word_not_allowed')), (1, True))
other = OUT / 'other.txt'
other.write_text('made up: 20261007 accept', 'utf-8')
rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'owner', other)
check("the owner's words are about another seed", (rc, says(err, 'the_words_name_neither_seed_nor_word')), (1, True))
rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'stage', 'session')
new = json.loads((r / 'orders/ORDER_20261006_01.json').read_bytes())
check('stage by the session: what the program takes', (rc, {k: new[k] for k in ('seed', 'hold', 'action')}, bool(new['by'])), (0, {k: order[k] for k in ('seed', 'hold', 'action')}, True))
rc, out, err = run('look41.py', r)
check('answered', (rc, says(out, 'HOLD_')), (0, False))
h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
(r / 'admin/HOLD_20261006_02.json').write_bytes(json.dumps(dict(h, at='later')).encode())
rc, out, err = run('answer41.py', r, 'HOLD_20261006_02.json', 'stage', 'session')
check('stage a second time at the same place', (rc, says(err, 'second_time_at_the_same_place_ask_the_owner')), (1, True))
shutil.copytree(r, OUT / 'again')
(OUT / 'again.txt').write_text('20261006: stage, once more', 'utf-8')
rc, out, err = run('answer41.py', OUT / 'again', 'HOLD_20261006_02.json', 'stage', 'owner', OUT / 'again.txt')
check('stage a second time, ordered by the owner', (rc, 'action stage' in out), (0, True))
rc, out, err = run('answer41.py', r, 'HOLD_20261006_02.json', 'accept', 'owner', words)
new = json.loads((r / 'orders/ORDER_20261006_02.json').read_bytes())
check('accept with the words of the owner', (rc, new['action'], sha256(words.read_bytes()).hexdigest() in new['by']), (0, 'accept', True))

for name, category, place, mine in (('digest', 'file_digest', 'labels41.py', False), ('changed', 'file_changed', 'labels41.py', False), ('other_file', 'file_digest', 'store41.py', True), ('other_fault', 'label_time', 'labels41.py', True)):
    r = cut('C_again', 'refused_' + name, later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
    h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
    h['fault'] = dict(category=category, kind='Refused', where=[['seed41.py', 1, 'stage'], [place, 1, 'made_up'], ['store41.py', 38, 'need']])
    (r / 'admin/HOLD_20261006_01.json').write_bytes(json.dumps(h).encode())
    rc, out, err = run('look41.py', r)
    check('refused, %s in %s: who may order stage' % (category, place), (rc, says(out, '  stage: ONLY THE OWNER, the digest of a label file was refused'), says(out, '  stage: this session, at once, only once')), (3, not mine, mine))
    rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'stage', 'session')
    check('the same: stage by the session', (rc, says(err, 'the_digest_of_a_label_file_was_refused_ask_the_owner'), (r / 'orders/ORDER_20261006_01.json').exists()), (0, False, True) if mine else (1, True, False))
    if not mine:
        rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'stage', 'owner', OUT / 'again.txt')
        check('the same: stage by the owner', (rc, 'action stage' in out), (0, True))

r = cut('plain', 'open', later + over + ('STATE_20261006',))
(r / 'admin/STORE_20261006.jsonl').write_bytes((r / 'admin/STORE_20261006.jsonl').read_bytes().split(b'\n')[0] + b'\n{"arm":"F_pro')
rc, out, err = run('look41.py', r)
check('label open, F_product not sealed; a line on its way', (rc, says(out, 'sealed: F   <- WATCH WITHOUT A BREAK')), (0, True))
r = cut('plain', 'again_and_again', later)
q = r / 'admin/ACCESS_20261006.jsonl'
b = q.read_bytes().split(b'\n')
for what, lines, want in (('as the run left it', b, 'label files read; asked for again 0 times'), ('a disk that failed three times', b[:1] + [json.dumps(dict(json.loads(b[-2]), read_again=3)).encode(), b''], 'label files read; asked for again 3 times'),
                          ('while they are read', b[:1] + [b''], 'label files not read to the end so far; asked for again 0 times'),
                          ('a process that died behind two repeats', b[:1] + [json.dumps(dict(json.loads(b[-2]), state='a label file is asked for again', read_again=k)).encode() for k in (1, 2)] + [b''],
                           'a label file is asked for again; asked for again 2 times')):
    q.write_bytes(b'\n'.join(lines))
    rc, out, err = run('look41.py', r)
    check('how often a label file was asked for again: ' + what, (rc, says(out, 'seed 20261006: ' + want)), (0, True))
r = cut('plain', 'failed', later)
e = json.loads((r / 'admin/EXIT_20261006_01.json').read_bytes())
(r / 'admin/EXIT_20261006_01.json').write_bytes(json.dumps(dict(e, rc=20)).encode())
rc, out, err = run('look41.py', r)
check('a step ended with 20 and its seed is handed over: the points come first, the step is printed', (rc, says(out, 'rc 20')), (7, True))
(r / 'admin/HANDED_20261006.json').rename(OUT / 'handed_of_failed.json')
rc, out, err = run('look41.py', r)
check('a step ended with 20', rc, 4)
(r / 'admin/EXIT_20261006_01.json').write_bytes(b'{')
rc, out, err = run('look41.py', r)
check('a file it cannot read: not taken for quiet', rc not in (0,), True)

# on Linux the process list is there; here the look is asked with one that is empty, and with one that holds the seed
import look41
r = cut('plain', 'orphan', later + ('EXIT_20261006',))
os.utime(r / 'admin/HANDED_20261006.json', (1, 1))
argv = tuple(json.loads((r / 'admin/START_20261006_01.json').read_bytes())['argv'])
for what, alive, want in (('the seed is there, its parent died', {argv}, (0, False)), ('the seed is over, its parent had died', set(), (7, True))):
    look41.processes = lambda: alive
    lines, codes, _ = look41.look(r)
    check(what, (codes[0] if codes else 0, any('no EXIT, because the parent died' in x for x in lines)), want)

# what the second review found: starts and questions are numbered apart; a full disk; a folder that is no run; a torn line; a parent that died in the label-free pass
def seen(r, alive, free=None):
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        lines, codes, _ = look41.look(r)
    finally:
        look41.shutil.disk_usage = disk
    return codes[0] if codes else 0, any(x.startswith('HOLD_') or x.startswith('HOLD ') for x in lines)


def argv_of(r, n):
    return tuple(json.loads((r / ('admin/START_%s.json' % n)).read_bytes())['argv'])


r = cut('C_again', 'refused_first', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
first = json.loads((r / 'admin/START_20261006_01.json').read_bytes())
(r / 'admin/START_20261006_02.json').write_bytes(json.dumps(first).encode())
(r / 'admin/EXIT_20261006_01.json').write_bytes(json.dumps(dict(at=first['at'], rc=10, seconds=1, peak_mb=1)).encode())
one = argv_of(r, '20261006_02')
check('the first start was refused, the second waits at its first question', seen(r, {one}), (3, True))
check('the same, where no process list is', seen(r, None), (3, True))
check('the same, but nobody is left to read an order', seen(r, set()), (5, False))
(r / 'admin/EXIT_20261006_02.json').write_bytes(json.dumps(dict(at=first['at'], rc=-9, seconds=1, peak_mb=1)).encode())
check('killed while it waited', seen(r, set()), (4, False))
r = cut('plain', 'full_disk', later + over + ('STATE_20261006',))
one = argv_of(r, '20261006_01')
check('F_product sealed, room for a question', seen(r, {one}, 3e9), (0, False))
check('F_product sealed, no room for a question', seen(r, {one}, 5e8), (8, False))
(r / 'admin/STORE_20261006.jsonl').write_bytes((r / 'admin/STORE_20261006.jsonl').read_bytes().split(b'\n')[0] + b'\n')
check('F_product not sealed, 3 GB', seen(r, {one}, 3e9), (8, False))
b = (cut('plain', 'torn', later + over + ('STATE_20261006',)) / 'admin/STORE_20261006.jsonl')
x = b.read_bytes().split(b'\n')
b.write_bytes(b'\n'.join([x[0], x[1][:40] + x[2], *x[3:]]))
check('a torn line in the journal', seen(b.parents[1], {one}), (0, False))
for what, p in (('above the run', OUT), ('admin/', b.parent), ('orders/', b.parents[1] / 'orders')):
    rc, out, err = run('look41.py', p)
    check('a folder that is no run: ' + what, (rc not in (0, 3, 4, 5, 7, 8), 'FileNotFoundError' in err, says(out, 'nothing to do')), (True, True, False))
r = cut('plain', 'prelabel_orphan', later + over + ('STATE_20261006', 'EXIT_prelabel'))
check('the parent died in the label-free pass, the receipts are there, 06 runs', seen(r, {argv_of(r, '20261006_01')}), (0, False))
(r / 'admin/PRELABEL_20261007.json').rename(OUT / 'receipt_07.json')
check('one receipt is missing and its process is gone', seen(r, {argv_of(r, '20261006_01')}), (5, False))
r = cut('plain', 'joint_orphan', ('EXIT_joint',))
check('the joint step has left its hand-over and no EXIT yet', seen(r, set()), (0, False))
(r / 'admin/JOINT_step_01.json').rename(OUT / 'joint_step.json')
check('the joint step is gone without a hand-over', seen(r, set()), (5, False))

r = cut('waits', 'close', ('HANDED_20261006',))
last = max((r / 'admin').glob('STATE_20261006_*.json'), key=lambda p: int(p.stem.split('_')[2]))
for q in (r / 'orders').glob('ORDER_20261006_close.json'):
    q.rename(OUT / 'close_of_the_run.json')
rc, out, err = run('answer41.py', r, last.name, 'accept', 'owner', words)
new, was = json.loads((r / 'orders/ORDER_20261006_close.json').read_bytes()), json.loads((OUT / 'close_of_the_run.json').read_bytes())
check('the hand-over after a death: the same order the program took', (rc, new['hold'], new['action']), (0, was['hold'], was['action']))

# what the check of the watch instruction found (21 findings)
def all_of(r, alive, *more, free=None):
    """(all codes, the text)"""
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        lines, codes, _ = look41.look(r, *more)
    finally:
        look41.shutil.disk_usage = disk
    return codes, '\n'.join(lines)


def first_line(p, more=b''):
    p.write_bytes(p.read_bytes().split(b'\n')[0] + b'\n' + more)


r = cut('archive', 'chain', ('EXIT_20261008', 'STATE_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
first_line(r / 'admin/STORE_20261008.jsonl')
one, both = argv_of(r, '20261008_01'), ('20261006', '20261007')
x, text = all_of(r, {one})
check('07 did not pass, 08 runs on: reported, and what runs is still watched', (x, 'keep watching it' in text, 'seed 20261008: label opened' in text and 'WATCH WITHOUT A BREAK' in text), ([7], True, True))
x, text = all_of(r, {one}, True, both)
check('the same once the owner has ruled on 06 and 07', (x, text.count('THE OWNER HAS RULED ON IT'), 'STOP, REPORT' in text), ([], 2, False))
x, text = all_of(r, set())
check('08 dies behind a seed that did not pass: the death comes first', (x, 'F_product is not in the journal, so it is probably spent' in text), ([5, 7], True))
check('the same once the owner has ruled; the chain has stopped as well', all_of(r, set(), True, both)[0], [5, 6])
look41.processes, t0 = lambda: {one}, look41.time.time()
check('it stays the time it is given once the owner has ruled', (look41.main(r, 6, 'all', *both), 6 <= look41.time.time() - t0 < 15), (0, True))
t0 = look41.time.time()
check('and comes back at once before', (look41.main(r, 6, 'all'), look41.time.time() - t0 < 3), (7, True))
try:
    look41.main(r, 0, '06')
    check('a word it does not know', 'taken', 'refused')
except SystemExit as e:
    check('a word it does not know', 'neither all nor a seed' in str(e), True)

r = cut('plain', 'between', later[11:])
pin = sha256((r / 'admin/RELEASE.json').read_bytes()).hexdigest()
above = ('python', '-B', '-s', '/x/code/parent41.py', '/x/RELEASE.json', pin, 'all')
for what, alive, every, want in (('the chain of all stopped between two steps', set(), True, [6]), ('the same, the parent is there', {above}, True, []), ('another run has a parent, this one has none', {above[:5] + ('b' * 64, 'all')}, True, [6]),
                                 ('one seed was asked for and is over', set(), False, []), ('no process list', None, True, [])):
    x, text = all_of(r, alive, every)
    check(what, (x, 'no step is running; the joint step is not done' in text), (want, True))
check('all is done, joint too', all_of(cut('plain', 'all_done'), set(), True)[0], [])

r = cut('plain', 'not_opened', later + over + ('STATE_20261006', 'ACCESS_20261006', 'STORE_20261006'))
one = argv_of(r, '20261006_01')
x, text = all_of(r, {one})
check('before the labels are opened: from now on without a break', (x, 'no label opened so far   <- WATCH WITHOUT A BREAK' in text), ([], True))
x, text = all_of(r, set())
check('died before the labels were opened', (x, 'no label opened, nothing is spent' in text), ([5], True))
(r / 'admin/ACCESS_20261006.jsonl').write_bytes(b'')
x, text = all_of(r, set())
check('an access record without a whole line counts as opened', (x, 'nothing is spent' in text, 'probably spent' in text), ([5], False, True))
r = cut('plain', 'closable', later + over + ('STATE_20261006',))
x, text = all_of(r, set())
check('died behind the seal of F_product', (x, 'F_product is sealed, so it is not spent. Give the line of the parent for this seed' in text), ([5], True))
with open(r / 'admin/20261006_01.out', 'ab') as f:
    f.write(json.dumps(dict(state='labels scanned', windows=5858, future_off_the_grid=7, largest=0)).encode() + b'\n')
check('how many windows are off the grid later on', 'off the grid of 0.1 s by more than 50 ms: 7 of 5858' in all_of(r, set())[1], True)

r = cut('beside', 'beside_it', ('START_joint', 'EXIT_joint', 'JOINT'))
x, text = all_of(r, set())
told = [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w]
check('what the acceptance says of F_gain and F_pick is told, and is no event', (x, told, text.count('the next seed may start')),
      ([], ['seed 20261007: F_gain is absent', 'seed 20261008: F_gain is absent', 'seed 20261008: F_pick is absent'], 3))
p = r / 'admin/CHECK_20261006_01.json'
c, extra = json.loads(p.read_bytes()), ['HELD F_decision: absent, the three quantities per window were not kept', 'HELD F_gain: no value could be compared with W1', 'HELD NOT TO BE USED, F_pick: made-up 12.5']
p.write_bytes(json.dumps(dict(c, out='\n'.join(c['out'].splitlines()[:1] + extra + c['out'].splitlines()[1:]))).encode())
x, text = all_of(r, set())
handed = r / 'admin/HANDED_20261006.json'
handed.rename(OUT / 'handed_of_beside.json')
check('F_decision sealed and gone, the seed not handed over: not called no reason to stop', [w.split('   <- ')[1] for w in all_of(r, set())[1].splitlines() if '20261006: F_decision is absent' in w], ['TELL THE OWNER, a closing would wait for his word'])
(OUT / 'handed_of_beside.json').rename(handed)
check('the other forms: only the name and what it is, never why; that nothing could be compared is not printed at all', (x, [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w and '20261006' in w], '12.5' in text, 'W1' in text),
      ([], ['seed 20261006: F_decision is absent, but it was sealed once: look for it in the other folders of this seed, on the spare disk too', 'seed 20261006: F_pick is NOT TO BE USED'], False, False))
x, text = all_of(cut('beside_C', 'beside_C_all'), set())
check('what came out otherwise in a stage given again is told; a joint step without its supplement says so', (x, [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w], text.count('the next seed may start'), '"supplement"' in text, 'ZeroDivisionError' in text),
      ([4], ['seed 2026100%s: F_gain came out otherwise in the stage given again' % s for s in '67'], 3, True, True))
told = lambda text: [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER, no reason to stop' in w]
x, text = all_of(cut('beside_gone', 'beside_gone_all'), set())
check('06 with a damaged F_gain passes its four points and is told; 07 and 08, let go by a person, do not pass', (told(text), [s for s in ('20261006', '20261007', '20261008') if any(s in w and 'STOP, REPORT' in w for w in text.splitlines())]),
      (['seed 20261006: F_gain is NOT TO BE USED', 'seed 20261006: F_gain was damaged or is gone since it was sealed'], ['20261007', '20261008']))      # the byte changed is the sign and exponent of the last gain
x, text = all_of(cut('beside_again', 'beside_again_all'), set())
check('F_gain that only the first stage has: told, and where to look', told(text),
      ['seed 20261006: F_gain came out otherwise in the stage given again', 'seed 20261007: F_gain is absent, but it was sealed once: look for it in the other folders of this seed, on the spare disk too'])
r = cut('beside_again', 'beside_again_spoiled')
p = r / 'admin/HANDED_20261006.json'
p.write_bytes(json.dumps(dict(json.loads(p.read_bytes()), changed=['F_gain_2'])).encode())
check('the same record damaged as well: that it differs is said of the files as they are now', [w for w in told(all_of(r, set())[1]) if '20261006' in w],
      ['seed 20261006: F_gain is not the same in two stages, as the files are now', 'seed 20261006: F_gain_2 was damaged or is gone since it was sealed'])
r = cut('C_again', 'three_stages', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
p = r / 'admin/HOLD_20261006_01.json'
h = json.loads(p.read_bytes())
for what, more, want in (('C broke off in the second stage, the third said another F', dict(state='F_differs', allowed=['accept', 'end'], counts='the F given again, without C', folders=['/x/stage_02', '/x/finish_01_of_02']),
                          ['  accept hands over what lies in: stage_02, finish_01_of_02']), ('accept is not offered', dict(state='stage_failed', allowed=['stage', 'end']), [])):
    p.write_bytes(json.dumps(dict(h, **more)).encode())
    check('which folders accept hands over: ' + what, [w for w in all_of(r, None)[1].splitlines() if 'accept hands over' in w], want)
check('nothing of the kind where all is there', 'TELL THE OWNER' in all_of(cut('plain', 'nothing_beside'), set(), True)[1], False)

r = cut('review', 'on_the_spare_disk', ('EXIT_20261008', 'STATE_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
here = [json.loads(x)['arm'] for x in (r / 'admin/STORE_20261008.jsonl').read_bytes().split(b'\n')[:-1]]
x, text = all_of(r, {argv_of(r, '20261008_01')}, False, ('20261006', '20261007', '20261008'))
check('F_product lies on the spare disk alone', (any(k.startswith('F_product') for k in here), x, 'WATCH WITHOUT A BREAK' in text, 'on the spare disk' in text), (False, [], False, True))

r = cut('C_again', 'no_room', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
(r / 'admin/HOLD_20261006_01.json').write_bytes(json.dumps(dict(h, windows={'file_unreadable, line 90': 2})).encode())
one = argv_of(r, '20261006_01')
x, text = all_of(r, {one}, free=6e9)
check('a question, 6 GB free', (x, 'LESS THAN 5 GB' in text, "windows: {'file_unreadable, line 90': 2}" in text), ([3], False, True))
x, text = all_of(r, {one}, free=4e9)
check('a question, 4 GB free', (x, 'LESS THAN 5 GB FREE: ANSWER NOTHING, REPORT' in text), ([3], True))
import answer41
disk = answer41.shutil.disk_usage
answer41.shutil.disk_usage = lambda p: disk(p)._replace(free=4e9)
try:
    answer41.main(r, 'HOLD_20261006_01.json', 'stage', 'session')
    check('stage by the session, 4 GB free', 'taken', 'refused')
except Exception as e:
    check('stage by the session, 4 GB free', (str(e), (r / 'orders/ORDER_20261006_01.json').exists()), ('less_than_5_GB_free_answer_nothing_report', False))
answer41.shutil.disk_usage = lambda p: disk(p)._replace(free=6e9)
answer41.main(r, 'HOLD_20261006_01.json', 'stage', 'session')
check('the same, 6 GB free', (r / 'orders/ORDER_20261006_01.json').exists(), True)
answer41.shutil.disk_usage = disk

r = cut('lasting', 'asked_twice', later + over + ('ORDER_',))
rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'owner', words)
check('the first question', (rc, json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())['state']), (0, 'records_open'))
rc, out, err = run('answer41.py', r, 'HOLD_20261006_02.json', 'accept', 'owner', words)
check('the same words for the second question', (rc, says(err, 'these_words_answered_another_question_ask_again'), json.loads((r / 'admin/HOLD_20261006_02.json').read_bytes())['state']), (1, True, 'acceptance_refused'))
more = OUT / 'more_words.txt'
more.write_text('made up, one minute later: 20261006 accept', 'utf-8')
rc, out, err = run('answer41.py', r, 'HOLD_20261006_02.json', 'accept', 'owner', more)
check('words of its own', rc, 0)

r = cut('differs', 'too_early', later + over + ('20261006_02', '20261006_03', 'START_20261006_02', 'START_20261006_03', 'STATE_20261006_02', 'ORDER_20261006_close'))
rc, out, err = run('answer41.py', r, 'STATE_20261006_01.json', 'accept', 'owner', words)
check('accept before the closing has asked', (rc, says(err, 'give_the_line_of_the_parent_for_this_seed_first'), (r / 'orders/ORDER_20261006_close.json').exists()), (1, True, False))
r = cut('differs', 'in_time', later + ('EXIT_20261006_03', 'HANDED_20261006', '20261006_03', 'START_20261006_03'))
q = r / 'orders/ORDER_20261006_close.json'
was = json.loads(q.read_bytes())
q.rename(OUT / 'close_of_differs.json')
x, text = all_of(r, set())
check('what the closing said is shown', (x, '  it said {"state": "a person may let it through"' in text, was['hold'] in text), ([4], True, True))
rc, out, err = run('answer41.py', r, 'STATE_20261006_02.json', 'accept', 'owner', words)
new = json.loads(q.read_bytes()) if q.exists() else {}
check('accept once it has asked: the order the program took', (rc, new.get('hold'), new.get('action')), (0, was['hold'], was['action']))

# what the second look at both tools found
def start(r, k, tail=None, **more):
    """One more start of 06 beside the first, with the exit it ended with, if any."""
    x = json.loads((r / 'admin/START_20261006_01.json').read_bytes())
    if tail:
        x['argv'].append(tail)
    (r / ('admin/START_20261006_%02d.json' % k)).write_bytes(json.dumps(x).encode())
    if more:
        (r / ('admin/EXIT_20261006_%02d.json' % k)).write_bytes(json.dumps(dict(at=x['at'], seconds=1, peak_mb=1, **more)).encode())
    return tuple(x['argv'])


r = cut('plain', 'second_start', later + ('EXIT_20261006',))
one = start(r, 1, rc=10)
two = start(r, 2)
x, text = all_of(r, {two})
check('the second start has handed over, its EXIT is on its way: the exit of the first is not taken for it', (x, 'EXIT rc 0 NO' in text, 'STOP' in text), ([], False, False))
os.utime(r / 'admin/HANDED_20261006.json', (1, 1))
x, text = all_of(r, set())
check('the same, the parent died: said as such', (x, 'no EXIT, because the parent died' in text), ([7], True))
start(r, 2, rc=0)
x, text = all_of(r, set())
check('the same, with its EXIT', (x, 'the next seed may start' in text), ([], True))

r = cut('plain', 'closing', later + over + ('STATE_20261006',))
two = start(r, 2, 'close')
x, text = all_of(r, {two})
check('both had died and the closing is at work: the death is not reported again', (x, 'its process is gone without a hand-over' in text), ([], False))
x, text = all_of(r, set())
check('the closing dies as well', (x, 'attempt_consumed or nothing_to_close (spent)' in text), ([5], True))

r = cut('C_again', 'line_too_early', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
one = argv_of(r, '20261006_01')
start(r, 2, rc=10)
x, text = all_of(r, {one})
check('a second line was refused while the seed lives and asks: the question is still shown', (x[0], 'HOLD HOLD_20261006_01.json' in text, 'gone without a hand-over' in text), (3, True, False))
x, text = all_of(r, set())
check('the same, and nobody lives any more', ('HOLD HOLD_20261006_01.json' in text, 'gone without a hand-over' in text), (False, True))

r = cut('plain', 'joint_refused', ('EXIT_joint',))
q = r / 'admin/JOINT_step_01.json'
q.write_bytes(json.dumps(dict(json.loads(q.read_bytes()), acceptance=1)).encode())
x, text = all_of(r, set(), True)
check('the joint step was refused and the parent died before its EXIT', (x, 'joint step: JOINT_step_01.json, acceptance 1   <- NOT DONE: REPORT' in text), ([5, 6], True))
x, text = all_of(cut('plain', 'joint_well'), set(), True)
check('the joint step went well', (x, 'NOT DONE' in text), ([], False))

r = cut('plain', 'one_receipt', later + over + ('STATE_20261006', 'START_20261006', 'ACCESS_20261006', 'STORE_20261006', 'EXIT_prelabel', 'PRELABEL_20261007'))
(r / 'admin/prelabel_20261007_01.out').write_bytes(b'{"state":"refused","category":"made_up_word"}\n')
x, text = all_of(r, {argv_of(r, 'prelabel_20261006_01')})
check('one seed was refused in the label-free pass while the parent waits for another: its word is shown', (x, 'it said {"state": "refused", "category": "made_up_word"}' in text), ([5], True))

r = cut('C_again', 'sick_disk', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
q = r / 'admin/RELEASE.json'
q.write_bytes(json.dumps(dict(json.loads(q.read_bytes()), spare_root=str(OUT / 'not_there'))).encode())
x, text = all_of(r, {argv_of(r, '20261006_01')})
check('the spare disk is away: said, and the question is shown', (x, 'THE SPARE DISK DOES NOT ANSWER (FileNotFoundError)' in text, 'HOLD HOLD_20261006_01.json' in text), ([3], True, True))
keep = look41.Path.exists


def sick(p):
    if 'not_there' in str(p):
        raise OSError(5, 'made up: the disk does not answer')
    return keep(p)


look41.Path.exists = sick
try:
    x, text = all_of(r, {argv_of(r, '20261006_01')})
finally:
    look41.Path.exists = keep
check('the spare disk fails when it is asked: the question is still shown', (x, 'HOLD HOLD_20261006_01.json' in text), ([3], True))

r = cut('lasting', 'plain_words', later + over + ('ORDER_', 'HOLD_20261006_02', 'HOLD_20261006_03'))
for k, (what, said, word) in enumerate((('a no', '20261006 不要 accept，等我起来', 'the_words_can_be_read_otherwise_ask_for_the_plain_sentence'), ('two words', '20261006 accept, or end', 'the_words_can_be_read_otherwise_ask_for_the_plain_sentence'),
                                       ('the plain sentence behind the time it came', '2026-12-24 03:12:44\n20261006 accept', ''))):
    (OUT / ('said_%d.txt' % k)).write_text(said, 'utf-8')
    rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'owner', OUT / ('said_%d.txt' % k))
    check("the owner's words: " + what, (rc, bool(word) and says(err, word), (r / 'orders/ORDER_20261006_01.json').exists()), (int(bool(word)), bool(word), not word))

r = cut('lasting', 'check_no_room', later + over + ('ORDER_20261006_02', 'ORDER_20261006_close'))
answer41.shutil.disk_usage = lambda p: disk(p)._replace(free=4e9)
try:
    answer41.main(r, 'HOLD_20261006_02.json', 'check', 'session')
    check('check by the session, 4 GB free', 'taken', 'refused')
except Exception as e:
    check('check by the session, 4 GB free', (str(e), (r / 'orders/ORDER_20261006_02.json').exists()), ('less_than_5_GB_free_answer_nothing_report', False))
answer41.shutil.disk_usage = disk

r, code = cut('C_again', 'without_B', later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01')), OUT / 'code_of_its_own'
code.mkdir()
shutil.copy(HERE.parent / 'code/store41.py', code)
q = r / 'admin/RELEASE.json'
q.write_bytes(json.dumps(dict(json.loads(q.read_bytes()), code_root=str(code))).encode())
x = subprocess.run([sys.executable, '-s', '-X', 'utf8', str(HERE / 'answer41.py'), str(r), 'HOLD_20261006_01.json', 'stage', 'session'], capture_output=True, env={k: v for k, v in os.environ.items() if k != 'PYTHONDONTWRITEBYTECODE'})
check('given without -B it adds nothing to the folder of the program', (x.returncode, sorted(p.name for p in code.iterdir())), (0, ['store41.py']))
print('failed=%d' % bad)
sys.exit(bool(bad))
