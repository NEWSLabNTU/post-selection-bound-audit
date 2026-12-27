"""kept_try52.py out of kept_try51.py (which stays); hooks41.py, run41.py, test_watch41.py and look41.py changed in place (their bytes of the round before lie in records/as_run_tk3). Usage: make_tests52.py <folder with rehearsal and watch>"""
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


make('rehearsal/kept_try51.py', 'rehearsal/kept_try52.py', [
    ('"""Supersedes kept_try50.py (kept), which asked for no wrong count', '"""Supersedes kept_try51.py (kept): other words for a record that is not there. Asks, beyond kept_try50.py, for wrong counts'),
    ("of three of the four kinds, for no narrower table of picks and for no file whose entry alone cannot be read.", "of all four kinds, for a narrower table of picks and for a file whose entry alone cannot be read."),
    ('Usage: kept_try51.py', 'Usage: kept_try52.py'),
    ("('F_gain', 'absent', 'it was not kept'): None, ('F_pick', 'absent', 'it was not kept'): None,", "('F_gain', 'absent', 'absent, not in these folders'): None, ('F_pick', 'absent', 'absent, not in these folders'): None,"),
])
make('watch/look41.py', 'watch/look41.py', [("import os\nimport shutil\n", "import os\nimport re\nimport shutil\n")])
make('rehearsal/hooks41.py', 'rehearsal/hooks41.py', [
    ("  types                the stage list says", "  moved_decision       the same for one projection in F_decision\n  no_gain_again        F_gain cannot be worked out in the stage given again\n  types                the stage list says"),
    ("            elif name == 'undecided':\n", """            elif name == 'no_gain_again':
                first, stages = staged_r11.seed_stage, []

                def told(*a, first=first, stages=stages, **k):
                    stages.append(1)
                    if len(stages) == 2:
                        staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=raises(ValueError))
                    return first(*a, **k)
                staged_r11.seed_stage = told
            elif name == 'moved_decision':
                taken_down, turns = staged_r11.decision42.record, []

                def other(*a, taken_down=taken_down, turns=turns):
                    turns.append(1)
                    head, arrays = taken_down(*a)
                    if len(turns) == 2:
                        arrays = dict(arrays, projection=arrays['projection'].copy())
                        arrays['projection'][5] += 1e-9
                    return head, arrays
                staged_r11.decision42.record = other
            elif name == 'undecided':
"""),
])
make('rehearsal/run41.py', 'rehearsal/run41.py', [
    ("TWICE = ('review', 'expires', 'beside_dies') ", "TWICE = ('review', 'expires', 'beside_dies', 'beside_gone') "),
    ("""                    [0, 0, 3], [1, 0, 2], [1, 1, 1], (3,)),
""", """                    [0, 0, 3], [1, 0, 2], [1, 1, 1], (3,)),
    # 06 dies before the acceptance and a byte of F_gain changes on the disk: closed without a person. 07: the stage breaks off, a registered table comes out otherwise, then C breaks off: the F handed
    # over is the one given again. 08: C breaks off and F_decision comes out otherwise: asked about, as before the change of 2026-12-25
    'beside_gone': ('ppp', {'seed_20261006': ['die'], 'seed_20261007': ['after_records', 'moved_table', 'C_breaks:1'], 'seed_20261008': ['C_breaks:1', 'moved_decision']},
                    {'20261007': ['stage', 'accept', 'accept'], '20261008': ['stage', 'accept']}, 9, [0, 3, 3], [0, 3, 2], [1, 1, 1], (3,)),
    # 06: the stage breaks off, only F_gain comes out otherwise, then C breaks off. 07: C breaks off, the stage given again cannot work out F_gain: it counts, and F_gain lies in the first one
    'beside_again': ('ppp', {'seed_20261006': ['after_records', 'moved_gain', 'C_breaks:1'], 'seed_20261007': ['C_breaks:1', 'no_gain_again']},
                     {'20261006': ['stage', 'accept'], '20261007': ['stage']}, 0, [3, 0, 0], [2, 1, 0], [1, 1, 1], (3,)),
"""),
    ("        code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)\n        rc = 0\n", """        if name == 'beside_gone':
            p = root / 'records_20261006/stage_01/F_gain'
            p.write_bytes(p.read_bytes()[:-1] + bytes([p.read_bytes()[-1] ^ 1]))
        code, said, err, _ = play(root, entry(release, sha, 'all'), orders, ends)
        rc = 0
"""),
    ("        r = x['handed']['receipts']\n        check(s + ': every receipt is a file with that digest', {k: names.get(k) for k in r}, r)\n",
     "        r = x['handed']['receipts']\n        check(s + ': every receipt is a file with that digest, but what is named as changed', [k for k in r if names.get(k) != r[k]], x.get('changed', []))\n"),
    ("NEVER = {", "NEVER = {'no_gain_again': ['F_gain'], "),
    ("    said = {'stage_01': 'the F sealed first, without C'}\n", "    which = lambda x: 'the F sealed first, without C' if Path(x['folders'][0]).name == 'stage_01' else 'the F given again' + ', without C' * (x['state'] == 'C_failed')\n"),
    ("[said.get(Path(x['folders'][0]).name, 'the F given again') if x['state'] == 'F_differs' or x.get('differs') else None for x in asked])", "[which(x) if x['state'] == 'F_differs' or x.get('differs') else None for x in asked])"),
    ("    if name == 'beside_dies':\n", """    if name == 'beside_gone':
        check('06 closed by nobody though F_gain is damaged; the stage that counts, what is open, who judged, what came out otherwise, what changed',
              [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs'], x.get('changed', [])) for x in handed],
              [(['stage_01'], [], False, [], ['F_gain']), (['stage_02'], ['C'], True, ['F_statistics'], []), (['stage_01'], ['C'], True, ['F_decision'], [])])
        check('the questions, what differs, and which F accept hands over', [[(x['state'], x.get('differs', []), x.get('counts')) for x in asked if x['seed'] == int(s)] for s in SEEDS[1:]],
              [[('stage_failed', [], None), ('F_differs', ['F_statistics'], 'the F given again'), ('C_failed', ['F_statistics'], 'the F given again, without C')],
               [('C_failed', [], None), ('F_differs', ['F_decision'], 'the F sealed first, without C')]])
    if name == 'beside_again':
        check('the stage that counts, what is open, who judged, what came out otherwise', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], ['C'], True, ['F_gain']), (['stage_02'], [], False, []), (['stage_01'], [], False, [])])
        check('the questions, what differs, and which F accept hands over', [[(x['state'], x.get('differs', []), x.get('counts')) for x in asked if x['seed'] == int(s)] for s in SEEDS[:2]],
              [[('stage_failed', [], None), ('C_failed', ['F_gain'], 'the F given again, without C')], [('C_failed', [], None)]])
        check('07: F_gain is not in the stage that counts and lies whole in the first one, of the same F', ('F_gain' in handed[1]['handed']['receipts'], (root / 'records_20261007/stage_01/F_gain').is_file(),
              H((root / 'records_20261007/stage_01/F').read_bytes()) == handed[1]['handed']['receipts']['F']), (False, True, True))
    if name == 'beside_dies':
"""),
])
t = (R / 'rehearsal/run41.py').read_bytes().decode('utf-8')
assert t.count('absent, it was not kept') == 3
(R / 'rehearsal/run41.py').write_bytes(t.replace('absent, it was not kept', 'absent, not in these folders').encode('utf-8'))
