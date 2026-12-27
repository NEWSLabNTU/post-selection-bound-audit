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
CANONSRC = r"""__CANON__"""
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
KEYS = __KEYS__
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
