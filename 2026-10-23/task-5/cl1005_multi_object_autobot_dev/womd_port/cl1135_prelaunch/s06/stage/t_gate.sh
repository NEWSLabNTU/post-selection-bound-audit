# P-5 and P-7, label-free unit cases on the deployed common file.  Only smi() is replaced, by the case.  usage: t_gate.sh OUT_DIR
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06; T=$1
mkdir "$T" || exit 3
one() {  # name, expected rc, text that must be there, free-memory answer, rc of that answer, setup
  local n=$1 want=$2 text=$3 ans=$4 src=$5 setup=$6 out rc
  mkdir "$T/$n"
  out=$( MODE=standin CONFIG=none CONFIG_SHA=none RUN_DIR=$T/$n/formal LINE_SHA=l
         . $D/wmo_start_common.sh
         smi() { echo "$ans"; return $src; }
         eval "$setup"
         wmo_gate ); rc=$?
  echo "$n | expected rc=$want and [$text] | observed rc=$rc [$(echo "$out" | head -1 | cut -c1-200)] | $([ $rc -eq $want ] && [[ $out == *"$text"* ]] && echo OK || echo DIFFERENT)"
}
one at_the_gate 0 "gates passed" 8192 0 :
one empty_log_is_allowed 0 "gates passed" 20000 0 'mkdir $RUN_DIR; : > $SERVER_LOG'
one one_mib_below 3 "has 8191 MiB free, the gate is 8192" 8191 0 :
one reading_failed 3 "not readable" 20000 9 :
one reading_not_a_number 3 "not readable: [[N/A]]" "[N/A]" 0 :
one reading_empty 3 "not readable: []" "" 0 :
one run_root_exists 3 "run root exists" 20000 0 'mkdir -p $ROOT'
one run_root_is_a_dangling_link 3 "run root exists" 20000 0 'mkdir $RUN_DIR; ln -s /nonexistent $ROOT'
one start_line_closed 3 "this start line is closed" 20000 0 'mkdir $LAUNCH; echo x > $LAUNCH/CLOSED_l'
one another_start_line_closed 0 "gates passed" 20000 0 'mkdir $LAUNCH; echo x > $LAUNCH/CLOSED_m'
one log_has_a_line 3 "already has content" 20000 0 'mkdir $RUN_DIR; echo "{}" > $SERVER_LOG'
out=$( MODE=standin CONFIG=none CONFIG_SHA=none RUN_DIR=$T/pid/formal REL=r REL_SHA=s LINE_SHA=l; . $D/wmo_start_common.sh; wmo_is_label $$ ); rc=$?
echo "pid_of_the_shell | expected rc=1 | observed rc=$rc [$out] | $([ $rc -eq 1 ] && [[ $out == *bash* ]] && echo OK || echo DIFFERENT)"
out=$( MODE=standin CONFIG=none CONFIG_SHA=none RUN_DIR=$T/pid/formal REL=r REL_SHA=s LINE_SHA=l; . $D/wmo_start_common.sh; wmo_is_label "" ); rc=$?
echo "no_pid | expected rc=1 | observed rc=$rc [$out] | $([ $rc -eq 1 ] && echo OK || echo DIFFERENT)"
