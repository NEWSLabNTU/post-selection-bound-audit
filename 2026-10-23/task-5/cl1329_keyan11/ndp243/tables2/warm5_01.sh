# 243, research 11: a read-ahead beside my own running table readings (6f176f41, section 2). Reads the zero-amplitude files of the access block from start to end, one at a time, at most 14 shards ahead, so that the readings find them in memory. Changes no tool and no result; writes one log in my own folder.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
cd "$D"
date -Is
test ! -e warm.sh || { echo "REFUSED: already there"; exit 2; }
cat > warm.sh <<'WARM'
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
cd $D
say() { echo "$(date -Is) $*" >> warm.log; }
for s in 20261008 20261006 20261007; do
  until [ -e ledger_$s.log ]; do grep -q CHAIN_END chain.log && exit; sleep 3; done
  say "seed $s starts"
  i=0
  for f in $(ls $J/done | grep "^N1_${s}_s" | sort); do
    n=${f##*_}; i=$((i + 1))
    while [ $(grep -c SHARD ledger_$s.log) -lt $((i - 14)) ]; do grep -q "LEDGER $s rc" chain.log && break 2; sleep 1; done
    for p in N1 N2; do
      [ -e $J/done/${p}_${s}_$n ] || continue
      [ $p = N2 ] && [ $s != 20261006 ] && continue
      r=$(cut -d' ' -f2 $J/done/${p}_${s}_$n)
      nice -n 10 ionice -c 2 -n 7 cat $J/runs/$r/${p}_0.sqlite > /dev/null
    done
    say "$s $n read ahead, shards done $(grep -c SHARD ledger_$s.log)"
  done
done
say WARM_END
WARM
tmux -S "$D/tmux" new-session -d -s k11_warm -c "$D" "bash $D/warm.sh"
sleep 45
tail -3 warm.log; tail -2 ledger_20261008.log; tail -1 chain.log
date -Is
