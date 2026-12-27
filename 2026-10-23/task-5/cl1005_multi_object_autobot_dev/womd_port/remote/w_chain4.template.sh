set -u
date -Iseconds; uptime; nproc; free -g | sed -n 2p
W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v4; D=$W/debug4
for d in $V $D $W/cfg_free_v4 $W/free_v4 $W/cfg_v4 $W/rehearsal_v4 $W/chain_v4.sh; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
mkdir -p $V $D && cd $V && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar && cp $W/v1/env.sh $V/env.sh
. $V/env.sh
nice -n 19 python -B -m unittest tests.test_wmo > $D/unittest.txt 2>&1; URC=$?; tail -12 $D/unittest.txt
[ $URC = 0 ] || { echo "STOP: unit tests"; exit 4; }
nice -n 19 python -B rehearse/debug_cfg.py $D 40 || { echo "STOP: debug config"; exit 4; }
SHA=$(sha256sum $D/config_debug.json | cut -c1-64)
cat > $D/run.sh <<RUN
. $V/env.sh
cd $V
date -Iseconds
ionice -c2 -n7 nice -n 19 python -B wmo_label.py --config $D/config_debug.json --config-sha $SHA --mode standin --root $D/root; echo "debug rc=\$?"
date -Iseconds
RUN
cat > $W/chain_v4.sh <<RUN
. $V/env.sh
cd $V
say() { echo "\$(date -Iseconds) \$*"; }
card() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "    card: pid=\$p mem=\$m \$(ps -o user=,args= -p \$p 2>/dev/null | cut -c1-90)"; done; }
hold() { # read-only wait: only while < 8 GiB is free on the card (owner 2026-12-12 17:36; supplement CL1020-33 section 2)
  i=0
  while :; do
    F=\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
    [ "\$F" -ge 8192 ] && break
    i=\$((i+1)); sleep 30
  done
  say "card free_mib=\$F waited_rounds=\$i"; card
}
low="ionice -c2 -n7 nice -n 19"
( while [ ! -e $W/chain_v4.stop ]; do nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i 0 | while IFS=, read p m; do u=\$(ps -o user= -p \$p 2>/dev/null); [ "\$u" = thsxw ] && echo "\$(date -Iseconds) \$p \$m"; done; sleep 10; done ) > $W/chain_v4.mem 2>/dev/null &
fin() { touch $W/chain_v4.stop; say "\$1"; card; exit \$2; }
say chain start; hold
\$low python -B wmo_build_config.py $W/cfg_free_v4 || fin "STOP config_free" 4
C=$W/cfg_free_v4/config_free.json; S=\$(sha256sum \$C | cut -c1-64)
P=""
for s in 20261006 20261007 20261008; do \$low python -B wmo_free.py --config \$C --config-sha \$S --out $W/free_v4 --seed \$s > $W/free_v4_\$s.log 2>&1 & P="\$P \$!"; done
for p in \$P; do wait \$p; say "free part rc=\$?"; done
card
\$low python -B wmo_free.py --config \$C --config-sha \$S --out $W/free_v4 --merge; rc=\$?; say free rc=\$rc
[ \$rc = 0 ] || fin "STOP free" 4
P=""
for k in slot candidate scene; do \$low python -B wmo_free.py --config \$C --config-sha \$S --out $W/free_v4_mustfail --seed 20261008 --miswire \$k --stride 100 > $W/free_v4_miswire_\$k.log 2>&1 & P="\$P \$!"; done
for p in \$P; do wait \$p; say "miswire detected rc=\$?"; done
\$low python -B wmo_build_config.py $W/cfg_v4 $W/free_v4 || fin "STOP config" 4
hold
( \$low python -B rehearse/batch_effect.py $W/cfg_v4/config_standin.json $W/BATCH_EFFECT_v4.json > $W/batch_effect_v4.log 2>&1; say "batch_effect rc=\$?" ) & PB=\$!
\$low python -B rehearse/rehearse.py $W/cfg_v4 $W/rehearsal_v4 full child; say "rehearse_full_child rc=\$?"; card
( \$low python -B rehearse/recompute.py $W/cfg_v4/config_standin.json $W/rehearsal_v4/full/root $W/rehearsal_v4/RECOMPUTE_20261007.json 20261007 50 > $W/recompute_v4.log 2>&1; say "recompute rc=\$?" ) & PR=\$!
\$low python -B rehearse/rehearse.py $W/cfg_v4 $W/rehearsal_v4 k1 fallback child_dead label_fails log release; say "rehearse_rest rc=\$?"
wait \$PB \$PR
fin "chain done" 0
RUN
bash -n $W/chain_v4.sh || { echo "STOP: chain syntax"; exit 4; }
nohup setsid bash $D/run.sh > $D/run.log 2>&1 < /dev/null &
nohup setsid bash $W/chain_v4.sh > $W/chain_v4.log 2>&1 < /dev/null &
sleep 60; echo "== debug"; tail -5 $D/run.log | cut -c1-300; echo "== chain"; cat $W/chain_v4.log; tail -n 3 $W/free_v4_2*.log | cut -c1-300; sha256sum $W/chain_v4.sh
echo "=== state end"
