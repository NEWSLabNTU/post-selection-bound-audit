set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
test ! -e YIELD
test ! -e job_N2_06.log
test ! -e switch_n2_06/START_OK
/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B "$PWD/code/runner.py" "$PWD/switch_n2_06/config_N2_06.json" check
tail -1 switch_n2_06.log
nvidia-smi --query-gpu=uuid,memory.free,utilization.gpu --format=csv
f=$(ls -t runs/N1_20261006_*/timing.jsonl | head -1)
stat -c '%n %y %s' "$f"
grep -c window_setup "$f"
date -Is
