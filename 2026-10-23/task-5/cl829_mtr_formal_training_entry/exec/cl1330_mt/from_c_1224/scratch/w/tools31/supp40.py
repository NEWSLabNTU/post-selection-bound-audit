import json, sys
from pathlib import Path
import paper29
import check_records40 as K
W = Path(sys.argv[1])
print(len(paper29.SIGNED), paper29.SIGNED)
p = next((W / '3e executed share, close').rglob('*SUPPLEMENT*.tsv'))
rows = [l.split('\t') for l in p.read_text('utf-8').splitlines()]
for r in zip(*rows): print(r)
j = json.loads(next((W / '3c flat').rglob('MTR_F_PROJECTION*.json')).read_bytes())
print(sorted(j), sorted(j['site']))
for s, x in j['seeds'].items(): print(s, sorted(x), type(x.get('suppressed')), len(x.get('suppressed') or ()))
names = set(j['site']['suppressed'])
rec = json.loads((Path(sys.argv[2]) / 'F_projection').read_bytes().split(b'\n', 1)[0])['document']
print(sorted(rec), type(rec.get('suppressed')), len(rec.get('suppressed') or ()))
own = rec.get('suppressed')
print(len(names - set(own or ())), sorted(names - set(own or ()))[:5], [x for x in names if x not in K.KEYS][:5])
