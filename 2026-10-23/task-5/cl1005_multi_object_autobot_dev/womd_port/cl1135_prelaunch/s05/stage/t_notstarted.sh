# The report "nothing was started", one thing changed at a time.  usage: t_notstarted.sh LINE_SHA
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05; T=$D/t_notstarted; LS=$(echo "another line $1" | sha256sum | cut -c1-64)
mkdir $T || exit 3
one() { local o r; o=$(/usr/bin/python3 -I -S -B $D/wmo_evidence.py notstarted $T/$1/formal standin $LS $T/$1.json); r=$?
  echo "$1 | expected rc=$2 and [$3] | observed rc=$r [$(echo "$o" | grep '^NOT SO' | cut -c10- | tr '\n' ';')] $(grep '"label_openings"' $T/$1.json) | $([ $r -eq $2 ] && { [ -z "$3" ] || [[ $o == *"NOT SO   $3"* ]]; } && echo OK || echo DIFFERENT)"; }
mkdir $T/clean; one clean 0 ""
mkdir -p $T/refused/formal_launch/20260101T000000; echo x > $T/refused/formal_launch/20260101T000000/REFUSED.txt; echo x > $T/refused/formal_launch/REFUSALS.txt; one refused 0 ""
mkdir -p $T/root_there/formal/root; one root_there 5 "the run root does not exist"
mkdir -p $T/root_is_a_dangling_link/formal; ln -s /nonexistent $T/root_is_a_dangling_link/formal/root; one root_is_a_dangling_link 5 "the run root does not exist"
mkdir -p $T/log_has_a_line/formal; echo '{}' > $T/log_has_a_line/formal/ACCESS_LOG_WOMD_MULTI.jsonl; one log_has_a_line 5 "the server-side access log is absent or empty"
mkdir -p $T/a_process_number/formal_launch/20260101T000000; echo 1 > $T/a_process_number/formal_launch/20260101T000000/PID; one a_process_number 5 "no evidence folder holds a process number"
one folder_above_absent 5 "the folder above the run folder is there"
mkdir $T/process_alive; /usr/bin/python3 -c 'import time; time.sleep(6)' $LS & sleep 1; one process_alive 5 "no process names this start line or this run root"; wait
