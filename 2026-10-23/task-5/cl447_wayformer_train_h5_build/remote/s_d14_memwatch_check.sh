# CL447 query 14 (ruling CL569 (e)): one read-only look, after 243's clock has passed 2026-11-24T11:20:00+08:00, at whether
# our memory sampler (pid 1615651, code/memwatch.sh v2, started by deploy 12, ssh_log #1428) has ended by itself.
# Sends no signal, writes no file, starts nothing that stays.  If 243's clock is still before 11:20, it looks at nothing.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
p=1615651
lo=$(date -d '2026-11-24T11:20:00+08:00' +%s)
now=$(date +%s)
if [ "$now" -lt "$lo" ]; then
  echo "243 clock $(date -Iseconds) is before 2026-11-24T11:20:00+08:00; nothing looked at"
  echo "RESULT TOO_EARLY"
  exit 0
fi
myuid=$(id -u)
if [ -d /proc/$p ]; then
  owner=$(stat -c %U /proc/$p)
  ouid=$(stat -c %u /proc/$p)
  cmd=$(tr '\0' ' ' < /proc/$p/cmdline | sed 's/ $//')
  btime=$(awk '/^btime/ {print $2}' /proc/stat)
  hz=$(getconf CLK_TCK)
  ticks=$(awk '{print $22}' /proc/$p/stat)
  start=$(( btime + ticks / hz ))
  echo "pid $p present owner=$owner uid=$ouid start=$(date -d @$start -Iseconds) cmd=[$cmd]"
  pidstate=PRESENT
else
  echo "pid $p absent"
  pidstate=ABSENT
fi
lines=$(ps -eo uid=,pid=,etime=,args= | awk -v u=$myuid '$1==u' | grep -F 'memwatch' | grep -v grep)
n=0
[ -n "$lines" ] && n=$(printf '%s\n' "$lines" | wc -l)
echo "our processes whose command line holds memwatch: $n"
[ -n "$lines" ] && printf '%s\n' "$lines"
echo "RESULT pid=$pidstate memwatch_processes=$n"
