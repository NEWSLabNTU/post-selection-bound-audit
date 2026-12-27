nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
cat $W/chain/chain.log | cut -c1-200
iostat -dxm 15 2 | awk '/^sdb/{n++} n==2 && /^sdb/{print "sdb read MB/s", $3, "wait ms", $6, "util", $NF}'
for p in $(pgrep -u thsxw -f "scoring_entries.py|mtr_apply.py"); do [ "$(ps -o stat= -p $p | cut -c1)" ] && echo "$p $(awk '/^read_bytes/{printf "%.0f MB", $2/1e6}' /proc/$p/io) $(ps -o etimes=,time= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline | grep -o 'normal\|good_five\|swapped_handoff' | head -1)"; done
echo C26_END
