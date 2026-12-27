# order: preflight b, then the launcher's refusals, then the launcher's rehearsal (synthetic labels).  One GPU child at a time.
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135; V=$W/v4; R=$D/reh
REGSHA=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
CFGREAL=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
umask 077
say() { echo "$(date -Iseconds) $*"; }
F=$(/usr/bin/nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); say "gpu0 free_mib=$F"
[ "$F" -ge 8192 ] || { say "STOP card"; exit 3; }
( . $V/env.sh; cd $V; ionice -c2 -n7 nice -n 19 python -B $D/preflight_b.py $V $W/cfg_v4/config_real.json $CFGREAL $REGSHA $D/pre_b > $D/pre_b.log 2>&1 ); say "preflight_b rc=$?"
tail -3 $D/pre_b.log | cut -c1-400
say "== refusals, formal bytes (nothing can start: no release exists)"
for a in "" "x" "$W/none.json $CFGREAL" "$W/none.json $CFGREAL $CFGREAL x" "$W/none.json short $CFGREAL" "$W/none.json $CFGREAL $CFGREAL"; do echo "args: [$a]"; bash $D/launch_formal.sh $a; echo "rc=$?"; done
mkdir $R; echo "rehearsal with synthetic labels: this is not a ruling and releases nothing" > $R/NOT_A_RULING.txt
RS=$(sha256sum $R/NOT_A_RULING.txt | cut -c1-64); CS=$(sha256sum $D/config_reh.json | cut -c1-64); LS=$(echo -n "rehearsal start line" | sha256sum | cut -c1-64)
say "== release maker, formal bytes, refusals"
P="/usr/bin/python3 -I -B"
$P $D/make_release.py $R/NOT_A_RULING.txt $RS $LS; echo "rc=$?"
$P $D/make_release.py $R/NOT_A_RULING.txt $LS $LS $CFGREAL; echo "rc=$?"
$P $D/make_release.py $R/NOT_A_RULING.txt $RS $LS $CS; echo "rc=$?"
ls -d $W/formal_release $W/formal $W/formal_launch 2>&1
say "== release maker, rehearsal"
$P $D/make_release_rehearsal.py $R/NOT_A_RULING.txt $RS $LS $CS; echo "rc=$?"
$P $D/make_release_rehearsal.py $R/NOT_A_RULING.txt $RS $LS $CS; echo "second rc=$?"
REL=$R/formal_release/RELEASE.json; QS=$(sha256sum $REL | cut -c1-64)
( . $V/env.sh; cd $V; nice -n 19 python -B $D/check_release.py $V $REL $QS $CS $R/formal/root $LS $R/check_release ); echo "rc=$?"
say "== launcher, rehearsal bytes, refusals"
bash $D/launch_rehearsal.sh $REL $QS; echo "two arguments rc=$?"
bash $D/launch_rehearsal.sh $REL $LS $LS; echo "wrong digest rc=$?"
bash $D/launch_rehearsal_high_gate.sh $REL $QS $LS; echo "high gate rc=$?"
ls $R
say "== launcher, rehearsal, start"
bash $D/launch_rehearsal.sh $REL $QS $LS; echo "start rc=$?"
bash $D/launch_rehearsal.sh $REL $QS $LS; echo "second start rc=$?"
for i in $(seq 1 360); do [ -e $R/formal_launch/COMPLETE ] && break; sleep 10; done
say "== after"; cat $R/formal_launch/AFTER.txt $R/formal_launch/FILES.txt $R/formal_launch/END_FACTS.json; head -8 $R/formal_launch/DURING.txt; grep -c gpu0 $R/formal_launch/DURING.txt
say "chain end"; touch $D/CHAIN_DONE
