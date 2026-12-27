nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
root=/home/thsxw/cl829_mtr_policy/blindfit_r3
date -Is
grep -q '^UNIT_RC 0' "$root/unit.log" && echo UNIT_OK
test ! -e "$root/obs"
cat > "$root/obs_cpu.py" <<'PYEND'
"""Full entry (launch wrapper, supervisor, worker, seal, receipt) on stand-in labels, CPU only.  The driver is the entry's own
tests/obs_driver.py; only its runtime() is replaced so that no card is touched.  usage: obs_cpu.py CODE WORK FIXTURE ..."""
import os
import sys

CODE = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(CODE, 'tests'))
import numpy
import obs_driver as D
import torch

KILLING = ('F10', 'F13', 'F14', 'F17', 'F18', 'F19')
if not sys.argv[3:] or any(f.startswith(KILLING) for f in sys.argv[3:]):
    sys.exit('name the fixtures; those that kill or crash a process are not run here')
D.runtime = lambda: {'threads': 2, 'device': 'cpu', 'device_name': 'cpu', 'cuda_visible_devices': '', 'cublas_workspace_config': ':4096:8',
                     'torch': torch.__version__, 'cuda': str(torch.version.cuda), 'numpy': numpy.__version__}
sys.exit(D.main(sys.argv))
PYEND
echo '339a0ca2ebb2c3ba73e54ee3635a777f7f0703758042022f7fd16eae9df4a9d8  '"$root/obs_cpu.py" | sha256sum -c
cat > "$root/run_obs.sh" <<'RUNEND'
root=/home/thsxw/cl829_mtr_policy/blindfit_r3
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
date -Is
"$py" -B "$root/obs_cpu.py" "$root/code" "$root/obs/a" F01_finite F02_infinity F03_abstention F04_undefined_1se F06_controlled_failure F09_nonfinite F11_refused_real_binding F12_refused_after_success F15_truth_nan F16_late_completion F20_wrapper_refused; echo OBS_A_RC $?
"$py" -B "$root/obs_cpu.py" "$root/code" "$root/obs/b" F01_finite; echo OBS_B_RC $?
for d in a b; do echo "HANDOFF $d $(grep -o 'handoff_sha256[^,]*' $root/obs/$d/runs/F01_finite/public/F01-finite/RECEIPT.json)"; done
date -Is
echo BLINDFIT_OBS_END
RUNEND
mkdir -p "$root/obs"
setsid nohup nice -n 15 ionice -c 2 -n 7 bash "$root/run_obs.sh" > "$root/obs.log" 2>&1 < /dev/null &
echo PID $!
