"""Takes away only the chains of empty folders d\\d\\d... that case3.py and case4.py made below runs beside this file."""
import os
from pathlib import Path
runs = Path(__file__).resolve().parent / 'runs'
for r in sorted(runs.glob('deep_*')):
    for e in ('one', 'two'):
        p, chain = '\\\\?\\' + str(r / 'scratch' / e), []
        while os.path.isdir(p + '\\d'):
            p += '\\d'
            chain.append(p)
        for q in reversed(chain):
            os.rmdir(q)
        print(r.name, e, 'levels removed', len(chain))
