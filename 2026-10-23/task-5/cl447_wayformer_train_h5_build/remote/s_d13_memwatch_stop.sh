# CL447 deploy 13 (ruling CL556 (3)): end our memory sampler v2 once, only when pid, owner, command line and start time
# all match the record of deploy 12 (ssh_log #1428, local 2026-11-22T11:16:52+08:00; supplement 09: "11:14 起").
# Any one not matching: nothing is done, the observed values are printed.  Writes no file.
# Start-time window on 243's clock: from 11:10:00 (the supplement's minute 11:14 read as local time is 11:11:04 on 243,
# whose clock is about 176 s behind; one more minute for rounding, then down to the whole ten minutes) to 11:17:00
# (deploy 12's call began at local 11:16:52 and returned within seconds; 243's clock is behind local).
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
p=1615651
want_cmd="bash /mnt/disk1/thsxw/cl447_wayformer_h5/code/memwatch.sh"
lo=$(date -d '2026-11-22T11:10:00+08:00' +%s)
hi=$(date -d '2026-11-22T11:17:00+08:00' +%s)
me=$(id -un)
myuid=$(id -u)
present=no; owner=; ouid=; cmd=; start=
if [ -d /proc/$p ]; then
  present=yes
  owner=$(stat -c %U /proc/$p)
  ouid=$(stat -c %u /proc/$p)
  cmd=$(tr '\0' ' ' < /proc/$p/cmdline | sed 's/ $//')
  btime=$(awk '/^btime/ {print $2}' /proc/stat)
  hz=$(getconf CLK_TCK)
  ticks=$(awk '{print $22}' /proc/$p/stat)
  start=$(( btime + ticks / hz ))
fi
echo "observed pid=$p present=$present owner=$owner uid=$ouid account=$me account_uid=$myuid"
echo "observed cmd=[$cmd]"
echo "expected cmd=[$want_cmd]"
echo "observed start=$start ($( [ -n "$start" ] && date -d @$start -Iseconds )) window=$(date -d @$lo -Iseconds) .. $(date -d @$hi -Iseconds)"
a=no; b=no; c=no
[ "$present" = yes ] && [ "$owner" = "$me" ] && [ "$ouid" = "$myuid" ] && a=yes
[ "$cmd" = "$want_cmd" ] && b=yes
[ -n "$start" ] && [ "$start" -ge "$lo" ] && [ "$start" -le "$hi" ] && c=yes
echo "judged owner=$a command_line=$b start_time=$c"
if [ $a = yes ] && [ $b = yes ] && [ $c = yes ]; then
  kill -TERM "$p"
  echo "TERM sent rc=$?"
  sleep 10
  if [ -d /proc/$p ]; then
    t2=$(awk '{print $22}' /proc/$p/stat)
    echo "after 10 s: pid $p present, start ticks $t2 (before $ticks), cmd=[$(tr '\0' ' ' < /proc/$p/cmdline)]"
    echo "RESULT NOT_GONE"
  else
    echo "after 10 s: pid $p absent"
    echo "RESULT STOPPED"
  fi
  ps -eo uid=,pid=,etime=,args= | awk -v u=$myuid '$1==u' | grep -F 'memwatch' | grep -v grep
  echo "(lines above, if any: our processes whose command line holds memwatch, after the 10 s)"
else
  echo "RESULT NOTHING_DONE"
fi
