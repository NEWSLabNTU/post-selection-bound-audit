from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('made38.py', ('''The changes are those of the second reviewer's gen3.py (records/evidence_r7)."""
import made35
from made35 import *
''', '''The changes are those of the second reviewer's gen3.py (records/evidence_r7).
Environment WINDOWS=170: that many windows instead of 25, the same number in every outer fold. The registered table writes
another word beside a cell once it holds 150 windows, which 25 windows can never show."""
import os

import made30
if os.environ.get('WINDOWS'):
    made30.n = int(os.environ['WINDOWS'])
    made30.ids = tuple(sorted(k for f in range(5) for k in
                              [x for x in ('s%04d' % j for j in range(4000)) if made30.independent.fold(x) == f][:made30.n // 5]))
    assert len(made30.ids) == made30.n
    made30.draws = made30.np.random.Generator(made30.np.random.PCG64(20261115)).integers(0, made30.n, (20000, made30.n))
    made30.index = made30.H(made30.json.dumps(made30.ids).encode())
import made35
from made35 import *
made35.SPEED = SPEED = (made35.SPEED * (n // 25 + 1))[:n]
'''))
for name in ('run_joint38.py', 'run_memory38.py', 'run_reference38.py', 'run_endpoint38.py', 'run_ndpnet38.py', 'ndpnet38.py'):
    sub(name, ('import made35 as d\n', 'import made38 as d\n'))
sub('drive38.py', ("runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')\n", '''runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')
MANY = {'many06': (six, 'good', 'raw'), 'many07': (seven, 'good', 'raw'), 'many08': (eight, 'good', 'raw')}         # 170 windows
runs = {**MANY, **runs}
'''),
    ("first = {k: ['run_seed38.py'", "first = {'many_ref': ['run_memory38.py', *D('many_ref'), '6', 'good', '6', 'good', '6', 'good']}\nfirst.update({k: ['run_seed38.py'"),
    ("*v[3:]] for k, v in runs.items()}", "*v[3:]] for k, v in runs.items()})"),
    ("         'refuse': ['run_refuse38.py'", "         'many_joint': ['run_joint38.py', *D('many_joint', 'many06', 'many07', 'many08', 'many_ref'), 'ppp'],\n         'many_reference': ['run_reference38.py', *D('many06')], 'many_records': ['check_records38.py', *D('many06')],\n          'refuse': ['run_refuse38.py'"),
    ("cwd=here, capture_output=True, env=ONE)", "cwd=here, capture_output=True, env=dict(ONE, WINDOWS='170') if 'many' in name else ONE)"),
    ("third = {'extraA'", "third = {'many_endpoint': ['run_endpoint38.py', *D('many_joint/aggregate', 'many06', 'many07', 'many08')],\n         'extraA'"))
