nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, READ-ONLY, research 11: results of my own four-window check. Counts and differences only.
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
date -Is
cat $D/chain.log
for s in s18 s17; do [ -f $D/$s.log ] || continue
  echo "#### $s"; grep -E 'JOB_START|INPUTS_OK|PASS_RC|CHECK4|COMPARE|ORIGINAL|JOB_END|WAIT|STOP|LIMIT|AGAIN|RAN_OUT' $D/$s.log | sed 's/| STRICT_BEFORE.*STRICT_AFTER/| STRICT_AFTER/' | cut -c1-900
  grep PASS_START $D/$s.log | cut -c1-150
  echo "#### $s compare"; cat $D/$s/compare.txt 2>/dev/null
done
echo "#### tables"; grep -vE '^  |^CHOICE' $D/tables.log | cut -c1-900
date -Is
