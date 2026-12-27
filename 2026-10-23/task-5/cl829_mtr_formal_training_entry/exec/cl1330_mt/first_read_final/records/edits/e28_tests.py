"""Edit 28: the tests of edit 27, on a folder with rehearsal/ and records/ given as the only argument. The expected values are written here before the first run."""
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


change('rehearsal/hooks41.py',
('''  labels               the label source breaks off after ten windows
''', '''  after_records        the first stage breaks off behind the last record of F, once
  unlisted:<n>         the folder of a stage that broke off cannot be listed when it is compared with the one given again, the first n times
  labels               the label source breaks off after ten windows
'''),
('''            elif name == 'labels':
''', '''            elif name == 'after_records':
                staged_r11.certificate_rows = times(1, raises(MemoryError), staged_r11.certificate_rows)
            elif name == 'unlisted':
                main.sealed = times(n, raises(OSError), main.sealed)
            elif name == 'labels':
'''))
change('rehearsal/run41.py',
("""    'spent': ('ppp', {'seed_20261006': ['labels']}""", """    # a stage that broke off with all its records of F sealed, given again: only F_statistics comes out otherwise; the two cannot be compared; F differs and its product needs finish()
    'F_again': ('ppp', {'seed_20261006': ['after_records', 'moved_table'], 'seed_20261007': ['stage', 'unlisted:3'], 'seed_20261008': ['stage', 'moved_truth', 'write:F_product:2']},
                {s: ['stage', 'accept'] for s in SEEDS}, 0, [0, 0, 0], [2, 2, 2], [1, 1, 2], (0, 2)),
    # 06: a person lets the endpoints through, then C makes the stage be given again: not asked about the endpoints again. 07: compared at the second try, nobody is asked
    'let_again': ('ppp', {'seed_20261006': ['lasting', 'C_breaks:1'], 'seed_20261007': ['stage', 'unlisted:1']}, {'20261006': ['accept', 'stage', 'accept'], '20261007': ['stage']}, 1,
                  [1, 0, 0], [3, 1, 0], [3, 1, 1], (1,)),
    'spent': ('ppp', {'seed_20261006': ['labels']}"""),
("    if name in ('no_C', 'C_again', 'C_moved', 'F_moved'):\n", """    if name == 'let_again':
        check('the questions of 06; of 07', [[x['state'] for x in asked if x['seed'] == int(s)] for s in SEEDS[:2]], [['records_open', 'C_failed', 'acceptance_refused'], ['stage_failed']])
        check('handed over', [([Path(f).name for f in x['folders']], x['open'], x['judged'] != 'none', x['differs']) for x in handed[:2]],
              [(['stage_02', 'finish_03_of_02', 'finish_04_of_02'], ['F_endpoint'], True, []), (['stage_02'], [], False, [])])
    if name in ('no_C', 'C_again', 'C_moved', 'F_moved', 'F_again'):
"""),
("            F_moved=[[('stage_failed', 'none', []), ('F_differs', 'F_differs', ['F'])], [('C_failed', 'C', [])], []])[name])\n",
 "            F_moved=[[('stage_failed', 'none', []), ('F_differs', 'F_differs', ['F'])], [('C_failed', 'C', [])], []],\n"
 "            F_again=[[('stage_failed', 'none', []), ('F_differs', *x)] for x in (('F_differs', ['F_statistics']), ('F_not_compared', ['F']), ('F_differs', ['F']))])[name])\n"),
("dict(no_C=[('Refused', 'file_digest', True)] * 2, F_moved=[('OSError', 'none', True)])", "dict(no_C=[('Refused', 'file_digest', True)] * 2, F_moved=[('OSError', 'none', True)], F_again=[])"),
("(['stage_01'], [], False)])[name])\n", "(['stage_01'], [], False)],\n            F_again=[(['stage_02'], [], True)] * 2 + [(['stage_02', 'finish_01_of_02'], [], True)])[name])\n"),
("F_moved=[['F'], [], []]).get(name", "F_moved=[['F'], [], []], F_again=[['F_statistics'], ['F'], ['F']]).get(name"),
("    if name in ('lasting', 'judged', 'let_once'):\n", "    if name in ('lasting', 'judged', 'let_once', 'let_again'):\n"))
change('rehearsal/run41.py',
("    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]\n", '''    said = {'stage_01': 'the F sealed first, without C'}
    check('which F the word accept hands over is said where F differs', [x.get('counts') for x in asked], [said.get(Path(x['folders'][0]).name, 'the F given again') if x['state'] == 'F_differs' else None for x in asked])
    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]
'''))
change('records/state26.py',
("""  broken      given again""", """  asks_late   the fit failed, given again, another F whose product needs finish(); gone while it waits: the product is there, F is named
  broken      given again"""),
("    broken=(['write:C:1', 'moved_truth'],", "    asks_late=(['stage', 'moved_truth', 'write:F_product:2'], ['die_waiting:2'], ['stage'], 2, 2),\n    broken=(['write:C:1', 'moved_truth'],"),
("broken=['F_differs', ['F'], 'none'])", "broken=['F_differs', ['F'], 'none'], asks_late=['F_differs', ['F'], 'F_differs'])"),
("alone = case in ('whole', 'completed')\n", "alone, C_there = case in ('whole', 'completed'), case in ('whole', 'completed', 'asks_late')\n"),
("completed=['stage_02', 'finish_01_of_02']).get(", "completed=['stage_02', 'finish_01_of_02'], asks_late=['stage_02', 'finish_01_of_02']).get("),
("(10, 'acceptance_refused', ['C'], [], dict(", "(10, 'acceptance_refused', [] if C_there else ['C'], [], dict(asks_late=['F'], "),
("      (0, 0, False, [], None) if alone else (0, 3, True, ['C'], 'OSError'))", "      (0, 0, not alone, [], None) if C_there else (0, 3, True, ['C'], 'OSError'))"),
("(3, [2 if alone else 3])", "(3, [2 if C_there else 3])"))
