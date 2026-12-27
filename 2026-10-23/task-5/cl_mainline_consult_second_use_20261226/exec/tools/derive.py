"""Derive build_package.py and check_consult.py from the previous round; each replacement must match exactly once."""
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; OLD = EX.parents[1]/'cl_mainline_consult_baseline_20261226/exec/tools'
M = 'cl_mainline_consult_baseline_20261226/materials/'
ROWS = [('Q', 'cl_mainline_consult_second_use_20261226/QUESTION_SECOND_USE_DESIGN.md', 'f41218ed5c80f89d92e489e8fadaefaae97116dde970decf398c6fb4c02f85df'),
 ('A', 'cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r2.md', 'ca9e459fd23927192c359b66126fef4552fbf54d5d850f74d9c26dbcc27cd76f'),
 ('B', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261226_r3.md', 'c9f0eee47e8bf690ffdd18d9925ff48e02e47cc2dd2ea9594be39d3cf59fffed'),
 ('C', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('D', M + 'cl298_core.py', '9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
 ('E', M + 'cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'),
 ('F', 'cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt', 'c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc')]
NEW = 'SRC = [' + ',\n '.join(map(repr, ROWS)) + ']'
END = "f9f85f1f9062d9f0212fb3f93212590b67e34607923145f355de33a4fec681e3')]"
def derive(name, reps):
    s = (OLD/name).read_bytes().decode('utf-8')
    body = s[s.index("SRC = [('Q'"):s.index(END) + len(END)]
    for a, b in [(body, NEW)] + reps:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    with (EX/'tools'/name).open('xb') as f: f.write(s.encode('utf-8'))
derive('build_package.py', [('question + eight originals', 'question + six originals')])
derive('check_consult.py', [('question and eight originals', 'question and six originals'), ('([A-H])', '([A-F])'), ('# dispatch C03-C10, C14', '# dispatch C03-C09'),
 ("['C line count 110 vs original 111']", "['C line count 336 vs original 337']")])
