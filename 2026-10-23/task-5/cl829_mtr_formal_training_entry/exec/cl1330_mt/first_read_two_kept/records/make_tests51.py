"""kept_try51.py out of kept_try50.py (which stays); run41.py and test_watch41.py changed in place (their bytes of the round before lie in records/as_run_tk2). Usage: make_tests51.py <folder with rehearsal and watch>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])


def make(old, new, pairs):
    t = (R / old).read_bytes().decode('utf-8')
    for a, b in pairs:
        if t.count(a) != 1:
            sys.exit('%s: %d times: %s' % (old, t.count(a), a[:110]))
        t = t.replace(a, b)
    (R / new).write_bytes(t.encode('utf-8'))
    print(new, len(pairs), 'places')


make('rehearsal/kept_try50.py', 'rehearsal/kept_try51.py', [
    ('"""Supersedes kept_try49.py (kept), which asked only that a spoiled record is named and not by which words.', '"""Supersedes kept_try50.py (kept), which asked for no wrong count of three of the four kinds, for no narrower table of picks and for no file whose entry alone cannot be read.'),
    ('Usage: kept_try50.py', 'Usage: kept_try51.py'),
    ("W1, SHIFT, SIZE = 'its gain at the place S chose is not W1',", "W1, SHIFT, SIZE = ': its gain at the place S chose is not W1',"),
    ("'disk', ('F_pick', 'cannot be read', 'not readable, OSError'): 'disk',", "'disk', ('F_pick', 'cannot be read', 'not readable, OSError'): 'disk',\n"
     "        ('F_gain', 'whose entry in the folder cannot be read', None): 'entry', ('F_pick', 'whose entry in the folder cannot be read', None): 'entry',"),
    ("('F_gain', 'another count in the header', SIZE): 'gains', ('F_pick', 'another count in the header', COUNT): 'picks',",
     "('F_gain', 'another count of replacements in the header', SIZE): ('counts', 'replacements'), ('F_gain', 'another count of replaceable windows in the header', SIZE): ('counts', 'replaceable'),\n"
     "        ('F_pick', 'another count of replaceable windows in the header', COUNT): ('counts', 'replaceable'), ('F_pick', 'another count of empty pools in the header', COUNT): ('counts', 'empty_pool'),\n"
     "        ('F_pick', 'another count of windows of item 12a in the header', COUNT): ('item_12a', 'windows'),\n"
     "        ('F_pick', 'nineteen places per window', 'twenty draws per window, or none'): dict(pick=p0['pick'][:, :19]),"),
    ("        if change == 'disk':\n            shutil.copy(there[arm], x / arm)", "        if change in ('disk', 'entry'):\n            shutil.copy(there[arm], x / arm)"),
    ("""            elif change == 'gains':
                h['counts']['replacements'] += 1
            elif change == 'picks':
                h['counts']['replaceable'] += 1
""", """            elif isinstance(change, tuple):
                h[change[0]][change[1]] += 1
"""),
    ("""        if change == 'disk':
            Path.read_bytes = broken
""", """        entry = Path.stat

        def no_entry(p, *a, at=x / arm, **k):
            if p == at:
                raise OSError(5, 'made-up')
            return entry(p, *a, **k)
        if change == 'disk':
            Path.read_bytes = broken
        if change == 'entry':
            Path.stat = no_entry
"""),
    ("            Path.read_bytes = right\n        said =", "            Path.read_bytes, Path.stat = right, entry\n        if change == 'entry':                            # its bytes can still be read: nothing to say, and nothing refused\n"
     "            check('%d %s, %s: refuses nothing' % (seed, arm, name), (code, f, held), (0, [], []))\n            continue\n        said ="),
    ("'F_gain: its values are compared with nothing, F_product or F_statistics is not there'", "'F_gain: its values are compared with nothing, F_product or F_statistics is not there or was refused'"),
    ("'F_pick: its number of draws is compared with nothing, F_projection is not there'", "'F_pick: its number of draws is compared with nothing, F_projection is not there or was refused'"),
    ("['F_gain: S acted in no window, so no value is compared with W1']", "['F_gain: no value could be compared with W1']"),
    ("""    Y = np.stack([s0, poor, s0, poor, good, poor, good, good])
""", """    for best, winners in ((good, [1., 2.]), (s0, [-1., 1.])):                                  # with s0 in the place of the good ones a gain of exactly 0 is the largest: nobody wins
        one_menu(t, s0, kind, np.stack([s0, poor, s0, poor, best, poor, best, best]), winners)


def one_menu(t, s0, kind, Y, winners):
"""),
    ("sorted(set(want))), (want, [[-1.] * 20] * 2, [20., 0., 0.], [1., 2.]))", "sorted(set(want))), (want, [[-1.] * 20] * 2, [20., 0., 0.], winners))"),
    ("check('of equal winners the first',", "check('of equal winners the first, and none where the largest gain is 0',"),
])
make('rehearsal/run41.py', 'rehearsal/run41.py', [
    ("TWICE = ('review', 'expires') ", "TWICE = ('review', 'expires', 'beside_dies') "),
    ("""                 [0, 0, 0], [1, 1, 0], [1, 1, 1], (1,)),
    'archive':""", """                 [0, 0, 0], [1, 1, 0], [1, 1, 1], (1,)),
    # as 06 of beside_C, and the process dies before the acceptance: the closing hands over the same stage and asks nobody. 08: C breaks off in the stage given again too, and only F_gain differs
    'beside_dies': ('ppp', {'seed_20261006': ['C_breaks:1', 'moved_gain', 'die'], 'seed_20261008': ['C_breaks:2', 'moved_gain']}, {'20261006': ['stage'], '20261008': ['stage', 'accept']}, 9,
                    [0, 0, 3], [1, 0, 2], [1, 1, 1], (3,)),
    'archive':"""),
    ("(rc, name == 'review', False))\n", "(rc, name != 'expires', False))\n"),
    ("check('how 06 was closed', x.startswith('from the sealed'), name == 'review')", "check('how 06 was closed', x.startswith('from the sealed'), name != 'expires')"),
    ("""        check('nobody was asked about it', [(x['state'], x['fault']['category']) for x in asked], [('C_failed', 'C'), ('stage_failed', 'none')])
""", """        check('nobody was asked about it', [(x['state'], x['fault']['category']) for x in asked], [('C_failed', 'C'), ('stage_failed', 'none')])
        lines = [json.loads(q) for p in (root / 'admin').glob('20261006_*.out') for q in p.read_text('utf-8').splitlines()]
        check('the line of the process says that the registered F is as before, and what is not', [x['differs'] for x in lines if x['state'] == 'stage over, the registered F as before'], [['F_gain']])
    if name == 'beside_dies':
        check('06 closed by nobody, 08 let go without C: the stage that counts, what is open, who judged, what came out otherwise', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], [], False, ['F_gain']), (['stage_01'], [], False, []), (['stage_01'], ['C'], True, ['F_gain'])])
        check('the questions of 08: the second names the difference and which F accept hands over', [(x['state'], x['differs'], x.get('counts')) for x in asked if x['seed'] == 20261008],
              [('C_failed', [], None), ('C_failed', ['F_gain'], 'the F sealed first, without C')])
"""),
    ("if x['state'] == 'F_differs' else None for x in asked])", "if x['state'] == 'F_differs' or x.get('differs') else None for x in asked])"),
])
make('watch/test_watch41.py', 'watch/test_watch41.py', [
    ("""      ([], ['seed 20261007: F_gain: absent, it was not kept', 'seed 20261008: F_gain: absent, it was not kept', 'seed 20261008: F_pick: absent, it was not kept'], 3))
""", """      ([], ['seed 20261007: F_gain is absent', 'seed 20261008: F_gain is absent', 'seed 20261008: F_pick is absent'], 3))
p = r / 'admin/CHECK_20261006_01.json'
c, extra = json.loads(p.read_bytes()), ['HELD F_decision: absent, the three quantities per window were not kept', 'HELD F_gain: no value could be compared with W1', 'HELD NOT TO BE USED, F_pick: made-up 12.5']
p.write_bytes(json.dumps(dict(c, out='\\n'.join(c['out'].splitlines()[:1] + extra + c['out'].splitlines()[1:]))).encode())
x, text = all_of(r, set())
check('the other forms: only the name and what it is, never why; that nothing could be compared is not printed at all', (x, [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w and '20261006' in w], '12.5' in text, 'W1' in text),
      ([], ['seed 20261006: F_decision is absent', 'seed 20261006: F_pick is NOT TO BE USED'], False, False))
x, text = all_of(cut('beside_C', 'beside_C_all'), set())
check('what came out otherwise in a stage given again is told; a joint step without its supplement says so', (x, [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w], text.count('the next seed may start'), '"supplement"' in text, 'ZeroDivisionError' in text),
      ([4], ['seed 2026100%s: F_gain came out otherwise in the stage given again' % s for s in '67'], 3, True, True))
"""),
])
