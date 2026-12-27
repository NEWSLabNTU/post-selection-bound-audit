"""A: another cl240_core already loaded under its top-level name. Does ready() stop before the label?"""
import sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(F))
import made32 as d
sys.path.insert(0, str(d.B / 'collect_01/fit29'))
import cl240_core
import projection32
try: projection32.ready(); print('ready() passed')
except Exception as e: print('ready() stops:', type(e).__name__, e)
import staged_r4
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, True, reads)
class S:
    def begin_exclusive(*a): raise SystemError('opened')
try: staged_r4.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, S(), binding)
except Exception as e: print('seed_stage:', type(e).__name__, 'labels taken', reads)
