"""Edit 26: the tests of edit 25, on a folder with rehearsal/ and watch/ given as the only argument. The expected values are written here before the first run."""
import sys
from pathlib import Path
Q = Path(sys.argv[1])


def change(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('rehearsal/labels_try42.py',
('''np.concatenate([np.zeros_like(a[:1, :1]).repeat(len(a), 0), x(a, c)[:, :-1]], 1)''', '''np.concatenate([x(a, c)[:, :1], x(a, c)[:, :-1]], 1)'''),       # a plausible first step: a row of zeros is now refused at once
('''        z[0] = z[1]                                      # a plausible first step
''', ''),
('''        'three windows refused: none given out, counted by word and line', t.source.wrong)
''', '''        'three windows refused: none given out, counted by word and line', t.source.wrong)

    def three(s, a):
        turned(s, 1)
        for i in (1, 4):
            a[i]['tracks'][a[i]['metadata']['sdc_id']]['state']['valid'][35] = False
    t = truth(folder / 'run_two_invalid', src, labels(folder / 'two_invalid', scenes, one(5, three)(scenes))[0])
    got = outcome(t.take)
    say(got == 'label_window' and t.scanned is None and sorted((w.split(',')[0], n) for w, n in t.source.wrong.items()) == [('label_frame', 1), ('label_window', 2)] and t.source.fit['windows'] == len(scenes) - 1,
        'two windows with a future frame that is not valid, a third turned: all three counted', (t.source.wrong, t.source.fit['windows']))
'''),
('''    # a wrong program
''', '''    # no memory behind the reading of the bytes: while a scene is unpickled, while its tracks are stacked, while the thirty steps are turned
    def memory(place, n):
        t = truth(folder / ('run_memory_%s_%d' % (place, n)), src, entry)
        L.Converted.PAUSE_S, left = 0., [n]
        home, name = dict(load=(L.Scene, 'find_class'), states=(L, 'states'), turn=(L, 'centred'))[place]
        right = getattr(home, name)

        def broken(*x):
            if left[0] and (place != 'turn' or x[0].shape[1] != 21):
                left[0] -= 1
                raise MemoryError('made-up')
            return right(*x)
        setattr(home, name, broken)
        try:
            got = outcome(t.take)
        except MemoryError:
            got = 'MemoryError'
        finally:
            setattr(home, name, right)
            L.Converted.PAUSE_S = 3.
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], t.source.fit['windows'], left[0]
    for place, n, want in (('load', 1, (True, 1, len(scenes), 0)), ('states', 2, (True, 2, len(scenes), 0)), ('turn', 1, (True, 1, len(scenes), 0)), ('states', 10, ('MemoryError', 9, 0, 0))):
        got = memory(place, n)
        say(got == want, 'no memory %d times: %s' % (n, place), got)

    # a wrong program
'''))
change('watch/test_watch41.py',
('''r = cut('waits', 'close', ('HANDED_20261006',))
''', '''# what the second review found: starts and questions are numbered apart; a full disk; a folder that is no run; a torn line; a parent that died in the label-free pass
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
(r / 'admin/STORE_20261006.jsonl').write_bytes((r / 'admin/STORE_20261006.jsonl').read_bytes().split(b'\\n')[0] + b'\\n')
check('F_product not sealed, 3 GB', seen(r, {one}, 3e9), (8, False))
b = (cut('plain', 'torn', later + over + ('STATE_20261006',)) / 'admin/STORE_20261006.jsonl')
x = b.read_bytes().split(b'\\n')
b.write_bytes(b'\\n'.join([x[0], x[1][:40] + x[2], *x[3:]]))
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
'''))
