set -eu
date -Is
hostname
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
cd /tmp3/thsxw_mtr_formal/mtr0708_chain
ps -p 2406577 -o pid,ppid,etime,comm || :
ps -u "$(id -u)" -o pid,ppid,etime,comm,args | grep -E '[c]hain_mtr.py|[m]tr0708|[s]tart07|[r]esume07|[w]ait07' |cut -c1-250 || :
ls -ld state_07
ls -1 state_07 | head -25
if test -f chain_mtr.py; then sha256sum chain_mtr.py;fi
if test -e state_07/STOP; then echo STOP_PRESENT;else echo NO_STOP;fi
for f in state_07/events.jsonl state_07/chain.log state_07/status.json;do if test -f "$f";then tail -2 "$f" |cut -c1-250;fi;done
tmux list-sessions -F '#S'
tail -n 3 /home/thsxw/cl1203_wf_gpu1/watch.log
date -Is
