# 243, READ-ONLY, research 11: progress of my table readings and of the read-ahead beside them
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
cd $D; date -Is; cat /proc/loadavg
grep -E 'READ_AHEAD|LEDGER|CHAIN|ALLOW' chain.log
for s in 20261008 20261006 20261007; do [ -e ledger_$s.log ] && echo "seed $s: $(grep -c SHARD ledger_$s.log) shards, last: $(tail -1 ledger_$s.log | cut -c1-200)"; done
tail -2 warm.log; ls out | tr '\n' ' '; echo
