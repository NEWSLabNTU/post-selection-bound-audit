# CL1014-03 P4 stop diagnostic, 241, training shard 00008: order-insensitive agent digests of the 32 P4 scenes built
# by the r2 builder's functions (A cleared ego; C uncleared training branch, ego output), and the argsort tie probe.
# Writes nothing outside the r2 runtime folders.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
grep -m1 "model name" /proc/cpuinfo
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
cd $RH/runtime/tmp && nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import contextlib, io, json, sys
from pathlib import Path
import numpy as np
CANONSRC = r"""'''CL1014-03 P4 stop diagnostic: order-insensitive digests of the agent axis (pure numpy, used on both hosts).
valid  = agents with obj_trajs_mask[:, 20] == 1 (distance to centre finite at line 623), digested in stored order;
rest   = the other agent rows (distance 1e10, ties), digested as a sorted set of row bytes;
allset = all agent rows as a sorted set of row bytes.'''
import hashlib
import numpy as np
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
def rows(g):
    a = {f: np.ascontiguousarray(np.asarray(g[f])) for f in AGENT_FIELDS}
    n = a['obj_trajs_mask'].shape[0]
    return a, [b''.join(a[f][i].tobytes() for f in AGENT_FIELDS) for i in range(n)]
def canon(g):
    a, r = rows(g)
    valid = a['obj_trajs_mask'][:, -1] == 1
    hv, hr, ha = hashlib.sha256(), hashlib.sha256(), hashlib.sha256()
    for i in range(len(r)):
        if valid[i]: hv.update(r[i])
    for x in sorted(r[i] for i in range(len(r)) if not valid[i]): hr.update(x)
    for x in sorted(r): ha.update(x)
    return {'n_rows': len(r), 'n_valid_at_20': int(valid.sum()), 'valid_in_order': hv.hexdigest(),
            'rest_as_set': hr.hexdigest(), 'all_as_set': ha.hexdigest()}
def probe():
    x = np.full(40, 1e10); x[[3, 17, 29]] = [5.0, 1.0, 3.0]
    out = {'argsort_default': np.argsort(x)[:32].tolist(), 'argsort_stable': np.argsort(x, kind='stable')[:32].tolist()}
    try:
        from numpy._core._multiarray_umath import __cpu_features__ as cf
        out['simd_true'] = sorted(k for k, v in cf.items() if v and k.startswith(('AVX', 'SSE4', 'FMA')))
    except Exception as e:  # noqa: BLE001
        out['simd_true'] = 'unavailable %s' % e
    return out"""
ns = {}; exec(compile(CANONSRC, 'canon.py', 'exec'), ns)
print('NUMPY', np.__version__, 'PROBE', json.dumps(ns['probe'](), sort_keys=True))
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r2')
sys.path.insert(0, str(CODE))
import build_eval_wf_r2 as b
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
cfg = json.loads((CODE / 'builder_config.json').read_text())
def dataset(ego, val):
    c = dict(cfg); c['only_train_on_ego'] = ego
    ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = val; ds.starting_frame = 0
    return ds
DS = {'A': (dataset(True, True), True), 'C': (dataset(False, False), False)}
KEYS = [["c71c9fbea774ab19", "59"], ["a88ab964ef683e11", "2451"], ["f03c982b34ef2de7", "2005"], ["dc081938196ce00a", "109"], ["85b6c5d1aa8397", "394"], ["22218ff95b4742d", "1534"], ["b1f486ecd534dbfd", "2319"], ["c0d653c2e3b910d0", "2042"], ["2555a9632ed06114", "4598"], ["537f3d08ffc05e1e", "782"], ["a977c9e1abd4eb8d", "1343"], ["abc2a1f935023972", "1299"], ["b0f3224aa652a002", "4047"], ["af82d920bbc0692a", "4845"], ["c66b2b73af7564a6", "944"], ["3bbb8230b16b54f6", "2739"], ["10e424d5522ff037", "82"], ["f1389bad532eafef", "3911"], ["88f148814a22a22a", "812"], ["218322bc3416be67", "4930"], ["363f1cbd5106976d", "3001"], ["3c822228a4d15b2a", "1696"], ["8a9575dc1dbcf709", "117"], ["3a508cc7a0fc0e12", "3171"], ["4fe08d1df538e935", "921"], ["bb0f06a6c3e1633", "2185"], ["1c669abef840996c", "826"], ["1cf8bce7ee409dae", "93"], ["90d0e90c12b8ba36", "4982"], ["7737511247f4ed9", "2571"], ["bfc1cf0ace1a707a", "451"], ["f4d23c6ddeb8b075", "567"]]
for key, sdc in KEYS:
    p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
    for v, (ds, clear) in DS.items():
        scene = read_scenario(str(p.parent), {p.name: ''}, p.name)
        if clear:
            b.clear_future(scene); b.assert_cleared(scene, key)
        with contextlib.redirect_stdout(io.StringIO()):
            out = ds.process(ds.preprocess(scene))
        ego = [o for o in (out or []) if str(o['center_objects_id']) == sdc]
        if len(ego) != 1:
            print('NO_EGO', v, key); continue
        print('CANON', json.dumps({'scenario_id': key, 'host': '241' + v, **ns['canon'](ego[0])}, sort_keys=True), flush=True)
print('CANON_DONE')
PY
echo "CLOCK_END $(date '+%F %T %z')"
