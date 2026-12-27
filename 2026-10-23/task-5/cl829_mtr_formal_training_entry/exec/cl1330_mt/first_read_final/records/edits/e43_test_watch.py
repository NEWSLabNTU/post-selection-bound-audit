"""Edit 43: cases for edit 42; no expectation that was there is changed. Also the traditional form of one word in answer41.py."""
from pathlib import Path
W = Path(__file__).resolve().parents[2] / 'watch'
p = W / 'answer41.py'; t = p.read_text('utf-8')
a = "for w in ('不', '别', '先')"; assert t.count(a) == 1
p.write_text(t.replace(a, "for w in ('不', '别', '別', '先')"), 'utf-8', newline='\n')
p = W / 'test_watch41.py'; t = p.read_text('utf-8')
a = "print('failed=%d' % bad)\n"; assert t.count(a) == 1
t = t.replace(a, '''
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
(r / 'admin/prelabel_20261007_01.out').write_bytes(b'{"state":"refused","category":"made_up_word"}\\n')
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
                                       ('the plain sentence behind the time it came', '2026-12-24 03:12:44\\n20261006 accept', ''))):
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
''' + a)
p.write_text(t, 'utf-8', newline='\n'); print('ok')
