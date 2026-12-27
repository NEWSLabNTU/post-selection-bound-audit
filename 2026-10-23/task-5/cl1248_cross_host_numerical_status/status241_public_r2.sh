set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits | while read -r pid; do
  if ps -u "$(id -u)" -o pid= | grep -Eq "^[ ]*$pid$"; then echo "OUR_GPU_PID $pid"; fi
done
tmux list-sessions -F '#S' | grep -Ei 's08|wf_p7|wfp7' || :
p=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
log="$p/waiter_s08_main/console_00_actions.txt"
if test -f "$log"; then
  grep -Eo '[0-9T:+-]+ actions [0-9]+ of [0-9]+, [0-9.]+ per second' "$log" | tail -3
fi
python3 -I -B -S - "$p" <<'PY'
import sys,json,pathlib
base=pathlib.Path(sys.argv[1])
for task in ('waiter_s08_main','waiter_s08_later'):
    path=base/task/'EXIT.json'
    if path.is_file():
        j=json.loads(path.read_bytes())
        print(task,{k:j[k] for k in ('rc','returncode','status','time','end_time') if k in j})
    else:
        print(task,'no exit receipt yet')
path=pathlib.Path('/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/START.json')
if path.is_file():
    j=json.loads(path.read_bytes())
    print('s08_full_actions',j.get('pid'),j.get('time'))
PY
date -Is
