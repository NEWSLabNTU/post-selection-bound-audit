nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
P=$(pgrep -u thsxw -f "n6_site.py" | head -1); ps -o pid,etimes,time,stat,rss -p $P; awk '/^r/{print}' /proc/$P/io; ls -la /proc/$P/fd | tail -n 4 | cut -c40-220; cat /proc/$P/wchan; echo
ls $W/n6/world $W/n6/world/ledgers 2>/dev/null | tr '\n' ' '; echo
for f in $W/n6/world/ledgers/*; do echo "$(basename $f) $(ls $f/w | wc -l) $(ls $f/index 2>/dev/null | tr '\n' ' ')"; done
cut -c1-300 $W/n6/n6.log
iostat -dxm 8 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "write", $9, "wait ms", $6, "util", $NF}'
for p in $(pgrep -u thsxw -f "scoring_entries.py|mtr_apply.py|rehearse_mtr.py"); do echo "$p $(ionice -p $p) $(awk '/^read_bytes/{printf "%.0f MB", $2/1e6}' /proc/$p/io)"; done
echo C33_END
