nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: section 3 (6f176f41), the ten other trigger windows of N2 06, four passes, one process at a time. Sent once, after HP07-a05 is closed and K6 a03 is started. Own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
date -Is
cd "$D"
sha256sum -c SUMS3
grep -q '^TEST10_RESULT PASS' tests_10.log || { echo "REFUSED: the tests have not passed"; exit 2; }
test ! -e GO_S3.txt; test ! -e s3; test ! -e s3.log
if tmux -S "$D/tmux" has-session -t k11_ten 2>/dev/null; then echo "REFUSED: session exists"; exit 2; fi
echo "$(date -Is) HP07-a05 is closed and K6 a03 is started, see the records of research 11 on the PC" > GO_S3.txt
tmux -S "$D/tmux" new-session -d -s k11_ten -c "$D" "$PY -B code3/run10.py $D > s3.log 2>&1"
sleep 20
tmux -S "$D/tmux" list-panes -t k11_ten -F 'pane #{pane_pid} dead=#{pane_dead}' || true
cut -c1-420 s3.log
date -Is
