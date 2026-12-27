# Rehearsal of the third version of the start scripts (dispatch CL1164): the second chain again, and the cases of P-3 to P-7.
# call_formal.sh, make_release.py and shared_log.py (formal) are not run here.  One GPU child at a time; GPU 0 is read before each.
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s05; V=$W/v4; R=$D/reh
CFG=$W/cfg_v4/config_real.json; CFGSHA=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
REG=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json; REGSHA=6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
umask 077
P="/usr/bin/python3 -I -S -B"
say() { echo "$(date -Iseconds) $*"; }
stop() { say "CHAIN STOP: $*"; touch $D/CHAIN_DONE; exit 1; }
room() { local f; f=$(/usr/bin/nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); say "gpu0 free_mib=$f"; [[ $f =~ ^[0-9]+$ ]] && [ "$f" -ge 8192 ] || stop "card"; }
py() { ( . $V/env.sh && cd $V && ionice -c2 -n7 nice -n 19 python -B "$@" ); }
ended() { local i; for i in $(seq 1 "$2"); do { [ -e "$1/COMPLETE" ] || [ -e "$1/EVIDENCE_INCOMPLETE" ]; } && break; sleep 2; done; sleep 3; echo "marks in $(basename "$(dirname "$(dirname "$1")")"): $(cd "$1" && ls | grep -E '^(COMPLETE|EVIDENCE_INCOMPLETE)$' | tr '\n' ' ')"; }
folder() { ls -d $D/$1/formal_launch/2*; }
look() { ( cd "$1" && find . -path './again_*' -prune -o -type f -printf '%P %m %s %T@\n' | LC_ALL=C sort; find . -path './again_*' -prune -o -type f -exec sha256sum {} + | LC_ALL=C sort ) | sha256sum | cut -c1-64; }
formal() { say "names that begin with formal in the work folder (none may be there): [$(ls $W | grep '^formal' | tr '\n' ' ')]"; }

formal
say "== unit cases of the gate"; bash $D/t_gate.sh $D/t_gate
mkdir $R
say "== P-8 release"
NOTE=$D/NOT_A_RULING.txt; CS=$(sha256sum $D/config_reh.json | cut -c1-64); LS=$(cat $D/REH_LINE_SHA.txt)
echo another > $R/ANOTHER_NOTE.txt
$P $D/make_release_unfilled.py $NOTE $LS $CS $REG $REGSHA; echo "digest not filled in rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG; echo "four arguments rc=$?"
$P $D/make_release_rehearsal.py $R/ANOTHER_NOTE.txt $LS $CS $REG $REGSHA; echo "signature digest differs rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CFGSHA $REG $REGSHA; echo "config digest differs rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $CFGSHA; echo "registered digest differs rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $REGSHA; echo "release rc=$?"
$P $D/make_release_rehearsal.py $NOTE $LS $CS $REG $REGSHA; echo "second release rc=$?"
REL=$R/formal_release/RELEASE.json; QS=$(sha256sum $REL | cut -c1-64)
py $D/verify_release.py $V $REL $QS $CS $R/formal/root $LS; echo "verify rc=$?"
py $D/verify_release.py $V $REL $QS $CS $R/formal/root $QS; echo "verify with another line rc=$?"
py $D/check_release.py $V $REL $QS $CS $R/formal/root $LS $R/check_release

say "== refusals"
bash $D/call_rehearsal.sh $REL $QS; echo "two arguments rc=$?"
bash $D/call_rehearsal.sh $REL $LS $LS; echo "release digest differs rc=$?"
bash $D/call_t_env_fails.sh $REL $QS $LS; echo "environment script fails rc=$?"
bash $D/call_t_env_absent.sh $REL $QS $LS; echo "environment script absent rc=$?"
bash $D/call_t_common.sh $REL $QS $LS; echo "common file differs rc=$?"
ls -d $R/formal $D/t_env_fails/formal $D/t_env_absent/formal 2>&1

say "== not started: the report, before the rehearsal"
$P $D/wmo_evidence.py notstarted $R/formal standin $LS $D/NOT_STARTED_reh.json; echo "not started, nothing there rc=$?"

say "== quick exit of the label process"
bash $D/call_t_config.sh $REL $QS $LS; echo "quick exit rc=$?"
E=$(folder t_config); ended "$E" 60
echo "quick exit: $(cat $E/EXIT) | $(grep label_openings $E/POST_EXIT.json) | $(tail -1 $E/EVIDENCE_CHECK.txt)"

say "== P-6 the way inside"; bash $D/t_p6.sh $REL $QS $LS "$E"

say "== P-7 the evidence program fails on the way"
bash $D/call_t_evfail.sh $REL $QS $LS; echo "start with a failing evidence program rc=$?"
E=$(folder t_evfail); ended "$E" 60; cat $E/EVIDENCE_INCOMPLETE; tail -1 $E/EVIDENCE_CHECK.txt; ls $E | tr '\n' ' '; echo
b=$(look $E); $P $D/wmo_evidence.py again $E $D/t_evfail/formal; echo "later reading rc=$?"; a=$(look $E)
echo "first evidence after the later reading | expected $b | observed $a | $([ "$a" = "$b" ] && echo OK || echo DIFFERENT)"
ls $E/again_* | tr '\n' ' '; echo; echo "marks of the first evidence now: $(ls $E | grep -E '^(COMPLETE|EVIDENCE_INCOMPLETE)$' | tr '\n' ' ')"

say "== P-5 a terminal that blocks and is then closed, a program that writes 2 MB of errors: third version, then second"
bash $D/call_t_block_r3.sh $REL $QS $LS > $D/block_r3.txt 2>&1; echo "start r3 rc=$?"
bash $D/call_t_block_r2.sh $REL $QS $LS > $D/block_r2.txt 2>&1; echo "start r2 rc=$?"
for x in r3 r2; do for i in $(seq 1 60); do grep -q 'session ended' $D/t_block_$x/formal_host.log && break; sleep 2; done
  E=$(folder t_block_$x); echo "block $x EXIT $(cat $E/EXIT)"; sed "s/^/block $x host /" $D/t_block_$x/formal_host.log; echo "block $x stderr bytes $(stat -c %s $E/stderr.log) stdout bytes $(stat -c %s $E/stdout.log)"; done

room; say "== stops before the opening, made-up failures"
bash $D/call_t_stop.sh $REL $QS $LS; echo "stop at inputs, start rc=$?"
E=$(folder t_stop); ended "$E" 120; echo "stop at inputs: $(cat $E/EXIT) | $(grep label_openings $E/POST_EXIT.json) | $(tail -1 $E/EVIDENCE_CHECK.txt)"
bash $D/call_t_stop2.sh $REL $QS $LS; echo "stop after the reservation, start rc=$?"
E=$(folder t_stop2); ended "$E" 300; echo "stop after the reservation: $(cat $E/EXIT) | $(grep label_openings $E/POST_EXIT.json) | $(tail -1 $E/EVIDENCE_CHECK.txt)"

room; say "== rehearsal, synthetic labels, real tmux"
bash $D/call_rehearsal.sh $REL $QS $LS; echo "start rc=$?"
bash $D/call_rehearsal.sh $REL $QS $LS; echo "second start rc=$?"
EV=$(folder reh); echo "evidence folders: $EV"
$P $D/wmo_evidence.py again "$EV" $R/formal; echo "later reading while it runs rc=$?"
$P $D/wmo_evidence.py notstarted $R/formal standin $LS $D/NOT_STARTED_while.json; echo "not started, while it runs rc=$?"
tmux send-keys -t "=wmo_reh_formal:" C-z C-c 'C-\' C-s; echo "keys sent to the terminal rc=$?"; sleep 5
echo "label process after the keys: $(ps -o pid=,stat=,tty=,sid= -p "$(cat $EV/PID)")"
ended "$EV" 1800
cat "$EV/EXIT" "$EV/EVIDENCE_CHECK.txt" "$EV/POST_EXIT.json"
$P $D/wmo_evidence.py notstarted $R/formal standin $LS $D/NOT_STARTED_after.json; echo "not started, after the run rc=$?"

room; say "== P-5 rehearsal, synthetic labels, the terminal blocks after 15 s and is closed after 75 s"
bash $D/call_t_term.sh $REL $QS $LS; echo "start rc=$?"
E=$(folder t_term); ended "$E" 1800; sleep 3; cat $D/t_term/formal_host.log $E/EXIT; echo "$(grep label_openings $E/POST_EXIT.json) | $(tail -1 $E/EVIDENCE_CHECK.txt)"

say "== evidence cases"; bash $D/t_evidence.sh "$EV" $D/t_evidence
say "== P-4 exit report cases"; $P $D/t_post.py $D $D/t_post; echo "t_post rc=$?"
say "== not started cases"; bash $D/t_notstarted.sh $LS
say "== numbers against the second version's rehearsal"; $P $D/compare_numbers.py $W/cl1135/s02/reh/formal/root $R/formal/root $D/t_term/formal/root; echo "numbers rc=$?"
formal
say "chain end"; touch $D/CHAIN_DONE
