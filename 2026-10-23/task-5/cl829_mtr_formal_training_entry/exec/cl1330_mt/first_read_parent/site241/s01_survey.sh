nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
echo "== host"; hostname; id -u; date '+%F %T %z'; nproc; uptime; free -g | head -3
echo "== disks"; df -h /home /mnt/evo /mnt/disk1 2>/dev/null; df -i /mnt/evo | tail -1
echo "== disk type"; findmnt -no FSTYPE,OPTIONS -T /mnt/evo/thsxw; findmnt -no FSTYPE,OPTIONS -T /home/thsxw
echo "== busiest processes"; ps -eo user:12,pid,ni,pcpu,rss,etime,comm --sort=-pcpu | head -16
echo "== own processes"; ps -u "$(id -u)" -o pid,ppid,ni,pcpu,rss,etime,args --sort=start_time | cut -c1-190 | tail -30
echo "== interpreter"; P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ls -l $P; sha256sum "$(readlink -f $P)"; env -i HOME=$HOME PATH=/usr/bin:/bin LC_ALL=C.UTF-8 $P -B -s --version
echo "== tmux"; tmux -V; tmux ls 2>/dev/null
echo "== places"; ls -ld /mnt/evo/thsxw /mnt/evo/thsxw/womd_eval /home/thsxw; umask
