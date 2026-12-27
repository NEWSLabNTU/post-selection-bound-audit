nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=$HOME/cl829_mtr_scoring/site_20261225
date -Is
grep -v "^PROGRESS" $W/full_s07.log | tail -n 9 | cut -c1-200
echo "07 FAIL lines: $(grep -c '^FAIL' $W/full_s07.log)  trace: $(grep -c Traceback $W/full_s07.log)"
cat $W/restore_chain.log
tail -n 6 $W/chain/chain.log | cut -c1-300
for p in $(pgrep -u thsxw -f "mtr_apply.py|check_dev_chain.py|join_mtr.py"); do echo "$p $(ionice -p $p) $(ps -o etimes=,time= -p $p) $(awk '/^read_bytes/{printf "%.0f GB", $2/1e9}' /proc/$p/io) $(tr '\0' ' ' < /proc/$p/cmdline | sed 's/.*bin.python3.10//' | cut -c1-170)"; done
iostat -dxm 15 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "wait ms", $6, "util", $NF}'
echo C39_END
