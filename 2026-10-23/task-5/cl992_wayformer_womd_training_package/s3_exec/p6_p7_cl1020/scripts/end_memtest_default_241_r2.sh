# release CL1028 r2 section 4: end the one waiting process of mine that queues the default-allocator arm at batch 128.  Nothing is deleted.
# It is signalled only if: its command line is memtest_b128.py, the user is me, it has no child, its last row is the wait for b128_default, and that run has no parameter file.
set -u
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
date '+BEFORE %F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/memtest_b128
p=$(tmux list-panes -t =wfp7_memtest_b128 -F '#{pane_pid}' | head -1)
[ -n "$p" ] || { echo "STOP no tmux session wfp7_memtest_b128"; exit 2; }
[ "$(ps -o user= -p $p | tr -d ' ')" = "$(id -un)" ] || { echo "STOP another user"; exit 2; }
A=$(tr '\0' ' ' < /proc/$p/cmdline)
ps -o pid,ppid,user,lstart,etimes,stat -p $p; echo "CMD $A"
case "$A" in *"python -B -s $R.py $R.json "*) ;; *) echo "STOP another command"; exit 2;; esac
C=$(ps -o pid= --ppid $p); [ -z "$C" ] || { echo "STOP it has a child, so it may be running: $C"; ps -o pid,args --ppid $p; tail -n 2 $R/RESULTS.jsonl; exit 3; }
L=$(tail -n 1 $R/RESULTS.jsonl); echo "LAST $L"
echo "$L" | grep -q '"kind": "waiting"' && echo "$L" | grep -q '"run": "b128_default"' || { echo "STOP the last row is not the wait"; exit 3; }
[ ! -e $R/b128_default.json ] && [ ! -e $R/b128_default ] || { echo "STOP b128_default has begun"; exit 3; }
kill -TERM "$p"
for i in 1 2 3 4 5 6 7 8 9 10; do [ -d /proc/$p ] || break; sleep 1; done
[ -d /proc/$p ] && echo "STILL THERE $p" || echo "ENDED $p"
date '+AFTER %F %T %z'
tmux ls
ls -l $R.py $R.json $R.console.txt $R
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
