"""Form of the issued administrative release of the Wayformer read (paths, digests, identities, id counts). Counts only are printed."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

P = Path('D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/RELEASE.json')
b = P.read_bytes()
print('sha256', hashlib.sha256(b).hexdigest(), 'bytes', len(b))
d = json.loads(b)
print('keys', sorted(d))
a, loc = d['annotations'], d['locators']
print('annotations', {k: v for k, v in a.items() if k != 'track_id_counts'})
print('locators', len(loc), 'keys', Counter(tuple(sorted(v)) for v in loc.values()))
print('roots', Counter(str(Path(v['path']).parent.parent.as_posix()) for v in loc.values()), 'shards', len({Path(v['path']).parent.name for v in loc.values()}))
print('names as key', sum(Path(v['path']).name == 'sd_waymo_v1.1_%s.pkl' % k for k, v in loc.items()), 'distinct paths', len({v['path'] for v in loc.values()}))
print('types of sdc', Counter(type(v['sdc_id']).__name__ for v in loc.values()), 'digests', sum(bool(re.fullmatch('[0-9a-f]{64}', v['sha256'])) for v in loc.values()))
c = a['track_id_counts']
print('counts', len(c), 'same scenes', set(c) == set(loc), 'types', Counter(type(n).__name__ for x in c.values() for n in x.values()))
print('ego once', sum(c[k].get(str(loc[k]['sdc_id'])) == 1 for k in loc), 'multiplicities', Counter(n for x in c.values() for n in x.values()))
print('plain decimal ids', all(re.fullmatch('0|[1-9][0-9]*', i) for x in c.values() for i in x), 'tracks per scene', min(map(len, c.values())), max(map(len, c.values())))
