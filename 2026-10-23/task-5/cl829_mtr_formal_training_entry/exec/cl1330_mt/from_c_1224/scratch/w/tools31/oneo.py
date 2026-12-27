"""One program of the folder with the environment of the driver. Usage: one.py <program> <args ...>"""
import os, subprocess, sys
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5'); F = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/old40')
REG = os.pathsep.join(str(T5 / x) for x in ('cl1329_keyan11/da29/r2/collect_01', 'cl1329_keyan11/da29/r2', 'cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10', 'cl1324_keyan10/dense'))
env = dict(os.environ, PYTHONPATH=REG, **{k + '_NUM_THREADS': '1' for k in ('OMP', 'OPENBLAS', 'MKL')})
sys.exit(subprocess.run([sys.executable, '-B', '-X', 'utf8', str(F / sys.argv[1]), *sys.argv[2:]], cwd=F, env=env, stdin=subprocess.DEVNULL).returncode)
