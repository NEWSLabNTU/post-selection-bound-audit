"""Made-up data only. Puts one copy of the program (code or before, environment SIDE) in front, then the made-up windows of first_read_fields."""
import os
import sys
from pathlib import Path

for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
Q = Path(__file__).resolve().parent
SIDE = os.environ.get('SIDE', 'code')
FIELDS = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, str(Q / SIDE))
from fit29 import cl247_core, cl298_core, independent, main, native
import check_records40, staged_r10 as staged
path = list(sys.path)
sys.path.insert(0, FIELDS)
import made40 as d
sys.path[:] = path
import numpy as np

assert Path(staged.__file__).parent == Path(cl298_core.__file__).parents[1] == Q / SIDE
