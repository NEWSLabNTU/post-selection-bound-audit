# CL1014-04 steps 1 and 3, 241, training shard 00008 only. (a) tie probe with NPY_DISABLE_CPU_FEATURES='AVX2';
# (b) the 32 P4 scenes in evaluation form under that setting (V_AVX2 digests); (c) default setting: for
# dc081938196ce00a capture the argsort inputs at base_dataset line 788 in the ego branch (A) and the training branch
# (C), and print the differing map slot, the polylines each branch put there, their distances and ties.
# Writes nothing outside the r2 runtime folders.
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
for S in AVX2 DEFAULT; do
  case $S in AVX2) F="AVX2";; DEFAULT) F="";; esac
  echo "== $S NPY_DISABLE_CPU_FEATURES='$F'"
  NPY_DISABLE_CPU_FEATURES="$F" SETTING=$S nice -n 19 $PY -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import contextlib, io, json, os, sys, types
from pathlib import Path
import numpy as np
S = os.environ['SETTING']
x = np.full(40, 1e10); x[[3, 17, 29]] = [5.0, 1.0, 3.0]
from numpy._core._multiarray_umath import __cpu_features__ as cf
print('PROBE', S, json.dumps({'argsort_default': np.argsort(x)[:32].tolist(),
      'simd_true': sorted(k for k, v in cf.items() if v and k.startswith(('AVX', 'FMA', 'F16')))}), flush=True)
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r2')
sys.path.insert(0, str(CODE))
import build_eval_wf_r2 as b
import fingerprint as fp
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
cfg = json.loads((CODE / 'builder_config.json').read_text())
def dataset(ego, val):
    c = dict(cfg); c['only_train_on_ego'] = ego
    ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = val; ds.starting_frame = 0
    return ds
KEYS = __KEYS__
SDC = dict(KEYS)
def scene_of(key):
    p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
    return read_scenario(str(p.parent), {p.name: ''}, p.name)
if S == 'AVX2':
    ds = dataset(True, True)
    for key, sdc in KEYS:
        scene = scene_of(key); b.clear_future(scene); b.assert_cleared(scene, key)
        with contextlib.redirect_stdout(io.StringIO()):
            s, = ds.process(ds.preprocess(scene))
        print('V_AVX2 %s' % json.dumps({'record_key': key, 'digests': {f: fp.field_digest(f, b.stored(s[f])) for f in fp.FIELDS}}, sort_keys=True), flush=True)
    raise SystemExit(0)
# (c) capture the argsort inputs at line 788 via a module proxy for base_dataset's np (bound file unchanged)
captured = []
real = np
class NP(types.ModuleType):
    def __getattr__(self, n): return getattr(real, n)
proxy = NP('numpy_proxy')
def argsort(a, *args, **kw):
    line = sys._getframe(1).f_lineno
    out = real.argsort(a, *args, **kw)
    captured.append((line, real.array(a, copy=True), out))
    return out
proxy.argsort = argsort
base.np = proxy
key = 'dc081938196ce00a'; sdc = SDC[key]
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
    m788 = [c for c in captured if c[0] == 788]
    lines = sorted(set(c[0] for c in captured))
    dist, idx = m788[0][1], m788[0][2]
    print('BRANCH', v, 'centres', len(ids), 'ego_row', j, 'argsort_lines', lines, 'dist_shape', list(dist.shape), flush=True)
    res[v] = (out[j], dist[j if dist.shape[0] > 1 else 0], idx[j if idx.shape[0] > 1 else 0])
mpA, mpC = res['A'][0]['map_polylines'], res['C'][0]['map_polylines']
diff = np.argwhere(mpA != mpC)
print('DIFF_ELEMENTS', len(diff), diff.tolist(), flush=True)
for s in sorted(set(int(d[0]) for d in diff)):
    for v in ('A', 'C'):
        o, dist, idx = res[v]
        col = int(idx[s]); dv = float(dist[col])
        ties = np.flatnonzero(dist == dv)
        order_of_ties = [int(t) for t in np.argsort(dist, kind='stable') if dist[t] == dv]
        print('SLOT', s, v, 'column', col, 'dist %.17g' % dv, 'tied_columns', ties.tolist(), 'ranks_of_ties',
              [int(np.flatnonzero(idx == t)[0]) for t in ties], 'n_columns', len(dist),
              'center', o['map_polylines_center'][s].tolist(), 'mask_sum', int(o['map_polylines_mask'][s].sum()), flush=True)
    for v in ('A', 'C'):
        o = res[v][0]
        print('SLOTVAL', s, v, 'points', o['map_polylines'][s][o['map_polylines_mask'][s] == 1][:, :2].tolist(), flush=True)
print('DIAG_DONE', flush=True)
PY
done
echo "CLOCK_END $(date '+%F %T %z')"
