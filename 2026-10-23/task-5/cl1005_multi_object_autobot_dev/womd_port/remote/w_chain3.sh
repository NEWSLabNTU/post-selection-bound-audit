set -u
W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v3
date -Iseconds
[ "$(sha256sum $V/deploy.tar | cut -c1-64)" = f8dea32c064855f6c2f21f978fafa5f8a708d855cd11dda8e9bc5d80517ad99a ] || { echo "STOP: tar digest"; exit 4; }
for f in $(tar -tf $V/deploy.tar); do [ "$(tar -xOf $V/deploy.tar $f | sha256sum | cut -c1-64)" = "$(sha256sum $V/$f | cut -c1-64)" ] || { echo "STOP: $f differs from the tar"; exit 4; }; done
for d in free_v3 cfg_free_v3 cfg_v3 rehearsal_v3; do test -e $W/$d && { echo "STOP: $d exists"; exit 3; }; done
cat > $W/chain_v3.sh <<RUN
. $V/env.sh
cd $V
say() { echo "\$(date -Iseconds) \$*"; }
card() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "    card: pid=\$p mem=\$m \$(ps -o user=,args= -p \$p 2>/dev/null | cut -c1-90)"; done; }
hold() { # read-only wait: < 8 GiB free, or another user's latency measurement on the card; at most 2 h, then go on when memory allows
  i=0
  while :; do
    F=\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
    L=\$(for p in \$(nvidia-smi --query-compute-apps=pid --format=csv,noheader -i 0); do ps -o args= -p \$p; done | grep -c lat_measure)
    [ "\$F" -ge 8192 ] && { [ "\$L" = 0 ] || [ \$i -ge 240 ]; } && break
    i=\$((i+1)); sleep 30
  done
  say "card free_mib=\$F latency_jobs=\$L waited_rounds=\$i"; card
}
low="ionice -c2 -n7 nice -n 19"
say chain start; hold
\$low python -B wmo_build_config.py $W/cfg_free_v3 || { say STOP config_free; exit 4; }
\$low python -B wmo_free.py --config $W/cfg_free_v3/config_free.json --config-sha \$(sha256sum $W/cfg_free_v3/config_free.json | cut -c1-64) --out $W/free_v3; rc=\$?; say free rc=\$rc; card
[ \$rc = 0 ] || { say STOP free; exit 4; }
\$low python -B wmo_build_config.py $W/cfg_v3 $W/free_v3 || { say STOP config; exit 4; }
hold
\$low python -B rehearse/rehearse.py $W/cfg_v3 $W/rehearsal_v3 full child; say rehearse_full_child rc=\$?; card
( \$low python -B rehearse/recompute.py $W/cfg_v3/config_standin.json $W/rehearsal_v3/full/root $W/rehearsal_v3/RECOMPUTE_20261007.json 20261007 50 > $W/recompute_v3.log 2>&1; say recompute rc=\$? ) &
\$low python -B rehearse/rehearse.py $W/cfg_v3 $W/rehearsal_v3 fallback child_dead label_fails log release; say rehearse_rest rc=\$?
wait; say chain done; card
RUN
nohup setsid bash $W/chain_v3.sh > $W/chain_v3.log 2>&1 < /dev/null &
sleep 5; echo "chain pid $!"; cat $W/chain_v3.log; sha256sum $W/chain_v3.sh
echo === end
