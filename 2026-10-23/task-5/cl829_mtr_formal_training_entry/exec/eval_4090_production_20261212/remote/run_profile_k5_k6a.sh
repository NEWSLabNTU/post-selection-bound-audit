nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
date -Is
cd $P/diag_03
for X in "K5 gpu1_formal_perm_s06" "K6a gpu1_formal_batch64_s06"; do
  set -- $X
  test -f $O/$2/LEDGER.jsonl || { echo "WAIT $1"; continue; }
  test -e PROFILE_$1.json || nice -n 10 $PY -B gap_profile.py $O/gpu1_formal_off_s06 $O/$2 PROFILE_$1.json $1
  nice -n 10 $PY -B batch_size_classes.py $O/gpu1_formal_off_s06 $O/$2 $1
  sha256sum PROFILE_$1.json
done
date -Is
echo PROFILE_DONE
