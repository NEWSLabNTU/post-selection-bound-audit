"""The lines of SHAPES42.txt for F_gain and F_pick, from the headers of made-up seeds that passed the gate and of one that did not. Every old line stays.
Usage: make_shapes43.py <folder with the two records> ..."""
import json
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'code'))
import check_records42 as K
at = R / 'code/SHAPES42.txt'
old = at.read_text('utf-8').split('\n')[:-1]
new = set()
for folder in sys.argv[1:]:
    for arm in ('F_gain', 'F_pick'):
        h = json.loads((Path(folder) / arm).read_bytes().partition(b'\n')[0])
        new |= {'\t'.join((arm, a, what)) for a, what in K.shape(arm, h) if not (a == 'arrays[][]' and what.startswith('list'))}
at.write_text('\n'.join(sorted(set(old) | new)) + '\n', 'utf-8', newline='\n')
print(len(old), 'lines and', len(new - set(old)), 'new')
print('\n'.join(sorted(new - set(old))))
