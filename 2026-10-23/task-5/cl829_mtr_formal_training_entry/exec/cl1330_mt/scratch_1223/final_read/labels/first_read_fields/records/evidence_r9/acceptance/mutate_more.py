"""As mutate_records.py for two pieces inside the class and the projection. Usage: mutate_more.py <gate|pooled|beside> <seed folder> <new folder>"""
import inspect, io, runpy, sys, textwrap
from contextlib import redirect_stdout
H = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, H)
import check_records39 as K
name = sys.argv[1]
where, old, new = dict(gate=(K.Seed, " or latest(self.folders, 'F_statistics')", ''),
                       pooled=(None, "(k in hidden or re.fullmatch('companion/[^/]+/[^/]+/pooled', k))", 'k in hidden'),
                       ten12=(None, 'P3.C.ids_digest(ids)', 'P3.C.ids_digest(ids)'))[name]
if where:
    text = inspect.getsource(K.Seed)
    assert text.count(old) == 1
    exec(compile(text.replace(old, new), 'm', 'exec'), K.__dict__)
else:
    text = inspect.getsource(K.projection)
    assert text.count(old) == 1
    exec(compile(text.replace(old, new), 'm', 'exec'), K.__dict__)
sys.argv = ['run_records39.py', sys.argv[2], sys.argv[3]]
box = io.StringIO()
try:
    with redirect_stdout(box):
        runpy.run_path(H + '/run_records39.py', run_name='__main__')
except SystemExit as e:
    code = e.code
lines = box.getvalue().splitlines()
print('mutation', name, 'test exit', code, lines[-1], [x[5:] for x in lines if x.startswith('FAIL')])
