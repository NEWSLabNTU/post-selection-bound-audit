#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
root='/tmp3/thsxw_wf/cl807/final_prepare_20261203'
printf '%s  %s\n' 'eb379df5989d6f95401852b07887527ab343db79d472d8422915f6c287bda6f2' "$root/run_cl807_production_candidate.py" '0321a6340067d1b7f502f96da2ba5ca25e78a4e93d04a6401ddcda172d8131d1' "$root/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json" | sha256sum -c
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
/home/thsxw/cl464/venv310/bin/python -B "$root/run_cl807_production_candidate.py" "$root/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json" '0321a6340067d1b7f502f96da2ba5ca25e78a4e93d04a6401ddcda172d8131d1' plan
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
printf 'CL807_PRODUCTION_PLAN_NO_OUTPUT_DIRECTORY\n'
PYTHONBREAKPOINT=0 /home/thsxw/cl464/venv310/bin/python -B "$root/run_cl807_production_candidate.py" "$root/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json" '0321a6340067d1b7f502f96da2ba5ca25e78a4e93d04a6401ddcda172d8131d1' parent > "$root/expected_refusal.stdout.txt" 2> "$root/expected_refusal.stderr.txt" && exit 9
cat "$root/expected_refusal.stderr.txt"
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
printf 'CL807_PRODUCTION_DRAFT_EXECUTION_REFUSED\n'
