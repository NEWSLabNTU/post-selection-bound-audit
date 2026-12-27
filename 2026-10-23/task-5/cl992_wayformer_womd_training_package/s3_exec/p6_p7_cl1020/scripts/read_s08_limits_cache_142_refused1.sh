# read-only, seed 08 (CL1100 items 2 and 3): process chain, time limits in the code it runs, files it holds open, size and page-cache share (fincore) of its data
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
B=/tmp3/thsxw_wf/womd_v1
echo "== gpu1 pids"; nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader
echo "== own processes of womd_v1"
ps -u "$(id -un)" -o pid,ppid,sid,etimes,stat,args | grep -F womd | grep -v grep | cut -c1-600
PIDS=$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader | while read p; do grep -qa womd-s20261008 /proc/$p/cmdline && echo $p; done)
echo "== 08 pids: $PIDS"
for p in $PIDS; do
  q=$p; while [ "$q" -gt 1 ]; do echo "CHAIN $q $(tr '\0' ' ' < /proc/$q/cmdline | cut -c1-900)"; q=$(awk '/^PPid/{print $2}' /proc/$q/status); done
  echo "CWD $(readlink /proc/$p/cwd)"
  echo "== open regular files of $p and its children"
  for c in $p $(ps -o pid= --ppid $p); do ls -l /proc/$c/fd 2>&1 | sed -n 's/.*-> \(\/.*\)/\1/p'; awk '$6 ~ /^\/tmp3/ {print $6}' /proc/$c/maps; done | grep -vE '^/(dev|proc)/' | sort | uniq -c | sort -rn | head -60
done
echo "== layout"; ls -la $B $B/train $B/code 2>&1 | cut -c1-200
echo "== time limits in the code"
find $B/code $B/launch $B/train -maxdepth 4 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' -o -name '*_s' -o -name checkpoints \) -prune -o -type f \( -name '*.py' -o -name '*.sh' -o -name '*.yaml' \) -size -2M -print | while read f; do grep -HnE 'timeout|stall|watchdog|deadline|heartbeat|max_restarts|SIGKILL|SIGTERM|\.kill\(|terminate\(' "$f"; done | cut -c1-260 | head -150
date -Is
