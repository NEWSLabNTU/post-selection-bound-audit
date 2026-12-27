"""run41.py and hooks41.py: a fault of the executed share alone, and C given again with another F_gain. Usage: edit_runs.py <rehearsal folder>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
EDITS = {'hooks41.py': [
    ("  supplement           the function behind the supplement of the joint step raises, always (step joint)\n",
     "  supplement           the function behind the supplement of the joint step raises, always (step joint)\n"
     "  executed             the one that adds the executed share to it raises, always (step joint)\n"
     "  moved_gain           the stage given again forms one gain of F_gain off by a millionth of a millimetre, all else as before\n"),
    ("            elif name == 'undecided':\n", "            elif name == 'executed':\n                staged_r11.three.attach_executed = raises(ZeroDivisionError)\n            elif name == 'moved_gain':\n"
     "                right, made = staged_r11.kept43.BUILD['F_gain'], []\n\n                def moved(*a, right=right, made=made):\n                    made.append(1)\n                    head, arrays = right(*a)\n"
     "                    if len(made) == 2:\n                        arrays['gain'][5] += 1e-6\n                    return head, arrays\n                staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=moved)\n            elif name == 'undecided':\n")],
 'run41.py': [
    ("    'archive': ('rrr',", "    # C breaks off, and the stage given again says another F_gain: it counts, for no table reads that record; the same after a stage that broke off itself. Joint: the executed share alone fails\n"
     "    'beside_C': ('ppp', {'seed_20261006': ['C_breaks:1', 'moved_gain'], 'seed_20261007': ['after_records', 'moved_gain'], 'joint': ['executed']}, {'20261006': ['stage'], '20261007': ['stage']}, 1,\n"
     "                 [0, 0, 0], [1, 1, 0], [1, 1, 1], (1,)),\n    'archive': ('rrr',"),
    ("        x = J(sorted((root / 'admin').glob('JOINT_step_*.json'))[-1])\n        files = ", """    if name == 'beside_C':
        check('the stage given again counts, and what came out otherwise is named', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed],
              [(['stage_02'], [], False, ['F_gain'])] * 2 + [(['stage_01'], [], False, [])])
        check('nobody was asked about it', [(x['state'], x['fault']['category']) for x in asked], [('C_failed', 'C'), ('stage_failed', 'none')])
    if name in ('beside', 'beside_C'):
        x = J(sorted((root / 'admin').glob('JOINT_step_*.json'))[-1])
        files = """),
    ("        check('the joint acceptance names the supplement alone',", """        with open(Path(x['folder']) / 'MTR_F_SUPPLEMENT_PRIVATE.tsv', newline='') as f:
            cells = list(csv.DictReader(f, delimiter='\\t'))
        blank = [k for k, v in cells[0].items() if v == '' and k != 'empty_double_fallback']
        check('what of the supplement is blank: all but W2 or the executed share alone', (len(cells), len({tuple(k for k, v in c.items() if v == '' and k != 'empty_double_fallback') for c in cells}), set(blank) == set(paper29.SIGNED), {c['D_A_status'] for c in cells}),
              (4, 1, name == 'beside_C', {'absent:no supplement' if name == 'beside' else 'absent:ZeroDivisionError'}))
        out = [json.loads(q) for p in (root / 'admin').glob('*.out') for q in p.read_text('utf-8').splitlines() if '"written"' in q]
        kind = 'ValueError' if name == 'beside' else 'ZeroDivisionError'
        check('why it is blank: class and places, in the line and in the receipt', ([w.get('supplement', {}).get('kind') for w in out], x['supplement']['kind'], x['supplement']['where'][0][0]), ([kind], kind, 'staged_r11.py'))
        check('the joint acceptance names the supplement alone',"""),
    ("[name != 'beside', int(name != 'beside')])", "[name[:6] != 'beside', int(name[:6] != 'beside')])"),
    ("'let_again', 'beside'):", "'let_again', 'beside', 'beside_C'):")]}
new = {}
for name, pairs in EDITS.items():
    t = (R / name).read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:100])
        t = t.replace(a, b)
    new[name] = t
for name, t in new.items():
    (R / name).write_bytes(t.encode('utf-8'))
    print(name, len(EDITS[name]))
