# First part: the first start line.  R-1, R-2, R-3 on starts that open nothing.  usage: chain_a.sh L1
. /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/lib_s06.sh; L1=$1
formal
say "== unit cases of the gate"; bash $D/t_gate.sh $D/t_gate
mkdir $R || stop "folder"
$P $D/make_release_rehearsal.py $NOTE $L1 $CS $REG $REGSHA; echo "release rc=$?"
REL=$R/formal_release/RELEASE.json; QS=$(sha256sum $REL | cut -c1-64); A=($REL $QS $L1)

say "== R-1 the report first, then a start with the same start line"
o=$(bash $D/call_reh_low.sh "${A[@]}"); r=$?; has "refused at the card gate, before any report" 3 "GPU 0 has 100 MiB free" $r "$o"
read -r F K <<< "$(fresh $D/call_rehearsal.sh "${A[@]}")"; sleep 1
o=$($EVP notstarted $R/formal standin $L1 $D/NOT_STARTED_L1.json); r=$?; has "R-1 the report" 0 "NOT STARTED IS SHOWN" $r "$o"
o=$(bash $D/call_rehearsal.sh "${A[@]}"); r=$?; has "R-1 must fail: outer call after the report" 3 "this start line is closed" $r "$o"
o=$(bash $D/call_rehearsal.sh --inner "$F" "$K" "${A[@]}" 2>&1); r=$?; has "R-1 must fail: late inner call after the report" 3 "" $r "$o"
is "R-1 late inner call: its reason" 1 "$(grep -c 'this start line is closed' $F/REFUSED.txt)"
is "R-1 no label process, no output file of one, no run root" "0 none none" "$(labels $R/formal/root) $([ -e $F/stdout.log ] && echo there || echo none) $([ -e $R/formal/root ] && echo there || echo none)"
o=$($EVP notstarted $R/formal standin $L1 $D/NOT_STARTED_L1_again.json); r=$?; has "R-1 the report again, after the refused calls" 0 "NOT STARTED IS SHOWN" $r "$o"

say "== R-1 report and start at the same time, the report before the last look"
( bash $D/call_t_race1.sh "${A[@]}" > $D/race1.txt 2>&1; echo "rc=$?" >> $D/race1.txt ) &
for i in $(seq 1 50); do ls $D/t_race1/formal_launch/2*/BEFORE.txt > /dev/null 2>&1 && break; sleep 0.2; done; sleep 1
o=$($EVP notstarted $D/t_race1/formal standin $L1 $D/NS_race1.json); r=$?; has "race 1: the report while the call waits before its last look" 5 "NOT SO   no process names this start line" $r "$o"
wait; is "race 1: the call" "rc=3 closed" "$(tail -1 $D/race1.txt) $(grep -q 'this start line is closed' $(folder t_race1)/REFUSED.txt && echo closed)"
is "race 1: no output file of a label process, no run root" "none none" "$([ -e $(folder t_race1)/stdout.log ] && echo there || echo none) $([ -e $D/t_race1/formal/root ] && echo there || echo none)"

say "== R-1 report and start at the same time, the report after the last look"
( bash $D/call_t_race2.sh "${A[@]}" > $D/race2.txt 2>&1; echo "rc=$?" >> $D/race2.txt ) &
for i in $(seq 1 50); do [ -s "$(ls $D/t_race2/formal_launch/2*/GATE.txt 2>/dev/null)" ] && break; sleep 0.2; done; sleep 1
o=$($EVP notstarted $D/t_race2/formal standin $L1 $D/NS_race2.json); r=$?; has "race 2: the report between the last look and the start" 5 "NOT SO   no process names this start line" $r "$o"
wait; E=$(folder t_race2); ended "$E" 60; is "race 2: the call went on, the label process left at once" "rc=4 rc=3" "$(tail -1 $D/race2.txt) $(cut -d' ' -f1 $E/EXIT)"
o=$($EVP notstarted $D/t_race2/formal standin $L1 $D/NS_race2_after.json); r=$?; has "race 2: the report after the end" 5 "NOT SO   no evidence folder holds a trace of a start" $r "$o"

say "== R-2 a real start that left at once: the process number taken away, then all but PROCESS.txt and EXIT"
bash $D/call_t_config.sh "${A[@]}" > $D/config.txt 2>&1; E=$(folder t_config); ended "$E" 60; N=$(basename $E)
for c in pid_taken process_and_exit_only; do mkdir -p $D/t_$c/formal_launch $D/t_$c/away; cp -a $E $D/t_$c/formal_launch/; X=$D/t_$c/formal_launch/$N
  mv $X/PID $D/t_$c/away/
  [ $c = pid_taken ] || { for x in stdout.log POST_EXIT.json FILES.txt SERVER_LOG_LINES.txt AFTER.txt EVIDENCE_CHECK.txt COMPLETE; do mv $X/$x $D/t_$c/away/; done; for x in stderr.log DURING.txt; do mv $X/$x $D/t_$c/away/; : > $X/$x; done; }
  echo "$c: $(ls $X | tr '\n' ' ')"
  o=$($EVP notstarted $D/t_$c/formal standin $L1 $D/NS_$c.json); r=$?; has "R-2 must fail: $c" 5 "NOT SO   no evidence folder holds a trace of a start" $r "$o"; done
bash $D/t_notstarted.sh $L1

say "== R-3 a later reading: the folder of another run, then its own"
E=$(folder t_config); b=$(look $E)
for x in $D/t_race2/formal $D/t_config/formal/; do o=$($EVP again $E $x); r=$?; has "R-3 must fail: given $(echo $x | cut -c$((${#D} + 2))-)" 3 "NOT READ: the run folder given" $r "$o"; done
is "R-3 no new folder, first evidence unchanged" "0 $b" "$(ls $E | grep -c '^again_') $(look $E)"
X=$D/t_pid_taken/formal_launch/$N; o=$($EVP again $X $D/t_config/formal); r=$?; has "R-3 must fail: a copy of the folder at another launcher" 3 "NOT READ: the run folder given" $r "$o"
mkdir -p $D/t_norun/formal_launch; cp -a $E $D/t_norun/formal_launch/; mv $D/t_norun/formal_launch/$N/RUN.json $D/t_norun/; o=$($EVP again $D/t_norun/formal_launch/$N $D/t_norun/formal); r=$?; has "R-3 must fail: which run it was is lost" 3 "NOT READ: the run folder given" $r "$o"
o=$($EVP again $E $D/t_config/formal); r=$?; has "R-3 its own run folder" 0 "SUPPLEMENT COMPLETE" $r "$o"
is "R-3 one new folder, first evidence unchanged" "1 $b" "$(ls $E | grep -c '^again_') $(look $E)"
formal; say "chain a end"
