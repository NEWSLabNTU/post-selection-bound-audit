import json, sys
from pathlib import Path
for f in sys.argv[1:]:
    h = json.loads((Path(f) / 'F_statistics').read_bytes().partition(b'\n')[0])
    t = h['table']
    print(f[-14:], h['gate'], '| table', None if t is None else (len(t), t.get('model_minus_CV')))
