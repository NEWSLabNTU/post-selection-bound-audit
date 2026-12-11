#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
root='/tmp3/thsxw_wf/cl807/s06_admission_prep'
entry="$root/run_cl807_production_mtr_r2.py"
release="$root/PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json"
wave='159395f5407aa20898a86b4f5b99ba5361c0a2b66ae2e19022ae2562c6c67537'
printf '%s  %s\n' '490dac7602460a5f9175df1c69b3d56fc6ea1d21917de1538778597d28843d13' "$entry" 'd914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0' "$root/cl807_mtr_control_r1.py" '619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614' "$root/MTR_WATCH_BINDING_S06_r2.json" "$wave" "$release" | sha256sum -c
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8' CUBLAS_WORKSPACE_CONFIG=':4096:8' PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/home/thsxw/cl464/venv310/bin/python -B "$entry" "$release" "$wave" admission-probe
/home/thsxw/cl464/venv310/bin/python -B "$entry" "$release" "$wave" plan
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
printf 'CL807_MTR_R2_TARGET_PLAN_PASS production_submitted=false\n'
