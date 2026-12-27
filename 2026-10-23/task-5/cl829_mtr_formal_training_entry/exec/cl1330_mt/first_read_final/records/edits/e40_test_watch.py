"""Edit 40: test_watch41.py follows e39: look() gives all codes in their order. No expected value of an old case is changed; new cases for each new behaviour."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
p = R / 'watch/test_watch41.py'; t = p.read_text('utf-8')


def put(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:80])
    t = t.replace(a, b)


put('''    lines, code, _ = look41.look(r)
    check(what, (code, any(''', '''    lines, codes, _ = look41.look(r)
    check(what, (codes[0] if codes else 0, any(''')
put('''        lines, code, _ = look41.look(r)
    finally:''', '''        lines, codes, _ = look41.look(r)
    finally:''')
put('''    return code, any(x.startswith('HOLD_') or x.startswith('HOLD ') for x in lines)''', '''    return codes[0] if codes else 0, any(x.startswith('HOLD_') or x.startswith('HOLD ') for x in lines)''')
put('''print('failed=%d' % bad)''', '''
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
    return codes, '\\n'.join(lines)


def first_line(p, more=b''):
    p.write_bytes(p.read_bytes().split(b'\\n')[0] + b'\\n' + more)


r = cut('archive', 'chain', ('EXIT_20261008', 'STATE_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
first_line(r / 'admin/STORE_20261008.jsonl')
one, both = argv_of(r, '20261008_01'), ('20261006', '20261007')
x, text = all_of(r, {one})
check('07 did not pass, 08 runs on: reported, and what runs is still watched', (x, 'keep watching it' in text, 'seed 20261008: label opened' in text and 'WATCH WITHOUT A BREAK' in text), ([7], True, True))
x, text = all_of(r, {one}, True, both)
check('the same once the owner has ruled on 06 and 07', (x, text.count('THE OWNER HAS RULED ON IT'), 'STOP, REPORT' in text), ([], 2, False))
x, text = all_of(r, set())
check('08 dies behind a seed that did not pass: the death comes first', (x, 'F_product is not in the journal, so it is probably spent' in text), ([5, 7], True))
check('the same once the owner has ruled', all_of(r, set(), True, both)[0], [5])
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
    f.write(json.dumps(dict(state='labels scanned', windows=5858, future_off_the_grid=7, largest=0)).encode() + b'\\n')
check('how many windows are off the grid later on', 'off the grid of 0.1 s by more than 50 ms: 7 of 5858' in all_of(r, set())[1], True)

r = cut('review', 'on_the_spare_disk', ('EXIT_20261008', 'STATE_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
here = [json.loads(x)['arm'] for x in (r / 'admin/STORE_20261008.jsonl').read_bytes().split(b'\\n')[:-1]]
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
print('failed=%d' % bad)''')
p.write_text(t, 'utf-8', newline='\n')
print('done')
