set -eu
date -Is
hostname
uptime -s
nvidia-smi --query-gpu=index,uuid,driver_version,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
df -B1 /home /mnt/evo
cd /home/thsxw/cl1286_mtr06_gpu0
test "$(pwd -P)" = "$PWD"
stat -c '%n %s %y %a' run.log EXIT.txt process.lock verified_inputs.log
sha256sum run.log EXIT.txt verified_inputs.log
tail -6 run.log |cut -c1-300
grep -Ec '^(C_END|C_VERIFIED|STOP |FULL_COMPARISON|READBACK_PASS certificate|Traceback)' run.log || :
for p in certificate/LEDGER.jsonl certificate/READBACK.json comparison.json;do test ! -e "$p" || echo "FOUND $p";done
if tmux has-session -t '=cl1286_mtr06_gpu0' 2>/dev/null;then echo ACTIVE;fi
ps -u "$(id -u)" -o pid=,args= |awk '/[p]roduce86[.]py|[r]un86[.]sh/{print $1}'
flock -n process.lock true && echo UNLOCKED
tail -6 /home/thsxw/cl1284_mtr06_gpu0/run.log
cat /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt
date -Is
