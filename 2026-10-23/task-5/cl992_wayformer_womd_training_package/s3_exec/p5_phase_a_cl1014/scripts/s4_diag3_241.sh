# CL1014-04 T3 follow-up r3 (digests of both branches for the comparison with 142), 241, training shard 00008 only, read-only (runtime tmp only): for the two records T3 left
# (365ffc9d326b93f3, 99e1708f44271f93; map_polylines only), run the ego branch (A, cleared) and the training branch
# (C, uncleared) with the r4b scalar argsort routed in, and print the differing map_polylines elements, their slot,
# the argsort column of that slot in each branch, ties at line 788, and the values in each branch.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
cd $RH/runtime/tmp
nice -n 19 $PY -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import contextlib, io, json, sys, types
from pathlib import Path
import numpy as np
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r4b')
sys.path.insert(0, str(CODE))
import build_eval_wf_r4 as b
import scalar_argsort as sa
import fingerprint as fp
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
cfg = json.loads((CODE / 'builder_config.json').read_text())
def dataset(ego, val):
    c = dict(cfg); c['only_train_on_ego'] = ego
    ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = val; ds.starting_frame = 0
    return ds
captured = []
real = np
class NP(types.ModuleType):
    def __getattr__(self, n): return getattr(real, n)
proxy = NP('numpy_proxy')
def argsort(a, axis=-1, **kw):
    line = sys._getframe(1).f_lineno
    assert line in (624, 788, 916) and not kw, (line, kw)
    out = sa.argsort(a, axis)
    captured.append((line, real.array(a, copy=True), out))
    return out
proxy.argsort = argsort
base.np = proxy
def scene_of(key):
    p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
    return read_scenario(str(p.parent), {p.name: ''}, p.name)
for key, sdc in (('365ffc9d326b93f3', '4635'), ('99e1708f44271f93', '3967')):
    res = {}
    for v, ego, clear in (('A', True, True), ('C', False, False)):
        del captured[:]
        scene = scene_of(key)
        if clear: b.clear_future(scene); b.assert_cleared(scene, key)
        ds = dataset(ego, ego)
        with contextlib.redirect_stdout(io.StringIO()):
            out = ds.process(ds.preprocess(scene))
        ids = [str(o['center_objects_id']) for o in out]
        j = ids.index(sdc)
        m788 = [c for c in captured if c[0] == 788][0]
        dist, idx = m788[1], m788[2]
        r = j if dist.shape[0] > 1 else 0
        print('BRANCH', key, v, 'centres', len(ids), 'ego_row', j, 'argsort_lines', sorted(set(c[0] for c in captured)), 'dist_shape', list(dist.shape), flush=True)
        res[v] = (out[j], dist[r], idx[r])
    oA, oC = res['A'][0], res['C'][0]
    for v, o in (('A', oA), ('C', oC)):
        print('DIGESTS', key, v, json.dumps({f: fp.field_digest(f, b.stored(o[f])) for f in fp.FIELDS}, sort_keys=True), flush=True)
    for f in ('map_polylines', 'map_polylines_mask', 'map_polylines_center'):
        print('FIELD', key, f, 'shape', list(oA[f].shape), list(oC[f].shape), 'equal', bool(np.array_equal(oA[f], oC[f])), flush=True)
    diff = np.argwhere(oA['map_polylines'] != oC['map_polylines'])
    print('DIFF_ELEMENTS', key, len(diff), diff[:20].tolist(), flush=True)
    for d in diff[:20]:
        s, p, c = (int(x) for x in d)
        print('VAL', key, [s, p, c], 'A %.9g' % oA['map_polylines'][s, p, c], 'C %.9g' % oC['map_polylines'][s, p, c],
              'bitsA', oA['map_polylines'][s, p, c].view(np.uint32).item(), 'bitsC', oC['map_polylines'][s, p, c].view(np.uint32).item(),
              'maskA', int(oA['map_polylines_mask'][s, p]), 'maskC', int(oC['map_polylines_mask'][s, p]), flush=True)
    for s in sorted(set(int(d[0]) for d in diff))[:5]:
        for v in ('A', 'C'):
            o, dist, idx = res[v]
            col = int(idx[s]); dv = float(dist[col])
            ties = np.flatnonzero(dist == dv)
            print('SLOT', key, s, v, 'column', col, 'dist %.17g' % dv, 'tied_columns', ties.tolist(), 'n_columns', len(dist),
                  'mask_sum', int(o['map_polylines_mask'][s].sum()), 'row', o['map_polylines'][s][:, :].round(6).tolist()[:4], flush=True)
print('DIAG3_DONE', flush=True)
PY
echo "CLOCK_END $(date '+%F %T %z')"
