"""The HELD lines of the two acceptances: how many, the same in both, and all of the side tables' small cells. The bytes and the mean speed of the 06 part. Observed beside expected."""
import json
from pathlib import Path

F = Path(__file__).resolve().parent / 'site/final'
x = {w: json.loads((F / (w + '__root__admin__CHECK_20261006_01.json')).read_text('utf-8'))['out'].split('\n') for w in ('planted', 'blank')}
h = {w: [l for l in v if l.startswith('HELD')] for w, v in x.items()}
print('HELD lines', {w: len(v) for w, v in h.items()}, '| expected 24 and 24')
print('the same in both', h['planted'] == h['blank'], '| expected True')
print('of the profile table', all('_profile' in l for l in h['planted']), '| all of one cell', all(l.endswith('_p0a2') for l in h['planted']), '| expected True True')
for w in x:
    d = json.loads((F / (w + '__root__admin__HANDED_20261006.json')).read_text('utf-8'))
    print(w, 'bytes', d['bytes'], 'files', d['files'], 'seconds', d['seconds'], '| MB/s %.2f' % (d['bytes'] / d['seconds'] / 1e6), '| expected about 182 GB, 12.6')
