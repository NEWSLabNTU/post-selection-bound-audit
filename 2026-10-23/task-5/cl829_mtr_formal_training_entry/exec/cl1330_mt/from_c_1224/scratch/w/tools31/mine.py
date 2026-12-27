"""One program of the folder with the environment of the driver. Usage: one.py <program> <args ...>"""
import os, subprocess, sys
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5'); F = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
REG = os.pathsep.join(str(T5 / x) for x in ('cl1329_keyan11/da29/r2/collect_01', 'cl1329_keyan11/da29/r2', 'cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10', 'cl1324_keyan10/dense'))
env = dict(os.environ, PYTHONPATH=REG, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})
sys.exit(subprocess.run([sys.executable, '-B', '-X', 'utf8', sys.argv[1], *sys.argv[2:]], cwd=F, env=dict(env, PYTHONPATH=env['PYTHONPATH'] + os.pathsep + str(F)), stdin=subprocess.DEVNULL).returncode)
