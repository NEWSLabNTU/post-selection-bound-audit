nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
D=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe
p=2217266
[ -d /proc/$p ] || { echo "ALREADY_GONE"; ls -la $D; exit 0; }
cmd=$(tr '\0' ' ' < /proc/$p/cmdline); cwd=$(readlink /proc/$p/cwd); owner=$(stat -c %U /proc/$p)
echo "owner=$owner"; echo "cwd=$cwd"; echo "cmd=$cmd"; ps -o pid,lstart,etime,stat,args -p $p
case "$cmd" in *"-m cl131.cache_build --out cache --split dev"*"--windows probe_windows.txt"*) ok_cmd=1;; *) ok_cmd=0;; esac
if [ "$owner" = thsxw ] && [ "$cwd" = "$D" ] && [ $ok_cmd = 1 ]; then
  echo IDENTITY_OK; kill -TERM "$p"
  for i in $(seq 1 60); do [ -d /proc/$p ] || break; sleep 2; done
  [ -d /proc/$p ] && echo STILL_RUNNING || echo EXITED
else
  echo IDENTITY_MISMATCH_NOT_STOPPED; exit 4
fi
pgrep -u thsxw -af cl131 || echo no_cl131_process
ls -la $D
test -e $D/cache && echo CACHE_LEFTOVER || echo NO_CACHE_DIR
echo === end
