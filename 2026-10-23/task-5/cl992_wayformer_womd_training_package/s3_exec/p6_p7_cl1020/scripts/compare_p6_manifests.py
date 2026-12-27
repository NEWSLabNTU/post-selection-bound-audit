"""P6 manifests of two seeds: compare_p6_manifests.py A B.  The code rows (source/, entry/) must be the same files with the same digests; what is the seed's own must differ."""
import json, sys
from pathlib import Path
a, b = (json.loads(Path(x).read_bytes()) for x in sys.argv[1:3])
code = [{(r['name'], r['source'], r['sha256']) for r in d['files'] if r['name'].startswith(('source/', 'entry/'))} for d in (a, b)]
own = [[(r['name'], r['sha256'][:12]) for r in d['files'] if not r['name'].startswith(('source/', 'entry/'))] for d in (a, b)]
print('SEEDS', a['seed'], b['seed'])
print('CODE_FILES', len(code[0]), len(code[1]), 'SAME' if code[0] == code[1] else 'DIFFER', sorted(code[0] ^ code[1])[:4])
for rows in own:
    print('OWN', rows)
