"""After known() refused the real bindings (label_time): every condition of labels41.Converted.known() on every window, counted one by one, nothing refused, no window
name printed. Opens the three input lists, the windows' own inputs and the bindings file; no scene, no annotation, no label. Usage: diag241.py <code folder> <FACTS.json>"""
import collections
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import numpy as np
import labels41
import ledger41
import release41

t0, facts = time.time(), json.loads(Path(sys.argv[2]).read_bytes())
e = facts.get('labels') or dict(kind='womd-converted', converted_root=release41.PLACES['converted_root'], **{k: dict(path=release41.PLACES[k], sha256=v) for k, v in release41.FIRST_READ.items()})
src = ledger41.Source(ledger41.Files(), facts['inputs'], {}, facts.get('counts', release41.COUNTS), 'latest_consecutive_pair')
src.roster()
src.histories()
rows = labels41.rows(src)
d = json.loads(src.files.get(e['bindings']['path'], e['bindings']['sha256']))
a, scenes, tracks = d['annotations'], d['locators'], d['annotations']['track_id_counts']
bad, kinds, paths, far, odd = collections.Counter(), collections.Counter(), set(), [], []
bad['annotations: path'] += a['path'] != e['annotations']['path']
bad['annotations: digest'] += a['sha256'] != e['annotations']['sha256']
bad['annotations: folder of the program'] += Path(a['proto_dir']) != Path(e['proto']['path']).parent
for r in rows:
    sid, ego = r['scenario_id'], r['sdc_id']
    x, count = scenes.get(sid), tracks.get(sid)
    bad['no locator'] += x is None
    bad['no counts'] += count is None
    if x is None or count is None:
        continue
    p = Path(x['path'])
    kinds['sdc_id ' + type(x['sdc_id']).__name__] += 1
    for name, right in (('scenario_id', x['scenario_id'] == sid), ('sdc_id', str(x['sdc_id']) == ego), ('digest', release41.digest(x['sha256']) if hasattr(release41, 'digest') else len(x['sha256']) == 64),
                        ('path as text', str(p) == x['path']), ('suffix', p.suffix == '.pkl'), ('folder', p.parent.parent == Path(e['converted_root'])), ('path twice', p not in paths),
                        ('ego counted once', count.get(ego) == 1), ('keys text, counts whole', all(type(k) is str and type(v) is int and v > 0 for k, v in count.items())),
                        ('objects of the slots counted', all(s in count for s in r['slots'] if s is not None))):
        bad['locator: ' + name] += not right
    paths.add(p)
    h, seen = r['history']
    for name, right in (('center valid', r['center'][9] == 1), ('ego seen at 20', bool(seen[0, 20])), ('ego at the origin', not h[0, 20, :2].any()), ('looks along x', tuple(h[0, 20, 33:35]) == (0, 1))):
        bad['past: ' + name] += not right
    at = np.flatnonzero(seen[0])
    t = h[0, at, 32].astype(float)
    off = t - h[0, 20, 32] - .1 * (at - 20)
    far.append(float(np.abs(off).max()))
    if far[-1] >= .05 and len(odd) < 4:
        odd.append((at[:1].tolist(), np.round(t, 4).tolist()))
    # the times of the other objects are the same column of the same frame: do they agree with the ego where both are seen
    n = seen.any(1)
    other = np.where(seen & seen[0], h[:, :, 32] - np.where(seen[0], h[0, :, 32], 0), 0)
    bad['past: times of the objects differ from the ego'] += bool(other.any())
far = np.array(far)
print('windows', len(rows), 'conditions not met:', {k: v for k, v in bad.items() if v} or 'none', '| kinds', dict(kinds))
print('largest distance of a past time from the 0.1 s grid, ms: largest %.3f' % (1e3 * far.max()), '| windows above 0.01, 0.1, 1, 10, 50, 100 ms:', [int((far > x / 1e3).sum()) for x in (.01, .1, 1, 10, 50, 100)])
for x in odd:
    print('  one of them: first frame seen', x[0], 'times', x[1])
print('files opened', src.files.files, 'bytes', src.files.bytes, 'seconds %.0f' % (time.time() - t0))
