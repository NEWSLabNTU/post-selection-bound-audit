nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W0=/home/thsxw/cl829_mtr_scoring; W=$W0/site_20261225
for s in 06 07; do echo "== $s"; find $W0/rehearsal_s$s/r3_full -newermt "-90 min" -printf '%TT %s %p\n' 2>/dev/null | sort | tail -6 | cut -c1-200; done
ps -o pid,ppid,etimes,time,rss,stat,args -u thsxw --sort=start_time | grep "scoring_entries\|rehearse_mtr\|mtr_apply\|join_mtr\|packing" | grep -v grep | cut -c1-260 | tail -12
for p in $(pgrep -u thsxw -f "rehearse_mtr.py|scoring_entries.py"); do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes/{printf "%.1f GB read", $2/1e9}' /proc/$p/io) $(awk '/^write_bytes/{printf "%.2f GB written", $2/1e9}' /proc/$p/io)"; done
sleep 20
echo "== after 20 s"
for p in $(pgrep -u thsxw -f "rehearse_mtr.py|scoring_entries.py"); do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes/{printf "%.1f GB read", $2/1e9}' /proc/$p/io)"; done
iostat -dx 2>/dev/null | head -20 | cut -c1-200
echo C17_END
