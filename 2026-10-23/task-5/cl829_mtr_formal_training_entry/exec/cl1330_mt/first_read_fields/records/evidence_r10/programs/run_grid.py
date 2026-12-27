"""run_seed40.py with one threshold for every arm and fold, in the main fit and in the independent one. Usage: run_grid.py <inf|-inf|half> <arguments of run_seed40.py>"""
import math, runpy, sys
from pathlib import Path
from fit29 import native, independent
q = sys.argv[1]; src = Path(independent.__file__).read_text('utf-8')
if q == 'half':                                      # folds: only two thresholds left, inf and -inf, so that N6 and N6-1se often agree
    grid, text = [math.inf] * 6 + [-math.inf] * 6, '[math.inf]*6+[-math.inf]*6'
else:
    grid, text = [float(q)] * 12, "[float('%s')]*12" % q
assert src.count('[math.inf,*middle,-math.inf,0.]') == 1
exec(compile(src.replace('[math.inf,*middle,-math.inf,0.]', text), independent.__file__, 'exec'), independent.__dict__)
native.Grid.grid_thresholds = staticmethod(lambda s: enumerate(grid))
H = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.argv = [str(H / 'run_seed40.py')] + sys.argv[2:]
runpy.run_path(sys.argv[0], run_name='__main__')
