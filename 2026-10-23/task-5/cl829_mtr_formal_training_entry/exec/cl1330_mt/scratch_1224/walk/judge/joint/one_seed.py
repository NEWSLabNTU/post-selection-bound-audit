"""One made-up seed straight through staged_r11, as rehearsal/direct41.py does it. No parent41, no seed41."""
import os, sys, time
from pathlib import Path
for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
HERE = Path(__file__).resolve().parent
Q = HERE.parents[3] / 'first_read_final'
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import direct41
t = time.time()
g, seed = sys.argv[1], int(sys.argv[2])
direct41.one(HERE / ('set_' + g), HERE / 'fake_run', HERE / ('out_' + g), seed, False)
print(g, seed, sorted(p.name for p in (HERE / ('out_' + g) / str(seed)).iterdir()), round(time.time() - t, 1), 's')
