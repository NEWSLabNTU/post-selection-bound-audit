"""Make ndp_t1/r5/host241b (t1_prog36.py, t1_run.py r5b) from r5/host241 (research 11, 2026-12-23, PC only).
t1_prog36 = t1_prog35 (099a2e22...) + one discarded 1-step fit before the timing; t1_run r5b = r5 (493ca3cf...) importing
t1_prog36.  Each replacement must occur exactly once; files are written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
p35 = (R5 / 'host241/t1_prog35.py').read_bytes().decode('utf-8')
r5 = (R5 / 'host241/t1_run.py').read_bytes().decode('utf-8')
assert sha(p35.encode()) == '099a2e220148ca5b5621d342f69a6b69e890df2265e16fdf1d420febec62a894'
assert sha(r5.encode()) == '493ca3cfa426050eea5756e7c33317dcc7e446dc2a88c5e1b159a2898e64eb58'


def rep(t, old, new):
    assert t.count(old) == 1, old[:70]
    return t.replace(old, new)


p36 = rep(p35, '''every original."""''', '''every original.
t1_prog36 supersedes t1_prog35 (099a2e22..., run once, in the PC walk r10q): the timing first trains one discarded 1-step
fit (in r10q the first measured fit, 1 step of G_direct, took 2.5 s of first-call set-up, which made its per-step figure
negative).  No other change."""''')
p36 = rep(p36, '''        steps = self.timing_steps
        for policy in core.LEARNED:''', '''        steps = self.timing_steps
        train(d, lab, si, core.LEARNED[0], fit_days, sd, core.Config(budgets=(1,)), 1, [])   # discarded warm-up
        for policy in core.LEARNED:''')
r5b = rep(r5, '''No other change.
Exit codes: 0 once() returned''', '''No other change.
Version r5b (ndp_t1/r5/host241b): imports t1_prog36 (the timing with one discarded warm-up fit) in place of t1_prog35.
No other change.
Exit codes: 0 once() returned''')
r5b = rep(r5b, '''    import site_custody, t1_prog35
''', '''    import site_custody, t1_prog36
''')
r5b = rep(r5b, '''accept30, t1_judge_r2, t1_prog35):''', '''accept30, t1_judge_r2, t1_prog36):''')
r5b = rep(r5b, '''    progress = t1_prog35.Progress(''', '''    progress = t1_prog36.Progress(''')
assert r5b.count('t1_prog35') == 2 and 't1_prog35.Progress writes' in r5b and 'in place of t1_prog35' in r5b   # docstring lines only
for name, t in (('t1_prog36.py', p36), ('t1_run.py', r5b)):
    with open(R5 / 'host241b' / name, 'xb') as f:
        f.write(t.encode('utf-8'))
    print(name, sha(t.encode('utf-8')))
