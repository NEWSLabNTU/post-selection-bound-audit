"""Make ndp_t1/r5/walk_t1_r13q.py from walk_t1_r12q.py (81be05b6...) for the entry set r7 (entry37 with seal37)
(research 11, 2026-12-24, PC only).  Only the entry folder and the seal module name change.  Each replacement must
occur exactly once; the file is written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
t = (R5 / 'walk_t1_r12q.py').read_bytes().decode('utf-8')
assert hashlib.sha256(t.encode()).hexdigest() == '81be05b615efcdb21f64d918ccf864422a0ef798a31b13dbcdec6819658aab73'


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''Exit 0 with RESULT: PASS only when''', '''Version r13q (2026-12-24): r12q with the entry set r7 (ndp_t1/r5/entry37: entry37.py, seal37.py and r6's other
modules); 'sealfault' now replaces seal37.write_seal.  No other change.
Exit 0 with RESULT: PASS only when''')
rep("""sys.path[:0] = [str(R5 / 'entry36'), str(T1)""", """sys.path[:0] = [str(R5 / 'entry37'), str(T1)""")
rep("""import entry36 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal36
""", """import entry37 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal37
""")
rep("""seal36.TEST = {}""", """seal37.TEST = {}""")
rep("""(walk r12q sealfault mode)')
    seal36.write_seal = _raise""", """(walk r13q sealfault mode)')
    seal37.write_seal = _raise""")
rep("""flags31, fde33, win35, seal36):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry36', NDPT1), mod.__name__""",
    """flags31, fde33, win35, seal37):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry37', NDPT1), mod.__name__""")
rep("""RESULT['seal_log'] = [list(map(str, x)) for x in seal36.LOG]
RESULT['seal_called'] = seal36.TEST.get('seal_called')""", """RESULT['seal_log'] = [list(map(str, x)) for x in seal37.LOG]
RESULT['seal_called'] = seal37.TEST.get('seal_called')""")
code = t.split('Exit 0 with RESULT', 1)[1]
assert 'seal36' not in code and 'entry36' not in code and '\r' not in t
with open(R5 / 'walk_t1_r13q.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('walk r13q', hashlib.sha256(t.encode('utf-8')).hexdigest())
