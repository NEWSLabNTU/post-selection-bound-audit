"""window_list() left out for the projection only. Usage: list_projection.py <seed folder> <new folder>"""
import io, runpy, sys
from contextlib import redirect_stdout
H = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, H)
import check_records39 as K
right = K.window_list
K.window_list = lambda who, *a: None if 'projection' in who else right(who, *a)
sys.argv = ['run_records39.py', sys.argv[1], sys.argv[2]]
box = io.StringIO()
try:
    with redirect_stdout(box):
        runpy.run_path(H + '/run_records39.py', run_name='__main__')
except SystemExit as e:
    print('test exit', e.code, box.getvalue().splitlines()[-1])
