nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
D=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/b8
p=$(cat $D/b8.pid); ps -o pid,lstart,etime,stat,pcpu,args -p $p || echo "pid $p not running"
wc -l < $D/progress.jsonl 2>/dev/null || echo 0
tail -c 600 $D/b8.log
ls $D/out 2>/dev/null
echo === end
