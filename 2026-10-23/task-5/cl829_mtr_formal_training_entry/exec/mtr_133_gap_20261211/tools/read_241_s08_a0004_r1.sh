set -u
# Read-only on 241 (2026-12-12): seed 08 moved from attempt a0003 to a0004 after epoch 30. Prints how a0003 ended, when
# a0004 was launched, which checkpoint it resumed from (lineage rows), the run configuration digests of both attempts and
# the keys in which they differ. No labels, no truth, no writes, no signals.
echo "NOW $(date -Iseconds)"
/usr/bin/python3 -I -S -B - <<'PYEOF'
import hashlib, json
from pathlib import Path
root = Path('/home/thsxw/mtr_formal_241'); seed = 20261008
def show(tag, p, n=900):
    try: print(tag, p.name, p.read_text(errors='replace').strip()[:n].replace('\n', ' '))
    except OSError as e: print(tag, 'MISSING', p, e.__class__.__name__)
for w in ('f08a0003', 'f08a0004'):
    for f in ('serial_launch.json', 'serial_exit.json', 's%d/launch.json' % seed, 's%d/exit.json' % seed):
        show('WORK ' + w, root / w / f)
for n in ('a0003', 'a0004'):
    lin = root / 'runs' / ('cl829-mtr-womd-s20261008-' + n) / 'RUN_LINEAGE.jsonl'
    try:
        rows = lin.read_text().splitlines()
        print('LINEAGE', n, 'rows', len(rows))
        for r in rows[:2] + rows[-2:]: print('LINEAGE_ROW', n, r[:700])
    except OSError as e: print('LINEAGE', n, e.__class__.__name__)
    c = root / 'runs' / ('cl829-mtr-womd-s20261008-' + n) / 'checkpoints'
    try: print('CKPTS', n, sorted(x.name for x in c.iterdir() if x.name.endswith('.ckpt')))
    except OSError as e: print('CKPTS', n, e.__class__.__name__)
def flat(v, k=''):
    if isinstance(v, dict):
        for a in v: yield from flat(v[a], k + '/' + str(a))
    elif isinstance(v, list):
        for i, a in enumerate(v): yield from flat(a, k + '/%d' % i)
    else: yield k, v
cfg = {}
for n in ('a0003', 'a0004'):
    p = root / ('evo_nas_s08_' + n) / 'MTR_WOMD_S20261008_NAS.json'
    try:
        raw = p.read_bytes(); print('CONFIG', n, len(raw), hashlib.sha256(raw).hexdigest(), p); cfg[n] = dict(flat(json.loads(raw)))
    except OSError as e: print('CONFIG', n, 'MISSING', e.__class__.__name__)
if len(cfg) == 2:
    a, b = cfg['a0003'], cfg['a0004']; ks = sorted(k for k in set(a) | set(b) if a.get(k, '<absent>') != b.get(k, '<absent>'))
    print('CONFIG_DIFF_KEYS', len(ks), 'of', len(set(a) | set(b)))
    for k in ks[:60]: print('DIFF', k, '|', str(a.get(k, '<absent>'))[:200], '|', str(b.get(k, '<absent>'))[:200])
PYEOF
echo READ241_A0004_END
