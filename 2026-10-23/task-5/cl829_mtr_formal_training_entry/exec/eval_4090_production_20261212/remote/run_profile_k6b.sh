nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
date -Is
cd $P/diag_01
test ! -e PROFILE_K6b.json
nice -n 10 $PY -B gap_profile.py $O/gpu1_formal_off_s06 $O/gpu1_cert_off_s06 PROFILE_K6b.json K6b
sha256sum PROFILE_K6b.json
date -Is
echo PROFILE_DONE
