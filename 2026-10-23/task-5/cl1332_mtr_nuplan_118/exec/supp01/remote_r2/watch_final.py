"""PC side: repeats wait_final.sh until seed 06 has ended; a lost connection is tried again after a minute.   usage: python -B watch_final.py FIRST_NUMBER"""
import subprocess
import sys
import time
from pathlib import Path

H = Path(__file__).resolve().parent
E = H.parents[3] / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212'
for i in range(int(sys.argv[1]), int(sys.argv[1]) + 40):
    name = 'supp01_final_%02d.txt' % i
    subprocess.run([sys.executable, '-B', str(E / 'tools/run118.py'), str(H / 'wait_final.sh'), name, '--timeout', '3300'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t = (E / 'records' / name).read_text(encoding='utf-8', errors='replace')
    if 'ALL_ENDED' in t:
        print(name, 'ALL_ENDED')
        break
    print(name, 'READ_DONE' in t, flush=True)
    if 'READ_DONE' not in t:
        time.sleep(60)
