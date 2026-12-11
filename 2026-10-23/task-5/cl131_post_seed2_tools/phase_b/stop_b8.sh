nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
D=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/b8
p=$(cat $D/b8.pid); echo "pidfile=$p"
[ "$p" = 201608 ] || { echo "STOP: pid file is not 201608"; exit 4; }
[ -d /proc/$p ] || { echo ALREADY_GONE; wc -l < $D/progress.jsonl; exit 0; }
cmd=$(tr '\0' ' ' < /proc/$p/cmdline); cwd=$(readlink /proc/$p/cwd); owner=$(stat -c %U /proc/$p)
echo "owner=$owner"; echo "cwd=$cwd"; echo "cmd=$cmd"; ps -o pid,lstart,etime,stat,args -p $p
start=$(ps -o lstart= -p $p)
case "$cmd" in *"-m cl131.lw_report --counts-only --out out"*"--progress progress.jsonl"*) okc=1;; *) okc=0;; esac
case "$start" in *"Nov 11 15:35:19 2026"*) oks=1;; *) oks=0;; esac
if [ "$owner" = thsxw ] && [ "$cwd" = "$D" ] && [ $okc = 1 ] && [ $oks = 1 ]; then
  echo "IDENTITY_OK progress_before=$(wc -l < $D/progress.jsonl)"; kill -TERM "$p"
  for i in $(seq 1 60); do [ -d /proc/$p ] || break; sleep 2; done
  [ -d /proc/$p ] && echo STILL_RUNNING || echo EXITED
else
  echo IDENTITY_MISMATCH_NOT_STOPPED; exit 4
fi
pgrep -u thsxw -af "cl131" || echo no_cl131_process
ls -la $D; wc -l < $D/progress.jsonl; sha256sum $D/progress.jsonl; tail -c 300 $D/progress.jsonl; echo; tail -c 400 $D/b8.log
echo === end
