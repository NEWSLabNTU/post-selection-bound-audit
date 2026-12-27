# CL1014-03 P4 stop diagnostic, 241, training shard 00008 only: does numpy's argsort tie order on 241 match 142
# (aarch64, #2621) when numpy's AVX/AVX2 dispatch is disabled by NPY_DISABLE_CPU_FEATURES? Probe under three settings,
# then the 32 P4 scenes in the evaluation form (cleared, ego) under the two non-empty settings, printed as V_<n> digests.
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
echo "== settings: S0 none; S1 AVX2 FMA3; S2 AVX AVX2 FMA3 F16C"
for S in S0 S1 S2; do
  case $S in S0) F="";; S1) F="AVX2 FMA3";; S2) F="AVX AVX2 FMA3 F16C";; esac
  echo "== $S NPY_DISABLE_CPU_FEATURES='$F'"
  NPY_DISABLE_CPU_FEATURES="$F" SETTING=$S nice -n 19 $PY -B -s - <<'PY' 2>&1 | grep -v "UserWarning\|warn(\|font_manager"
import contextlib, io, json, os, sys
from pathlib import Path
import numpy as np
x = np.full(40, 1e10); x[[3, 17, 29]] = [5.0, 1.0, 3.0]
from numpy._core._multiarray_umath import __cpu_features__ as cf
print('PROBE', os.environ['SETTING'], json.dumps({'argsort_default': np.argsort(x)[:32].tolist(),
      'simd_true': sorted(k for k, v in cf.items() if v and k.startswith(('AVX', 'FMA', 'F16')))}), flush=True)
if os.environ['SETTING'] == 'S0':
    raise SystemExit(0)
CODE = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r2')
sys.path.insert(0, str(CODE))
import build_eval_wf_r2 as b
import fingerprint as fp
base, WD, read_scenario = b.import_dataset(CODE / 'unitraj_copy')
from omegaconf import OmegaConf
c = json.loads((CODE / 'builder_config.json').read_text())
ds = WD.__new__(WD); ds.config = OmegaConf.create(c); ds.is_validation = True; ds.starting_frame = 0
for key, sdc in __KEYS__:
    p = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008/sd_waymo_v1.1_%s.pkl' % key)
    scene = read_scenario(str(p.parent), {p.name: ''}, p.name)
    b.clear_future(scene); b.assert_cleared(scene, key)
    with contextlib.redirect_stdout(io.StringIO()):
        out = ds.process(ds.preprocess(scene))
    s, = out
    print('V_%s %s' % (os.environ['SETTING'], json.dumps({'record_key': key, 'digests': {f: fp.field_digest(f, b.stored(s[f])) for f in fp.FIELDS}}, sort_keys=True)), flush=True)
PY
done
echo "CLOCK_END $(date '+%F %T %z')"
