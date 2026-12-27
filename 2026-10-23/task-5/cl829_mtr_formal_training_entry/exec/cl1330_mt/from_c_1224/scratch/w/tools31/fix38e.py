from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('drive38.py', ("runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')\n", '''runs['s06_%s_unwritten' % f] = (six, 'good', 'raw', f, 'finish_fails')
MANY = {'many06': (six, 'good', 'raw'), 'many07': (seven, 'good', 'raw'), 'many08': (eight, 'good', 'raw')}         # 170 windows
runs = {**MANY, **runs}
'''),
    ("first = {k: ['run_seed38.py'", "first = {'many_ref': ['run_memory38.py', *D('many_ref'), '6', 'good', '6', 'good', '6', 'good']}\nfirst.update({k: ['run_seed38.py'"),
    ("*v[3:]] for k, v in runs.items()}", "*v[3:]] for k, v in runs.items()})"),
    ("         'refuse': ['run_refuse38.py'", "         'many_joint': ['run_joint38.py', *D('many_joint', 'many06', 'many07', 'many08', 'many_ref'), 'ppp'],\n         'many_reference': ['run_reference38.py', *D('many06')], 'many_records': ['check_records38.py', *D('many06')],\n          'refuse': ['run_refuse38.py'"),
    ("cwd=here, capture_output=True, env=ONE)", "cwd=here, capture_output=True, env=dict(ONE, WINDOWS='170') if 'many' in name else ONE)"),
    ("third = {'extraA'", "third = {'many_endpoint': ['run_endpoint38.py', *D('many_joint/aggregate', 'many06', 'many07', 'many08')],\n         'extraA'"))
