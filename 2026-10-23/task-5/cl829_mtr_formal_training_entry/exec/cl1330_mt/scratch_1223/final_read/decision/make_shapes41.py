"""New lines of SHAPES40.txt for F_decision, from complete made-up seeds (passed and refused). Every old line stays. Usage: make_shapes41.py <seed folder> ..."""
import json

from setup_test import *
import decision41

K = check_records40
old = (Q / 'before/SHAPES40.txt').read_text('utf-8').split('\n')[:-1]
new = set()
for folder in sys.argv[1:]:
    h = json.loads((Path(folder) / 'F_decision').read_bytes().partition(b'\n')[0])
    new |= {'\t'.join(('F_decision', at, what)) for at, what in K.shape('F_decision', h) if not (at == 'arrays[][]' and what.startswith('list'))}
(Q / 'code/SHAPES40.txt').write_text('\n'.join(sorted(set(old) | new)) + '\n', 'utf-8', newline='\n')
print(len(old), '+', len(new))
print('\n'.join(sorted(new)))
