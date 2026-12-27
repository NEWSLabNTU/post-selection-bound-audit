"""PC side: repeats wait_cause.sh until both cause runs have ended or one has stopped; a lost connection is tried again after a minute.   usage: python -B watch_cause.py FIRST_NUMBER"""
import subprocess
import sys
import time
from pathlib import Path

H = Path(__file__).resolve().parent
E = H.parents[3] / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212'
for i in range(int(sys.argv[1]), int(sys.argv[1]) + 40):
    name = 'supp01_watch_%02d.txt' % i
    subprocess.run([sys.executable, '-B', str(E / 'tools/run118.py'), str(H / 'wait_cause.sh'), name, '--timeout', '3300'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t = (E / 'records' / name).read_text(encoding='utf-8', errors='replace')
    if 'BOTH_ENDED' in t or 'ONE_STOPPED' in t:
        print(name, 'BOTH_ENDED' if 'BOTH_ENDED' in t else 'ONE_STOPPED')
        break
    print(name, 'READ_DONE' in t, flush=True)
    if 'READ_DONE' not in t:
        time.sleep(60)
