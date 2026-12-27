"""Make ndp_t1/r5/walk_t1_r12q.py from walk_t1_r11q.py (0c806aac...) for the entry set r6 (entry36 with seal36)
(research 11, 2026-12-23, PC only).  Each replacement must occur exactly once; the file is written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
t = (R5 / 'walk_t1_r11q.py').read_bytes().decode('utf-8')
assert hashlib.sha256(t.encode()).hexdigest() == '0c806aacf9054f9643f415c893b981637969fe9153ebe96f2757e9e4547be44e'


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''Exit 0 with RESULT: PASS only when''', '''Version r12q: r11q with the entry set r6 (ndp_t1/r5/entry36: entry36.py, seal36.py and r5's modules); seal36.LOG goes
into the result json.  The optional fifth argument is now 'sealfault' (seal36.write_seal raises; plan row S4) and the
win35 capture is always on.  The main outputs must equal r11q good01 outside <out>/early_seal/.
Exit 0 with RESULT: PASS only when''')
rep("""sys.path[:0] = [str(R5 / 'entry35'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]""",
    """sys.path[:0] = [str(R5 / 'entry36'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]""")
rep("""import entry35 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35
""", """import entry36 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal36
""")
rep("""if len(sys.argv) > 4:
    assert sys.argv[4] == 'winfault'

    def _raise(*a, **k):
        raise RuntimeError('injected per-window failure (walk r10q winfault mode)')
    win35.extract = _raise
    RESULT['fault_mode'] = 'winfault'
else:
    def capture_extract""", """seal36.TEST = {}
if len(sys.argv) > 4:
    assert sys.argv[4] == 'sealfault'

    def _raise(*a, **k):
        raise RuntimeError('injected seal failure (walk r12q sealfault mode)')
    seal36.write_seal = _raise
    RESULT['fault_mode'] = 'sealfault'
if True:
    def capture_extract""")
rep("""for mod in (t, bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry35', NDPT1), mod.__name__""",
    """for mod in (t, bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal36):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry36', NDPT1), mod.__name__""")
rep("""RESULT['win_log'] = [list(map(str, x)) for x in win35.LOG]
""", """RESULT['win_log'] = [list(map(str, x)) for x in win35.LOG]
RESULT['seal_log'] = [list(map(str, x)) for x in seal36.LOG]
RESULT['seal_called'] = seal36.TEST.get('seal_called')
""")
with open(R5 / 'walk_t1_r12q.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('walk r12q', hashlib.sha256(t.encode('utf-8')).hexdigest())
