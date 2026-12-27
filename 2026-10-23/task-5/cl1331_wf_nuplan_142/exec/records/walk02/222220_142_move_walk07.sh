nvidia-smi -L >/dev/null
/usr/bin/python3 -I -B - /tmp3/thsxw_wf/wf1206_walk_02 <<'PYEND'
"""142, walk root only. Moves the records of the stopped walk forward s20261007 into failed_NN. Deletes nothing.
Approved in RELEASE_ADDENDUM_01, section 1 item 1. retire.py keeps refusing forwards. usage: move_walk07.py ROOT"""
import json, os, sys, time
from pathlib import Path
root = Path(sys.argv[1])
assert root.name.startswith('wf1206_walk_') and root.parent == Path('/tmp3/thsxw_wf')
s = 's20261007'
assert (root / (s + '.stop.json')).is_file() and not (root / (s + '.done.json')).exists()
n = 1
while (root / ('failed_%02d' % n)).exists():
    n += 1
box = root / ('failed_%02d' % n)
box.mkdir(mode=0o700)
names = [p.relative_to(root) for p in sorted(root.glob(s + '*')) + [root / 'authority' / (s + '.json')] + sorted((root / 'service/ex').glob(s + '.*')) if os.path.lexists(p)]
for x in names:
    (box / x).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.rename(root / x, box / x)
(box / 'WHY.json').write_text(json.dumps(dict(phase=s, reason='CUDA out of memory, another service took 34 GB of the card', moved=[str(x) for x in names], at=time.strftime('%F %T'))))
print('MOVED', len(names), 'entries to', box.name, [str(x) for x in names])
print('left', sorted(p.name for p in root.glob(s + '*')))

PYEND
