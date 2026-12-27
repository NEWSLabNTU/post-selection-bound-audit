nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read-only: who uses / on 118 (CL1076/CL1077 space question)
echo "NOW $(date -Is)"
df -B1 --output=target,avail / /mnt/renegade; df -B1 --output=target,avail /home
tmux ls
ps -eo pid,user,etimes,pcpu,rss,args --sort=-pcpu | head -15 | cut -c1-220
du -xsh /home/thsxw/dense_s0pre118_20261213
find /home/thsxw -xdev -newermt "-25 minutes" -type f -size +200M -printf '%s %TY-%Tm-%TdT%TH:%TM %p\n' 2>/dev/null | sort -rn | head -20
nproc; uptime
tail -3 /home/thsxw/dense_s0pre118_20261213/checks.log | cut -c1-300
