nvidia-smi
set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
D=/home/thsxw/cl788/wfpdiff_cuda_wait
cd "$D"
sha256sum -c --quiet SHA256SUMS
echo '53737010410d40e5d06686b1b6e590e70ab724628c21ef4b0611914afff49454  wait_run.py' | sha256sum -c
for x in "$D/wait.log" "$D/STARTED" "$D/wait.sock" /home/thsxw/cl788/wfpdiff_cuda_standin; do
  if [ -e "$x" ]; then echo "exists: $x"; exit 1; fi
done
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw tmux -S "$D/wait.sock" -f /dev/null new-session -d -s wfpdiff_wait -c "$D" "$PY" -IBS "$D/wait_run.py"
echo submitted; date '+%F %T %z'
