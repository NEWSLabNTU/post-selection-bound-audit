"""142, read only, python -I -B trace_extra.py. Written after accept_trace.py passed; explains INFO rows, changes no criterion."""
import json, re, time
from pathlib import Path
R, F, S = Path('/tmp3/thsxw_wf/wf1206_walk_03'), Path('/tmp3/thsxw_wf/wf1206'), 's20261006'
gone = ('/tmp/qyg_xfhv', '/tmp/tmp7n1qkacn', 'wandb-media', 'wandb-artifacts')
for f in sorted((R / 'w5trace/forward').glob('t.*')):
    for x in f.read_text('utf-8', 'surrogateescape').splitlines():
        if any(g in x for g in gone):
            print('GONE', x[:260])
load = lambda p: json.loads(p.read_bytes())['paths']


def plain(names, root):
    out = set()
    for p in names:
        p = p.replace(str(root), 'ROOT')
        p = re.sub(r's2026100[678]', 'SEED', p)
        p = re.sub(r'/[0-9a-f]{64}\.(json|npz)', r'/WINDOW.\1', p)
        out.add(re.sub(r'^/tmp/[^/]+', '/tmp/TMP', p))
    return out


a = plain(load(R / ('service/ex/%s.opens.json' % S)), R)
for s in ('s20261006', 's20261007', 's20261008'):
    b = plain(load(F / ('service/ex/%s.opens.json' % s)), F)
    print('FORMAL', s, 'same', len(a & b), 'only traced', sorted(a - b), 'only formal', sorted(b - a))
T = lambda p: time.strftime('%F %T', time.localtime(p.stat().st_mtime))
print('EXIT', (R / ('service/ex/%s.exit.json' % S)).read_text()[:600])
w = sorted((R / S).glob('*.npz'), key=lambda p: p.stat().st_mtime)
print('TIMES access', T(R / (S + '.access.json')), 'first shard', T(w[0]), 'shard 50', T(w[49]), 'last shard', T(w[-1]), 'done', T(R / (S + '.done.json')))
w2 = Path('/tmp3/thsxw_wf/wf1206_walk_02')
for s in ('s20261007', 's20261008'):
    v = sorted((w2 / s).glob('*.npz'), key=lambda p: p.stat().st_mtime)
    print('WALK02', s, 'access', T(w2 / (s + '.access.json')), 'first', T(v[0]), 'shard 50', T(v[49]), 'last', T(v[-1]), 'done', T(w2 / (s + '.done.json')))
