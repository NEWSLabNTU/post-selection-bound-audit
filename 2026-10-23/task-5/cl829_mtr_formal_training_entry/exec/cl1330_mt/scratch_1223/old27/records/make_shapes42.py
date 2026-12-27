"""The lines of SHAPES42.txt for F_decision, from the headers of complete made-up seeds. Every old line stays. Usage: make_shapes42.py <folder with F_decision> ..."""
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
    h = json.loads((Path(folder) / 'F_decision').read_bytes().partition(b'\n')[0])
    new |= {'\t'.join(('F_decision', a, what)) for a, what in K.shape('F_decision', h) if not (a == 'arrays[][]' and what.startswith('list'))}
at.write_text('\n'.join(sorted(set(old) | new)) + '\n', 'utf-8', newline='\n')
print(len(old), 'lines and', len(new - set(old)), 'new')
print('\n'.join(sorted(new - set(old))))
