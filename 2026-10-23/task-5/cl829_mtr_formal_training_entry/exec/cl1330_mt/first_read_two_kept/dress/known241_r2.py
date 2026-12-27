"""All that the label source asks of the bindings and of the past the model was fed, on the real files, before the release is written. It opens the three input lists,
the windows' own inputs and the bindings file; labels41.Converted.known() looks at no scene and at no annotation file, and the place check of ready() is not called.
Prints counts and forms, no window name. Supersedes known241.py (kept): says how far the past times are off the grid and whether the last
step, which the constant-velocity rule uses, is one of them. Usage: known241_r2.py <code folder> <FACTS.json with inputs (and, for a try, counts and labels)>"""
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
entry = facts.get('labels') or dict(kind='womd-converted', converted_root=release41.PLACES['converted_root'], **{k: dict(path=release41.PLACES[k], sha256=v) for k, v in release41.FIRST_READ.items()})
src = ledger41.Source(ledger41.Files(), facts['inputs'], {}, facts.get('counts', release41.COUNTS), 'latest_consecutive_pair')
src.roster()
src.histories()
rows = labels41.rows(src)
source = labels41.Converted(src.files, entry, 20261006, rows)
source.known()
off = [np.abs(h[0, seen[0], 32] - h[0, 20, 32] - .1 * (np.flatnonzero(seen[0]) - 20)).max() for h, seen in src.history]
first = next(iter(rows))
print('bindings and past accepted for windows', len(rows), 'of', facts.get('counts', release41.COUNTS)[0])
print('windows whose ego is seen at the first of the 21 frames', sum(bool(seen[0, 0]) for _, seen in src.history), 'at all 21', sum(bool(seen[0].all()) for _, seen in src.history))
off, last = np.array(off), np.array([abs(h[0, 20, 32] - h[0, 19, 32] - .1) if seen[0, 19] else 0 for h, seen in src.history])
print('counted by the program: windows with a past time off the 0.1 s grid', source.fit['past_off_the_grid'])
for name, x in (('past times of the ego from the grid', off), ('its last step from 0.1 s', last)):
    print(name + ', ms: largest %.1f, windows above 1, 10, 50 ms:' % (1e3 * x.max()), [int((x > k).sum()) for k in (.001, .01, .05)])
at = [i for i, (_, slots, outs, stage) in enumerate(src.fixed.rows) if outs]
print('the same, replaceable windows only (%d):' % len(at), [int((off[at] > k).sum()) for k in (.001, .01, .05)], [int((last[at] > k).sum()) for k in (.001, .01, .05)])
print('form of sdc_id in the bindings', sorted({type(x['sdc_id']).__name__ for x in source.scenes.values()}), 'scenes', len(source.scenes), 'track counts other than 1', sum(v != 1 for r in rows for v in source.tracks[r['scenario_id']].values()))
print('files opened', src.files.files, 'bytes', src.files.bytes, 'seconds %.0f' % (time.time() - t0))
