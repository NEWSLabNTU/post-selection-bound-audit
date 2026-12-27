# Order: choice of scenes, preflight b r3 (four interpreters), unit cases, release, refusals, rehearsal, evidence cases.
# call_formal.sh and make_release.py (formal) are not run here.  One GPU child at a time; GPU 0 is read before each.
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s01; V=$W/v4; R=$D/reh
CFG=$W/cfg_v4/config_real.json; CFGSHA=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
REG=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json; REGSHA=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
umask 077
say() { echo "$(date -Iseconds) $*"; }
stop() { say "CHAIN STOP: $*"; touch $D/CHAIN_DONE; exit 1; }
room() { local f; f=$(/usr/bin/nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); say "gpu0 free_mib=$f"; [[ $f =~ ^[0-9]+$ ]] && [ "$f" -ge 8192 ] || stop "card"; }
py() { ( . $V/env.sh && cd $V && ionice -c2 -n7 nice -n 19 python -B "$@" ); }
say "== digests of what is deployed"
sha256sum $V/env.sh /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/{provider,arms,seed_main,environment,preflight}.py
say "== choice of training scenes"
py $D/select_training_scenes.py $V $CFG $D/SELECTED.json > $D/select.log 2>&1; rc=$?; say "select rc=$rc"; cat $D/select.log
[ $rc -eq 0 ] || stop "select"
SS=$(sha256sum $D/SELECTED.json | cut -c1-64)
for c in positive neg_load neg_mask neg_guard; do
  room
  py $D/preflight_b_r3.py $c $V $CFG $CFGSHA $REGSHA $D/SELECTED.json $SS $D/pre_$c > $D/pre_$c.log 2>&1; rc=$?
  say "preflight_b_r3 $c rc=$rc: $(tail -1 $D/pre_$c.log | cut -c1-200)"
  [ $rc -eq 0 ] || stop "preflight $c"
done
say "== P-5, P-7 unit cases"; bash $D/t_gate.sh $D/t_gate
mkdir $R
say "== P-8 release"
NOTE=$D/NOT_A_RULING.txt; CS=$(sha256sum $D/config_reh.json | cut -c1-64); LS=$(cat $D/REH_LINE_SHA.txt)
echo another > $R/ANOTHER_NOTE.txt
P="/usr/bin/python3 -I -S -B"
$P $D/make_release_unfilled.py $NOTE $LS $CS $REG $REGSHA; echo "digest not filled in rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG; echo "four arguments rc=$?"
$P $D/make_release_rehearsal.py $R/ANOTHER_NOTE.txt $LS $CS $REG $REGSHA; echo "signature digest differs rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CFGSHA $REG $REGSHA; echo "config digest differs rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $CFGSHA; echo "registered digest differs rc=$?"
ls $R
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $REGSHA; echo "release rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $REGSHA; echo "second release rc=$?"
REL=$R/formal_release/RELEASE.json; QS=$(sha256sum $REL | cut -c1-64)
py $D/verify_release.py $V $REL $QS $CS $R/formal/root $LS; echo "verify rc=$?"
py $D/verify_release.py $V $REL $QS $CS $R/formal/root $QS; echo "verify with another line rc=$?"
py $D/check_release.py $V $REL $QS $CS $R/formal/root $LS $R/check_release
say "== P-4 refusals"
bash $D/call_rehearsal.sh $REL $QS; echo "two arguments rc=$?"
bash $D/call_rehearsal.sh $REL $LS $LS; echo "release digest differs rc=$?"
bash $D/call_t_env_fails.sh $REL $QS $LS; echo "environment script fails rc=$?"
bash $D/call_t_env_absent.sh $REL $QS $LS; echo "environment script absent rc=$?"
bash $D/call_t_common.sh $REL $QS $LS; echo "common file differs rc=$?"
ls -d $R/formal $D/t_env_fails/formal $D/t_env_absent/formal 2>&1
say "== quick exit of the label process"
bash $D/call_t_config.sh $REL $QS $LS; echo "quick exit rc=$?"
for i in $(seq 1 60); do [ -e $(ls -d $D/t_config/formal_launch/2*)/COMPLETE ] && break; sleep 2; done
cat $D/t_config/formal_launch/2*/{EXIT,POST_EXIT.json}
room
say "== rehearsal, synthetic labels"
bash $D/call_rehearsal.sh $REL $QS $LS; echo "start rc=$?"
bash $D/call_rehearsal.sh $REL $QS $LS; echo "second start rc=$?"
EV=$(ls -d $R/formal_launch/2*); echo "evidence folders: $EV"
for i in $(seq 1 360); do [ -e "$EV/COMPLETE" ] && break; sleep 10; done
cat "$EV/EXIT" "$EV/EVIDENCE_CHECK.txt" "$EV/POST_EXIT.json"
say "== P-6, P-7 evidence cases"; bash $D/t_evidence.sh "$EV" $D/t_evidence
say "formal folders (must be absent)"; ls -d $W/formal $W/formal_launch $W/formal_release 2>&1
say "chain end"; touch $D/CHAIN_DONE
