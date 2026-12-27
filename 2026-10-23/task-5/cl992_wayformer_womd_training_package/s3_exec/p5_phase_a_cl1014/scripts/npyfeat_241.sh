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
for key, sdc in [["c71c9fbea774ab19", "59"], ["a88ab964ef683e11", "2451"], ["f03c982b34ef2de7", "2005"], ["dc081938196ce00a", "109"], ["85b6c5d1aa8397", "394"], ["22218ff95b4742d", "1534"], ["b1f486ecd534dbfd", "2319"], ["c0d653c2e3b910d0", "2042"], ["2555a9632ed06114", "4598"], ["537f3d08ffc05e1e", "782"], ["a977c9e1abd4eb8d", "1343"], ["abc2a1f935023972", "1299"], ["b0f3224aa652a002", "4047"], ["af82d920bbc0692a", "4845"], ["c66b2b73af7564a6", "944"], ["3bbb8230b16b54f6", "2739"], ["10e424d5522ff037", "82"], ["f1389bad532eafef", "3911"], ["88f148814a22a22a", "812"], ["218322bc3416be67", "4930"], ["363f1cbd5106976d", "3001"], ["3c822228a4d15b2a", "1696"], ["8a9575dc1dbcf709", "117"], ["3a508cc7a0fc0e12", "3171"], ["4fe08d1df538e935", "921"], ["bb0f06a6c3e1633", "2185"], ["1c669abef840996c", "826"], ["1cf8bce7ee409dae", "93"], ["90d0e90c12b8ba36", "4982"], ["7737511247f4ed9", "2571"], ["bfc1cf0ace1a707a", "451"], ["f4d23c6ddeb8b075", "567"]]:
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
