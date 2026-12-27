"""Derive build_package.py and check_consult.py from the previous round; each replacement must match exactly once."""
from pathlib import Path
EX = Path(__file__).resolve().parents[1]; OLD = EX.parents[1]/'cl_mainline_consult_strengthen_20261225/exec/tools'
M = 'cl_mainline_consult_baseline_20261226/'; O = 'cl_mainline_owner_20261225/'
ROWS = [('Q', M + 'QUESTION_BASELINE_ROLE.md', 'bbcaf44cf30fef5bce49d5c3d7f039b393c960dc1aa68daf607c869de8e30d48'),
 ('A', 'cl_mainline_board6_20261225/MAINLINE_BOARD_6_20261225_r2.md', '8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e'),
 ('B', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md', '7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09'),
 ('C', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222_r2.md', 'c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2'),
 ('D', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
 ('E', M + 'materials/cl298_core.py', '9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468'),
 ('F', M + 'materials/cl259_core.py', 'cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae'),
 ('G', O + 'OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt', 'f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa'),
 ('H', O + 'OWNER_N6_BASELINE_ROLE_2351_20261225.txt', 'f9f85f1f9062d9f0212fb3f93212590b67e34607923145f355de33a4fec681e3')]
NEW = 'SRC = [' + ',\n '.join(map(repr, ROWS)) + ']'
def derive(old, new, reps):
    s = (OLD/old).read_bytes().decode('utf-8')
    body = s[s.index("SRC = [('Q'"):s.index("9d562b')]") + len("9d562b')]")]
    for a, b in [(body, NEW)] + reps:
        assert s.count(a) == 1, (old, s.count(a), a); s = s.replace(a, b)
    with (EX/'tools'/new).open('xb') as f: f.write(s.encode('utf-8'))
derive('build_package.py', 'build_package.py', [('question + seven originals', 'question + eight originals')])
derive('check_consult_02.py', 'check_consult.py', [('question and seven originals', 'question and eight originals'), ('([A-G])', '([A-H])'), ('# dispatch C03-C10', '# dispatch C03-C10, C14'),
 ("['C line count 649 vs original 650', 'log entries used 9 of 10']", "['C line count 110 vs original 111']"),
 ("one word changed on a placeholder line', a1(q.replace(b'10417_<host>', b'10418_<host>')), ['G line 171 text around placeholder']", "one byte added to one original line', a1(b'\\n'.join(L[:k] + [L[k] + b'x'] + L[k + 1:])), ['C line 20 differs']")])
