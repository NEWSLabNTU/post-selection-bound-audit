date -Iseconds
echo "--- search for training H5 roots anywhere on 241 (names only)"
for r in /mnt/evo /mnt/toshiba /home/thsxw /mnt; do test -d $r && nice -n 19 ionice -c2 -n7 find $r -maxdepth 7 \( -name 'train-s02-batch-00*' -o -name 'h5_trainorder*' \) -not -path '*/proc/*' 2>/dev/null | head -30; done
echo "--- data/train-* under deploy dirs"
ls -la /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/data 2>&1 | head
ls -la /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1 2>&1 | head -30
ls -la /mnt/evo/thsxw/unitraj_av2_v1 /mnt/evo/thsxw | head -40
du -sh /mnt/evo/thsxw/* 2>/dev/null | head -20
echo "--- dev ego rule + 783 correspondence (identifier fields only, CPU)"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 env PYTHONPATH=$C2/code A3B64='__B64__' $PY -B - <<'PYX'
import base64, collections, csv, hashlib, io, os
import h5py
from cl131 import cache_build as CB
from cl131.common import tools_sha256
print('tools_sha256', tools_sha256())
raw = base64.b64decode(os.environ['A3B64'])
print('a3_783.csv sha256', hashlib.sha256(raw).hexdigest())
a3 = list(csv.DictReader(io.StringIO(raw.decode('utf-8'))))
a3_sc = [r['scenario_id'] for r in a3]
print('a3 rows', len(a3), 'unique scenario', len(set(a3_sc)), 'sdc_id values', dict(collections.Counter(r['sdc_id'] for r in a3)))
cache = '/home/thsxw/cl131/formal_s20261007/cache_v2'
hdr, rows = CB.cache_index(cache)
print('cache windows', len(rows), 'status', dict(collections.Counter(r['status'] for r in rows.values())), 'h5_path', hdr.get('h5_path'))
sc_sdc, sc_grp, sc_wid = {}, {}, {}
for wid, row in rows.items():
    meta, _ = CB.load_window(cache, dict(row, npz_file=None))
    s = str(meta['scenario_id'])
    if s in sc_sdc:
        raise SystemExit('duplicate scenario in cache: %s' % s)
    sc_sdc[s], sc_grp[s], sc_wid[s] = str(meta['sdc_id']), meta.get('h5_group'), wid
print('cache scenarios', len(sc_sdc), 'cache sdc_id values', dict(collections.Counter(sc_sdc.values())))
ex = set(a3_sc) & set(sc_sdc)
print('783 correspondence: a3 scenarios found in cache', len(ex), '| cache windows not in a3', len(sc_sdc) - len(ex), '| a3 scenarios missing from cache', len(set(a3_sc) - set(sc_sdc)))
a3_wid = {'%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in a3}
print('a3 window ids (recording|ts|ego) equal the matched cache window ids', a3_wid == {sc_wid[s] for s in ex})
f = h5py.File('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5', 'r')
n = 0; ego = 0; ego_vals = collections.Counter(); notin = 0; grp_ok = 0; per_sc = collections.Counter(); fixed_other = 0
names = list(f.keys())
dec = lambda v: v.decode('utf-8') if isinstance(v, bytes) else str(v)
for g in names:
    grp = f[g]
    cid = dec(grp['center_objects_id'][()]); sid = dec(grp['scenario_id'][()])
    n += 1
    if sid not in sc_sdc:
        notin += 1
        continue
    if cid == sc_sdc[sid]:
        ego += 1; ego_vals[cid] += 1; per_sc[sid] += 1
        grp_ok += int(sc_grp[sid] == g)
print('dev H5 groups', n, '| scenario not in cache', notin)
print('records with center_objects_id == cached sdc_id', ego, '| values', dict(ego_vals), '| scenarios covered', len(per_sc), '| max per scenario', max(per_sc.values()) if per_sc else 0, '| group equals cache h5_group', grp_ok)
fixed = list(ego_vals)[0] if len(ego_vals) == 1 else None
if fixed is not None:
    allfixed = sum(1 for g in names if dec(f[g]['center_objects_id'][()]) == fixed)
    print('records with center_objects_id == %r over the whole dev H5' % fixed, allfixed)
g0 = f[names[0]]
print('fields of one dev group (names, shapes only)', {k: tuple(g0[k].shape) for k in g0.keys()})
PYX
date -Iseconds
