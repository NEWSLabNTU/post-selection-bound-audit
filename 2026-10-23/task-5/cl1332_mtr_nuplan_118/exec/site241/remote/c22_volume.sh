nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W0=$HOME/cl829_mtr_scoring; W=$W0/site_20261225
du -sh $W0/ledgers_20261225/* 2>/dev/null
tail -n 4 $W/full_s06.log | cut -c1-300; echo; tail -n 4 $W/full_s07.log | cut -c1-300; echo
grep -h "COST" $W/full_s06.log $W/full_s07.log | cut -c1-200
ls -lt --time-style=+%T $W0/rehearsal_s06/r3_full | head -6 | cut -c20-120; ls -lt --time-style=+%T $W0/rehearsal_s06/r3_full/normal* 2>/dev/null | head | cut -c20-120
for p in $(pgrep -u thsxw -f "scoring_entries.py|mtr_apply.py|rehearse_mtr.py"); do a[$p]=$(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null); done
sleep 20
for p in "${!a[@]}"; do n=$(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null); rc=$(awk '/^rchar/{print $2}' /proc/$p/io 2>/dev/null); [ -n "$n" ] && echo "$p read $((n/1000000)) MB rchar $((rc/1000000)) MB now $(( (n-${a[$p]})/20000000 )) MB/s $(tr '\0' ' ' < /proc/$p/cmdline | grep -o 'normal\|refuse_[a-z0-9_]*\|good_five\|swapped_handoff\|r3_full' | head -1) state $(awk '/^State/{print $2}' /proc/$p/status) etimes $(ps -o etimes= -p $p)"; done | sort -k9
echo C22_END
