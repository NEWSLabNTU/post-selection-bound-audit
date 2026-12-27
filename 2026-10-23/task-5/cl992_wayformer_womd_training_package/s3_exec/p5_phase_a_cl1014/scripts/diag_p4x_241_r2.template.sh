# CL1014-03 P4 stop diagnostic, 241, training shard 00008 only: the 32 P4 scenes built in four variants by the r2
# builder's own functions (A cleared ego = R1x; B uncleared ego; C uncleared training branch, ego-centred output;
# (r2: variant D dropped - the training branch reads the future-derived object_summary that clearing removes, #6845)). Prints per-field digests and, against A, the max absolute difference. Writes nothing
# outside the r2 runtime folders.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
cd $RH/runtime/tmp && nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import contextlib, io, json, sys
from pathlib import Path
import numpy as np
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r2')
sys.path.insert(0, str(CODE))
import build_eval_wf_r2 as b
import fingerprint as fp
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
cfg = json.loads((CODE / 'builder_config.json').read_text())
KEYS = __KEYS__
def dataset(ego, val):
    c = dict(cfg); c['only_train_on_ego'] = ego
    ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = val; ds.starting_frame = 0
    return ds
DS = {'A': (dataset(True, True), True), 'B': (dataset(True, True), False), 'C': (dataset(False, False), False)}
for key, sdc in KEYS:
    p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
    got = {}
    for v, (ds, clear) in DS.items():
        scene = read_scenario(str(p.parent), {p.name: ''}, p.name)
        if v == 'A':
            st = [np.asarray(t['state']['valid'], bool) for t in scene['tracks'].values()]
            print('TRACKS', key, 'total', len(st), 'valid_in_past', sum(int(s[:21].any()) for s in st),
                  'valid_only_after_frame20', sum(int((not s[:21].any()) and s[21:].any()) for s in st), flush=True)
        if clear:
            b.clear_future(scene); b.assert_cleared(scene, key)
        with contextlib.redirect_stdout(io.StringIO()):
            out = ds.process(ds.preprocess(scene))
        ego = [o for o in (out or []) if str(o['center_objects_id']) == sdc]
        print('OUT', v, key, 'outputs', None if out is None else len(out), 'ego', len(ego), flush=True)
        if len(ego) == 1:
            got[v] = {f: b.stored(ego[0][f]) for f in fp.FIELDS}
            print('V_%s %s' % (v, json.dumps({'record_key': key, 'digests': {f: fp.field_digest(f, a) for f, a in got[v].items()}}, sort_keys=True)), flush=True)
    for v in ('B', 'C'):
        if 'A' not in got or v not in got:
            continue
        for f in fp.FIELDS:
            a, o = got['A'][f], got[v][f]
            if a.shape != o.shape:
                print('MAXABS', v, key, f, 'shape', a.shape, o.shape, flush=True)
            elif a.dtype.kind in 'fiub' and not np.array_equal(a, o):
                d = np.abs(a.astype(np.float64) - o.astype(np.float64))
                print('MAXABS', v, key, f, 'max_abs_diff %.9g' % d.max(), 'n_diff_elements %d of %d' % (int((d > 0).sum()), d.size), flush=True)
            elif a.dtype.kind not in 'fiub' and a.tobytes() != o.tobytes():
                print('MAXABS', v, key, f, 'non-numeric differs', flush=True)
print('DIAG_DONE', flush=True)
PY
echo "CLOCK_END $(date '+%F %T %z')"
