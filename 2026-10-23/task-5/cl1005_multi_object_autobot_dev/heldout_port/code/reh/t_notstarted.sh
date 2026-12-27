# R-2 and the old cases of the report "nothing was started", one thing changed at a time.  usage: t_notstarted.sh ANY_TEXT
D=/home/thsxw/cl131/cl1005_multiobj/heldout/launch; T=${D%/launch}/reh/t_notstarted; LS=$(echo "another line $1" | sha256sum | cut -c1-64); F=20260101T000000
mkdir $T || exit 3
one() { local o r; o=$(/usr/bin/python3 -I -S -B $D/ho_evidence.py notstarted $T/$1/formal standin $LS $T/$1.json); r=$?
  echo "$1 | expected rc=$2 and [$3] | observed rc=$r [$(echo "$o" | grep '^NOT SO' | cut -c10- | tr '\n' ';')] $(grep '"label_openings"' $T/$1.json) | $([ $r -eq $2 ] && { [ -z "$3" ] || [ "$(echo "$o" | grep '^NOT SO' | cut -c10-)" = "$3" ]; } && echo OK || echo DIFFERENT)"; }
TR="no evidence folder holds a trace of a start"
mkdir $T/clean; one clean 0 ""
ref() { mkdir -p $T/$1/formal_launch/$F; ( cd $T/$1/formal_launch/$F; for x in CALL.txt RUN.json TOKEN_SHA256 CLAIM BEFORE.txt GATE.txt console.log REFUSED.txt; do echo x > $x; done; : > stderr.log; : > DURING.txt ); echo x > $T/$1/formal_launch/REFUSALS.txt; }
ref refused; one refused 0 ""
ref only_process_and_exit; echo x > $T/only_process_and_exit/formal_launch/$F/PROCESS.txt; echo rc=3 > $T/only_process_and_exit/formal_launch/$F/EXIT; one only_process_and_exit 5 "$TR"
for x in PID PROCESS.txt EXIT POST_EXIT.json FILES.txt SERVER_LOG_LINES.txt AFTER.txt EVIDENCE_CHECK.txt COMPLETE EVIDENCE_INCOMPLETE stdout.log stderr.log DURING.txt; do ref only_$x; echo x > $T/only_$x/formal_launch/$F/$x; one only_$x 5 "$TR"; done
ref empty_stdout; : > $T/empty_stdout/formal_launch/$F/stdout.log; one empty_stdout 5 "$TR"
ref taken_without_refusal; mv $T/taken_without_refusal/formal_launch/$F/REFUSED.txt $T/taken_away; one taken_without_refusal 5 "$TR"
mkdir -p $T/root_there/formal/root; one root_there 5 "the run root does not exist"
mkdir -p $T/root_is_a_dangling_link/formal; ln -s /nonexistent $T/root_is_a_dangling_link/formal/root; one root_is_a_dangling_link 5 "the run root does not exist"
mkdir -p $T/log_has_a_line/formal; echo '{}' > $T/log_has_a_line/formal/ACCESS_LOG_HO7B_MULTI.jsonl; one log_has_a_line 5 "the server-side access log is absent or empty"
one folder_above_absent 5 "$(printf 'this start line is closed: no later call can start with it\nthe folder above the run folder is there')"
mkdir $T/process_alive; /usr/bin/python3 -c 'import time; time.sleep(6)' $LS & sleep 1; one process_alive 5 "no process names this start line or this run root"; wait
# nothing is done: wrong form of an argument
mkdir $T/form
for a in "$T/form/formal/ $LS" "$T/form/./formal $LS" "$T/form/formal ${LS:1}"; do set -- $a; /usr/bin/python3 -I -S -B $D/ho_evidence.py notstarted $1 standin $2 $T/form.json > /dev/null; r=$?
  echo "argument form ${a:${#T}:16} ${#2} characters | expected rc=3, no report, no mark | observed rc=$r report=$([ -e $T/form.json ] && echo there || echo none) made=[$(ls -A $T/form)] | $([ $r -eq 3 ] && [ ! -e $T/form.json ] && [ -z "$(ls -A $T/form)" ] && echo OK || echo DIFFERENT)"; done
