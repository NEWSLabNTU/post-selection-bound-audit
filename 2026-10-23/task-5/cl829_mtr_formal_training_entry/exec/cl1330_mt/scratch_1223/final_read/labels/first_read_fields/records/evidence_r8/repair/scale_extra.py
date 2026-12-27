"""Three made-up seeds of 5,858 windows made from the sealed 170-window ones (values repeated, F journals of real size), written with
staged_r8.record. Then the joint step is written once. Usage: scale_extra.py  -> folder scale/, then check_extra38.py runs on it by itself."""
import json, time, hashlib
from pathlib import Path
import numpy as np
import made30 as d
import check_records38 as R, check_extra38 as X, staged_r8 as st
runs, out, n = Path('../ff8'), Path('scale'), 5858
ids = ['w%05d' % i for i in range(n)]
C = R.P3.C
index = d.H(b'index')
seeds = []
for name in ('many06', 'many07', 'many08'):
    old = json.loads((runs / name / 'receipts.json').read_bytes())['handed']
    box, rec = d.Folder(out / name), {}
    blob = (runs / name / 'F').read_bytes(); head = json.loads(blob[:blob.index(b'\n')])
    j = st.Journal(box, old['seed'], 'F', head['source'], head['order'], index)
    body = np.zeros((440, 6)).tobytes() + np.zeros((31, 2)).tobytes()
    for i in range(n): j.put(st.wire(dict(sid=ids[i], ix=i, slots=['id%014d' % k for k in range(32)], outs=['x%014d' % k for k in range(13)], rows=440, order_rows=31, cv_mm=1., selected=None, fixed=None)) + body)
    j.n, j.actions, j.orders = 1, 1, 1; rec['F'] = j.close((1, 1, 1)); rec['C'] = old['receipts']['C']
    for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
        h, v = R.record((runs / name / arm).read_bytes())
        h = {k: x for k, x in h.items() if k not in ('version', 'seed', 'arm', 'arrays')}
        h.update(source=rec[arm[0]], index=index)
        if 'formal' in h: h['formal'] = rec['F']
        doc = h.get('document')
        if arm == 'F_projection':
            doc['point']['windows'] = n; doc['order_sha256'] = C.ids_digest(ids); doc['bootstrap_order_sha256'] = C.ids_digest(sorted(ids, key=C.utf8_key))
        elif doc: doc['windows'] = n
        if arm == 'F_endpoint':
            for c in doc['cells'].values(): c.update({k: n for k in c if c[k] == 170 and k != 'point'})
        rec[arm] = st.record(box, old['seed'], arm, h, {k: x[np.arange(n) % len(x)] for k, x in v.items()})
    state = dict(old, index=index, receipts=rec)
    (out / name / 'receipts.json').write_text(json.dumps(dict(handed=state)))
    seeds.append((state, [out / name]))
t = time.time(); files = X.rebuild(seeds, d.SEEDS); print('joint step repeated in %.0f s' % (time.time() - t))
(out / 'aggregate').mkdir()
for k, b in files.items(): (out / 'aggregate' / k).write_bytes(b)
e = json.loads(files['MTR_F_EXIT.json']); print({k: v for k, v in e.items() if k in ('status', 'note', 'passers')}, sorted(files))
