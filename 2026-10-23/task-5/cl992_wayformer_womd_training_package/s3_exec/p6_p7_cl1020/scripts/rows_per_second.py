"""Question 3 of CL1038, from what is measured so far: the memory test's three passes over 5,858 windows on GPU0 (records/FIRST_RETURN_241.txt, lines 24 and 26)."""
import json
from pathlib import Path
rows = (Path(__file__).resolve().parents[1] / 'records/FIRST_RETURN_241.txt').read_text(encoding='utf-8').splitlines()
for n in (24, 26):
    d = json.loads(rows[n - 1])
    for k in ('reference', 'same_batches_again', 'one_window_per_batch'):
        s = d['seconds'][k]
        print('%s %s: %.1f s, %.0f rows per second' % (d['run'], k, s, 5858 / s))
