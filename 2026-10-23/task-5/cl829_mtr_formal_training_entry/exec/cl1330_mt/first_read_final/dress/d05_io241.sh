nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
cat /sys/block/sdb/queue/scheduler /sys/block/sdb/queue/rotational
echo "controllers for this user"; cat /sys/fs/cgroup/user.slice/user-1000090.slice/user@1000090.service/cgroup.controllers /sys/fs/cgroup/user.slice/user-1000090.slice/cgroup.controllers 2>&1; cat /proc/self/cgroup
command -v systemd-run; ls -d /run/user/1000090/systemd /run/user/1000090/bus 2>&1; ls /var/lib/systemd/linger 2>&1 | grep -c thsxw
tail -n 2 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-200
S="2099191 2099192 2099193"
for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 15
for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{print $1,"processor %",($4-$2)/15}'
awk '$3=="sdb"{print $6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print "sdb read MB/s",($4-$1)*512/1.5e7,"write MB/s",($5-$2)*512/1.5e7,"busy %",($6-$3)/150}'
free -g | sed -n 2p; ps -u thsxw -o pid=,etimes=,cputimes=,ni=,rss=,args= --sort=-rss | head -8 | cut -c1-170
