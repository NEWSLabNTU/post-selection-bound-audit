"""Tests of version 35: made35 (paths that bend in time), everything that imports it, and the driver with more workers.
The programs under test and the two acceptance programs are those of version 34, unchanged."""
import re
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def rename(t):
    return re.sub(r'\b(made|check_code|ndpnet|old_journal|drive|run_[a-z]+)34\b', r'\g<1>35', t)
for f in ['check_code34.py', 'ndpnet34.py', 'old_journal34.py'] + sorted(p.name for p in F.glob('run_*34.py')):
    (F / f.replace('34.py', '35.py')).write_text(rename((F / f).read_text('utf-8')), 'utf-8', newline='\n')
def put(new, old, pairs):
    t = rename((F / old).read_text('utf-8'))
    for a, b in pairs:
        assert t.count(a) == 1, (new, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / new).write_text(t, 'utf-8', newline='\n')
put('made35.py', 'made34.py', [
('Supersedes made33.py (kept;', 'Supersedes made34.py (kept; its\npaths differed by one straight displacement, so the deletion best by ADE was always best by FDE) and made33.py (kept;'),
("    move = size[:, None, None] * turn * s[None, :, None]\n",
 "    move = size[:, None, None] * turn * s[None, :, None]\n"
 "    bend = np.random.default_rng([seed, i, 34]).normal(scale=.25, size=(na, 1, 2))\n"
 "    move += bend * (s * (1 - s))[None, :, None]          # nothing at 3 s: ADE and FDE prefer different inputs\n")])
put('drive35.py', 'drive34.py', [
('three processes at a time', 'eight processes at a time (fewer if memory is short), one thread each'),
('records/r5/.', 'records/r6/.'), ("'records/r5'", "'records/r6'"),
('import subprocess\n', 'import os\nimport subprocess\n'),
("data, here =", "ONE = dict(os.environ, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})\nWORKERS = int(os.environ.get('WORKERS', 8))\ndata, here ="),
('cwd=here, capture_output=True)', 'cwd=here, capture_output=True, env=ONE)'),
('ThreadPoolExecutor(3)', 'ThreadPoolExecutor(WORKERS)')])
t = (F / 'ACCEPTANCE_PLAN_r5.md').read_text('utf-8')
t = re.sub(r'\b(check_code|run_[a-z]+|drive)34\.py', r'\g<1>35.py', t).replace('# Acceptance plan r5', '# Acceptance plan r6').replace('records/r5/', 'records/r6/')
a = 'frame had no acceleration, so the two constant velocities were equal there. Both are corrected here. PC only'
assert t.count(a) == 1
t = t.replace(a, 'frame had no acceleration, so the two constant velocities were equal there. Both were corrected in r5 (kept), run at 22:30: every check\n'
    'passed but one, in two seeds: the made-up data could not tell the deletion best by ADE from the one best by FDE. `made35.py` adds paths that\n'
    'bend in time. No program under test and no acceptance program has changed since r5. PC only')
(F / 'ACCEPTANCE_PLAN_r6.md').write_text(t, 'utf-8', newline='\n')
