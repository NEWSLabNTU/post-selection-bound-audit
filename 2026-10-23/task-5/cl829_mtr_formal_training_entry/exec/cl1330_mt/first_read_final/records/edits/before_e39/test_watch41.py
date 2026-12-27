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
    lines, code, _ = look41.look(r)
    check(what, (code, any('no EXIT, because the parent died' in x for x in lines)), want)

# what the second review found: starts and questions are numbered apart; a full disk; a folder that is no run; a torn line; a parent that died in the label-free pass
def seen(r, alive, free=None):
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        lines, code, _ = look41.look(r)
    finally:
        look41.shutil.disk_usage = disk
    return code, any(x.startswith('HOLD_') or x.startswith('HOLD ') for x in lines)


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
print('failed=%d' % bad)
sys.exit(bool(bad))
