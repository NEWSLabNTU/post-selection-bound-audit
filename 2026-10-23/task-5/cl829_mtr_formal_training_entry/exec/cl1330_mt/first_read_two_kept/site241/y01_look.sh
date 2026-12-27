nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail,target /mnt/evo /home | tail -2
echo "== processes with long work"; ps -u thsxw -o pid=,etimes=,pcpu=,rss=,args= --sort=-pcpu | head -14 | cut -c1-200
echo "== cores in use"; ps -eo psr=,pcpu= --sort=-pcpu | awk '$2>20' | head -30 | tr '\n' ';'
echo; echo "== tmux"; ls /tmp/tmux-$(id -u)/ | tr '\n' ' '
echo; for d in $(ls -d /home/thsxw/mtr_womd_* /home/thsxw/cl1341* /mnt/evo/thsxw/cl1341* /mnt/evo/thsxw/cl1344* 2>/dev/null); do echo "$d $(ls "$d" | tr '\n' ' ' | cut -c1-120)"; done
echo "== disk rates"; iostat -dxm 3 2 2>/dev/null | grep -a nvme | tail -4 | cut -c1-150
