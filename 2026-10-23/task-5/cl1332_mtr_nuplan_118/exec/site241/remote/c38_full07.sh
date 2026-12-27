nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=$HOME/cl829_mtr_scoring/site_20261225
date -Is
grep -v "^PROGRESS" $W/full_s07.log | tail -n 14 | cut -c1-900
echo "FAIL lines: $(grep -c '^FAIL' $W/full_s07.log)  trace: $(grep -c Traceback $W/full_s07.log)"
tail -n 3 $W/restore_chain.log
P=$(pgrep -u thsxw -f "n6_site.py" | head -1); ps -o pid,etimes,time,stat,rss -p $P; awk '/^read_bytes/{printf "n6 read %.1f GB\n", $2/1e9}' /proc/$P/io
for p in $(pgrep -u thsxw -f "mtr_apply.py|rehearse_mtr.py"); do echo "$p $(ionice -p $p) $(ps -o time= -p $p) $(awk '/^read_bytes/{printf "%.0f GB", $2/1e9}' /proc/$p/io)"; done
tail -n 3 $W/chain/chain.log | cut -c1-300
echo C38_END
cut -c1-420 $W/n6/n6.log | tail -n 14; echo C38B_END
