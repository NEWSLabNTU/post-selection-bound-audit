"""Make ndp_t1/r5/walk_t1_r10q.py from ndp_t1/r4/walk_t1_r8q.py (research 11, 2026-12-23, PC only).
usage: python -I -B mk_walk_r10q.py      Each replacement must occur exactly once; writes the new file exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
src = R5.parent / 'r4' / 'walk_t1_r8q.py'
t = src.read_bytes().decode('utf-8')
R = []


def rep(old, new):
    assert t.count(old) == 1, old[:80]
    R.append((old, new))


rep('''Exit 0 with RESULT: PASS only when''', '''Version r10q (2026-12-23, ndp_t1/r5/walk_t1_r10q.py): r8q with the entry set r5 (ndp_t1/r5/entry35: entry35.py,
win35.py, and r4's accept30.py, flags31.py, fde33.py) and the original side's progress module (r5/host241/t1_prog35.py)
installed as t1_run r5 installs it, with a timing of 3 steps (241: 200).  win35.TEST is a dict; win35.extract is wrapped
so that, for the first seed, a reduced copy of its inputs (the chosen fits' BASEB slices, the N6 fields of the chosen
alphas, n6 choices and test windows, pos_r, c6_out, per_fold, acted) is pickled to <result>.win_capture.pkl for
test_win35_01.py.  Optional fifth argument 'winfault': win35.extract raises (plan row W5).  Progress lines go to
<result>.progress.jsonl.  The main outputs must equal r8q good01 except the four new fields in actions.jsonl (and the
rows digest in seed.json).
Exit 0 with RESULT: PASS only when''')
rep('''R4 = NDPT1 / 'r4'
sys.path[:0] = [str(R4 / 'entry32'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]''',
    '''R4 = NDPT1 / 'r4'
R5 = NDPT1 / 'r5'
sys.path[:0] = [str(R5 / 'entry35'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]''')
rep('''import entry32 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33
sys.path.insert(0, str(R4 / 'host241'))''', '''import entry35 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35
sys.path.insert(0, str(R5 / 'host241'))
import t1_prog35''')
rep('''fde33.TEST = {}
if len(sys.argv) > 4:
    assert sys.argv[4] == 'fault'

    def _raise(*a, **k):
        raise RuntimeError('injected endpoint failure (walk r7q fault mode)')
    fde33.native = _raise
    RESULT['fault_mode'] = True
for mod in (t, bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33):
    assert Path(mod.__file__).resolve().parent in (T1, R4 / 'entry32', NDPT1), mod.__name__''',
    '''fde33.TEST = {}
win35.TEST = {}
real_extract = win35.extract
if len(sys.argv) > 4:
    assert sys.argv[4] == 'winfault'

    def _raise(*a, **k):
        raise RuntimeError('injected per-window failure (walk r10q winfault mode)')
    win35.extract = _raise
    RESULT['fault_mode'] = 'winfault'
else:
    def capture_extract(d, res, fold, repl, W, K9):
        out = real_extract(d, res, fold, repl, W, K9)
        if not CAPTURED:
            pf6 = {x['outer_fold']: x['chosen'] for x in res.per_fold['N6|F0']}
            pfs = {x['outer_fold']: x['chosen'] for x in res.per_fold['S|F0']}
            alphas = sorted({c['alpha'] for c in pf6.values()} | {c['alpha'] for c in pfs.values()})
            CAPTURED.append(dict(
                BASEB={al: {a: np.array(d['BASEB'][al][a]) for a in pf6} for al in alphas},
                F={(a, pf6[a]['alpha']): {k: np.array(v) for k, v in d['fields']('N6', a, pf6[a]['alpha']).items()}
                   for a in pf6},
                n6={a: dict(ch=dict(d['n6'][a]['ch']), te=np.array(d['n6'][a]['te'])) for a in d['n6']},
                pos_r=np.array(d['pos_r']), c6_out=np.array(d['c6_out']),
                per_fold={k: res.per_fold[k] for k in ('N6|F0', 'S|F0')},
                acted={k: np.array(res.acted[k]) for k in ('N6|F0', 'S|F0')},
                fold=np.array(fold), repl=np.array(repl), out=out))
        return out
    win35.extract = capture_extract
CAPTURED = []
for mod in (t, bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry35', NDPT1), mod.__name__
assert Path(t1_prog35.__file__).resolve().parent == R5 / 'host241\'''')
rep('''main.scoring = scoring
''', '''main.scoring = scoring
PROG = open(str(result_path) + '.progress.jsonl', 'x', encoding='utf-8')


def prog_log(stage, **kw):
    PROG.write(json.dumps(dict(kw, t=stage, at=round(time.time() - T00, 2)), sort_keys=True, default=str) + '\\n')
    PROG.flush()


KERNEL = main.r.fit.__globals__['cl298_core']
progress = t1_prog35.Progress(main, policies, KERNEL, prog_log, timing_steps=3).install()
''')
rep('''RESULT['fde_log'] = [list(x) for x in fde33.LOG]
''', '''RESULT['fde_log'] = [list(x) for x in fde33.LOG]
RESULT['win_log'] = [list(map(str, x)) for x in win35.LOG]
progress.uninstall()
PROG.close()
RESULT['timing'] = progress.timed
RESULT['restored'] = dict(score_ext=KERNEL.score_ext.__globals__ is vars(KERNEL),
                          rss_check=KERNEL.rss_check.__globals__ is vars(KERNEL), run=policies.run.__module__,
                          scoring=main.scoring is scoring)
with open(str(result_path) + '.win_values.pkl', 'xb') as f:
    import pickle
    pickle.dump(win35.TEST, f)
if CAPTURED:
    with open(str(result_path) + '.win_capture.pkl', 'xb') as f:
        import pickle
        pickle.dump(CAPTURED[0], f)
''')
for old, new in R:
    t = t.replace(old, new)
assert '\r' not in t
out = R5 / 'walk_t1_r10q.py'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('walk r10q', hashlib.sha256(t.encode('utf-8')).hexdigest())
