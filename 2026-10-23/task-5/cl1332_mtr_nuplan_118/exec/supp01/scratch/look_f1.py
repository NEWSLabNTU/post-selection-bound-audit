import json, sys
from collections import Counter
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / 'tools'))
import compare_ledgers as C
for case in ('t1/plain', 't1/seed06', 't3/plain', 't3/seed06', 't3/crash', 't3/pause'):
    d = next((H / case / 'prod_r1').glob('cause_full_*'))
    a = json.loads((d / 'DIAG64_FULL.json').read_text())['actions']
    print(case, 'rows', len(a), 'A not stored', sum(not r['A_is_stored'] for r in a), 'B not stored', sum(not r['B_is_stored'] for r in a),
          'A by window', dict(Counter(r['window'][-4:] for r in a if not r['A_is_stored'])), 'B by window', dict(Counter(r['window'][-4:] for r in a if not r['B_is_stored'])))
    print('   rows A', sorted((r['window'][-4:], r['row']) for r in a if not r['A_is_stored'])[:12], ' B', sorted((r['window'][-4:], r['row']) for r in a if not r['B_is_stored'])[:12])
