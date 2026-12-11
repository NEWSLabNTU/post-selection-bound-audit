# poll3 event 2 (watchers=1): which process matches watch_241, and has anything of M_Y started.
# Read-only: the process table and named files of this task.  No directory walk, no signal, no write.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
echo "QUERY_START|$(date -Iseconds)"
H=/home/thsxw/cl417_exposure
matches=$(pgrep -u thsxw -f 'watch_241')
echo "MATCH_COUNT|$(printf '%s' "$matches" | grep -c .)"
show() {
  p=$1
  echo "PROC|$2|pid=$p|$(ps -o user=,ppid=,sid=,lstart=,etime=,stat= -p "$p" 2>/dev/null | tr -s ' ')"
  echo "  exe=$(readlink /proc/$p/exe 2>/dev/null) cwd=$(readlink /proc/$p/cwd 2>/dev/null)"
  echo "  cmd=$(tr '\0\n' '  ' < /proc/$p/cmdline 2>/dev/null | cut -c1-700)"
}
for p in $matches; do
  show "$p" match
  pp=$(ps -o ppid= -p "$p" 2>/dev/null | tr -d ' ')
  [ -n "$pp" ] && [ "$pp" != 1 ] && show "$pp" parent
done
for p in 3011940 3012027; do echo "MX|$p|$(ps -o etime=,stat= -p "$p" 2>/dev/null | tr -s ' ')"; done
for n in ctl/watch ctl/watch2 ctl/watch3 ctl/watch4; do
  for f in state.json watch.log watch.pid; do
    if [ -e "$H/$n/$f" ]; then echo "FILE|$n/$f|$(stat -c '%y|%s' "$H/$n/$f")"; else echo "FILE|$n/$f|absent"; fi
  done
done
echo "V3_PID|$(cat $H/ctl/watch3/watch.pid 2>/dev/null)"
echo "V3_PID_ALIVE|$(ps -o pid=,lstart= -p 3037548 2>/dev/null | tr -s ' ')"
echo "V3_LAST_LOG|$(tail -n 1 $H/ctl/watch3/watch.log 2>/dev/null | cut -c1-300)"
for d in my_r2/code my_r2/runtime smoke/my_r2_b2 smoke/my_r2_b3 mx_r2/code/job/terminal.json; do
  if [ -e "$H/$d" ]; then echo "PATH|$d|present|$(stat -c %y "$H/$d")"; else echo "PATH|$d|absent"; fi
done
echo "GPU_APPS"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "QUERY_END|$(date -Iseconds)"
