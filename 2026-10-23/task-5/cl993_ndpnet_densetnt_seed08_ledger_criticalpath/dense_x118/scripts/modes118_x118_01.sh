nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-06 extra reading on 118 (CPU, nice 19): x118_modes.py on the finished run against the reference rows.
set -u
J=/home/thsxw/dense_x118_20261211
echo "START $(date -Is)"
sha256sum "$J/code/x118_modes.py"
test ! -e "$J/modes.json" || { echo "REFUSED: modes.json exists"; exit 1; }
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B "$J/code/x118_modes.py" --run "$J/run" \
  --ref "$J/ref/ledger06_fh95.sqlite" --windows "$J/code/first_hour_windows.txt" --out "$J/modes.json"
echo "MODES_EXIT $?"
cat "$J/modes.json"
echo "END $(date -Is)"
