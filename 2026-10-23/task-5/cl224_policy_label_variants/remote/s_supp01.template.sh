date -Iseconds; uptime
V=/home/thsxw/cl131/policy_pipeline_v1_2_cl224
V11=/home/thsxw/cl131/policy_pipeline_v1_1_cl175
S=$V/supp01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $S && { echo "STOP: $S exists"; exit 3; }
chk() { echo "$2  $1" | sha256sum -c - || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $V11/code/deploy_v1_1_cl175.tar 74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936
mkdir -p $S/code $S/logs $S/tmp
cd $S/code && echo '__B64__' | base64 -d > deploy_v1_2_cl224.tar && chk $S/code/deploy_v1_2_cl224.tar __SHA__ && tar -xf deploy_v1_2_cl224.tar < /dev/null
echo "== pipeline files vs CL224 deployment (must be identical)"
for f in $(cd $V/code && find cl162 inputs -type f ! -path "*__pycache__*" | sort); do cmp -s $V/code/$f $S/code/$f || echo "DIFFERS: $f"; done
( cd $S/code && find . -type f ! -name "deploy_*.tar" ! -path "*__pycache__*" | sort | xargs sha256sum ) > $S/logs/v12_supp01_sha256.txt
export CUDA_VISIBLE_DEVICES=
cd $S/code && CL162_INPUTS=$S/code/inputs CL224_V11_CODE=$V11/code TMPDIR=$S/tmp nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl224 > $S/logs/test_cl224.log 2>&1; echo "test_cl224_rc=$?"
grep -E "^Ran|^OK|FAIL|ERROR|^\[T9\]" $S/logs/test_cl224.log | cut -c1-200
sha256sum $S/logs/test_cl224.log $S/logs/v12_supp01_sha256.txt
echo === end
