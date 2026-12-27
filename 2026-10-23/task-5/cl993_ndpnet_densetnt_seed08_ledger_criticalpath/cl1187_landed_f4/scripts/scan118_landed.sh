nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: the entry r4 stores the landed displacement float64(float32(x+dx)) - float64(float32(x)) as float32 and asserts that this is exact. Over all 5,858 windows and the four arms of the 0.1 m subset and the six larger N1/N1b amplitudes: where is it not, where is float64 not, and what are the coordinates there. No labels: the first 21 frames only. Lowest priority, one process.
date -Is; grep -l "not exact in float32" /home/thsxw/dense_checks118_20261214/out/*/kd.log; cd /tmp; time nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import gzip, hashlib, json, collections, sys
from pathlib import Path
import numpy as np
N = Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1'); E = Path('/home/thsxw/dense_n1zero118_20261213/entry')
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
pool = descriptor_pool.DescriptorPool()
for d in descriptor_pb2.FileDescriptorSet.FromString((E / 'scenario_descriptor_set.pb').read_bytes()).file: pool.Add(d)
S = message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
rows = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]; idx = {s: i for i, s in enumerate(sorted((r['scenario_id'] for r in rows), key=lambda s: s.encode()))}
ARMS = [('N1', 1, i, a) for i, a in enumerate((.1, .3, 1., 3.))] + [('N1b', 3, i, a) for i, a in enumerate((.1, .3, 1., 3.))] + [('N2', 2, i, a) for i, a in enumerate((.01, .1))]
C = {f'{p}_{a:g}': collections.Counter() for p, _, _, a in ARMS}; ex = collections.defaultdict(list); wins = collections.defaultdict(set)
for r in rows:
    raw = gzip.decompress((N / r['payload']).read_bytes()); assert hashlib.sha256(raw).hexdigest() == r['payload_sha256']; s = S.FromString(raw); near, far = r['roster'][1:], r['outside']; need = set(near + far)
    T = {t.id: (np.array([(v.center_x, v.center_y) for v in t.states[:21]]), np.array([v.valid for v in t.states[:21]], bool)) for t in s.tracks if t.id in need}; B = {o: (xy[ok], xy[ok].astype('<f4').astype('<f8')) for o, (xy, ok) in T.items()}
    for p, e, lv, amp in ARMS:
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, e, lv, idx[r['scenario_id']]]))); nL = len(near) * len(far); objs = [o for o in near for _ in far] if p == 'N1' else near * nL if p == 'N1b' else near + far
        if not objs: continue
        u = g.random(len(objs)); a = 2 * np.pi * u; dxy = np.stack([amp * np.cos(a), amp * np.sin(a)], 1); c = C[f'{p}_{amp:g}']; order = collections.defaultdict(list)
        for i, o in enumerate(objs): order[o].append(i)
        bad_draws = set()
        for o, ii in order.items():
            x, b = B[o]; ii = np.array(ii)
            for part in np.array_split(ii, max(1, len(ii) // 2000)):
                af = (x[None] + dxy[part][:, None]).astype('<f4').astype('<f8'); d = af - b[None]; c['values'] += d.size; bad = d.astype('<f4').astype('<f8') != d; c['not_f8'] += int(((b[None] + d) != af).sum()); n = int(bad.sum())
                if n:
                    c['not_f4'] += n; err = np.abs(d.astype('<f4').astype('<f8') - d)[bad].max(); c['max_err_1e-18'] = max(c['max_err_1e-18'], int(err * 1e18)); k, f, q = np.argwhere(bad)[0]; bad_draws |= {(i // len(near) if p == 'N1b' else i if p == 'N1' else 0) for i in part[np.unique(np.argwhere(bad)[:, 0])]}; wins[f'{p}_{amp:g}'].add(r['window_id'])
                    if len(ex[f'{p}_{amp:g}']) < 2: ex[f'{p}_{amp:g}'].append((r['window_id'], o, repr(float(b[f, q])), repr(float(af[k, f, q])), repr(float(d[k, f, q]))))
        c['records'] += nL if p != 'N2' else 1; c['records_not_f4'] += len(bad_draws)
for k, c in C.items(): print(k, dict(c), 'windows', len(wins[k]), ex[k][:2], flush=True)
print('windows with any', len(set().union(*wins.values())) if wins else 0)
PY
