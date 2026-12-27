. /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4
say() { echo "$(date -Iseconds) $*"; }
card() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "    card: pid=$p mem=$m $(ps -o user=,args= -p $p 2>/dev/null | cut -c1-90)"; done; }
hold() { # read-only wait: only while < 8 GiB is free on the card (owner 2026-12-12 17:36; supplement CL1020-33 section 2)
  i=0
  while :; do
    F=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
    [ "$F" -ge 8192 ] && break
    i=$((i+1)); sleep 30
  done
  say "card free_mib=$F waited_rounds=$i"; card
}
low="ionice -c2 -n7 nice -n 19"
( while [ ! -e /home/thsxw/cl131/cl1005_multiobj/womd/chain_v4.stop ]; do nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i 0 | while IFS=, read p m; do u=$(ps -o user= -p $p 2>/dev/null); [ "$u" = thsxw ] && echo "$(date -Iseconds) $p $m"; done; sleep 10; done ) > /home/thsxw/cl131/cl1005_multiobj/womd/chain_v4.mem 2>/dev/null &
fin() { touch /home/thsxw/cl131/cl1005_multiobj/womd/chain_v4.stop; say "$1"; card; exit $2; }
say chain start; hold
$low python -B wmo_build_config.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_free_v4 || fin "STOP config_free" 4
C=/home/thsxw/cl131/cl1005_multiobj/womd/cfg_free_v4/config_free.json; S=$(sha256sum $C | cut -c1-64)
P=""
for s in 20261006 20261007 20261008; do $low python -B wmo_free.py --config $C --config-sha $S --out /home/thsxw/cl131/cl1005_multiobj/womd/free_v4 --seed $s > /home/thsxw/cl131/cl1005_multiobj/womd/free_v4_$s.log 2>&1 & P="$P $!"; done
for p in $P; do wait $p; say "free part rc=$?"; done
card
$low python -B wmo_free.py --config $C --config-sha $S --out /home/thsxw/cl131/cl1005_multiobj/womd/free_v4 --merge; rc=$?; say free rc=$rc
[ $rc = 0 ] || fin "STOP free" 4
P=""
for k in slot candidate scene; do $low python -B wmo_free.py --config $C --config-sha $S --out /home/thsxw/cl131/cl1005_multiobj/womd/free_v4_mustfail --seed 20261008 --miswire $k --stride 100 > /home/thsxw/cl131/cl1005_multiobj/womd/free_v4_miswire_$k.log 2>&1 & P="$P $!"; done
for p in $P; do wait $p; say "miswire detected rc=$?"; done
$low python -B wmo_build_config.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4 /home/thsxw/cl131/cl1005_multiobj/womd/free_v4 || fin "STOP config" 4
hold
( $low python -B rehearse/batch_effect.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_standin.json /home/thsxw/cl131/cl1005_multiobj/womd/BATCH_EFFECT_v4.json > /home/thsxw/cl131/cl1005_multiobj/womd/batch_effect_v4.log 2>&1; say "batch_effect rc=$?" ) & PB=$!
$low python -B rehearse/rehearse.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4 /home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4 full child; say "rehearse_full_child rc=$?"; card
( $low python -B rehearse/recompute.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_standin.json /home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4/full/root /home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4/RECOMPUTE_20261007.json 20261007 50 > /home/thsxw/cl131/cl1005_multiobj/womd/recompute_v4.log 2>&1; say "recompute rc=$?" ) & PR=$!
$low python -B rehearse/rehearse.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4 /home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4 k1 fallback child_dead label_fails log release; say "rehearse_rest rc=$?"
wait $PB $PR
fin "chain done" 0
