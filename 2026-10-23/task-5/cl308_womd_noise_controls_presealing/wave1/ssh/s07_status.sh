nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 status: read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
date -Ins; cat /proc/loadavg
tail -n 4 "$S/stages.log"
tail -n 1 "$S/monitor.jsonl" | cut -c1-500
grep -v "^\[" "$T/work/logs/k.log" | tail -n 5; grep "K " "$T/work/logs/k.log" | tail -n 25 | cut -c1-200
ls "$S"; du -sb "$T/work/ktest" 2>/dev/null
ps -o pid,ni,etimes,pcpu,rss,args -u thsxw --no-headers | grep -E "cl308|bwrap" | grep -v grep | cut -c1-160
echo === end
