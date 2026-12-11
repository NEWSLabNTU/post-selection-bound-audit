#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_production_r4'
printf '%s  %s\n' \
 'a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c' "$root/run_cl807_production_nas_r4.py" \
 '4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1' "$root/cl807_mtr_record_r4.py" \
 'e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1' "$root/cl807_nas_input_r1.py" \
 '830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78' "$root/MTR_WATCH_BINDING_S06_RECORD_r4.json" \
 'c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073' "$root/AUTHORITY_CL807_S06_RECORD_ONLY_r2.md" \
 'cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23' "$root/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json" | sha256sum -c
test "$(tail -n 1 "$root/CLAIMS_AUTHORITY_CL807_S06_RECORD_ONLY_r2.txt" | tr -d '\r')" = 'RESULT: PASS'
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
/home/thsxw/cl464/venv310/bin/python -B "$root/run_cl807_production_nas_r4.py" "$root/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json" 'cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23' plan
test ! -e '/tmp3/thsxw_wf/cl807/production_s20261006_r1'
printf 'CL807_S06_FINAL_ENTRY_RELEASE_VERIFIED production_submitted=false\n'
