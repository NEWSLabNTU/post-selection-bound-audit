# P-6 and P-7, must fail: copies of the rehearsal's evidence with one thing missing or wrong.  usage: t_evidence.sh EV OUT_DIR
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05; EV=$1; T=$2
mkdir "$T" || exit 3
P="/usr/bin/python3 -I -S -B $D/wmo_evidence.py check"
copy() { mkdir "$T/$1"; for f in "$EV"/*; do [ "$(basename "$f")" = "${2:-}" ] || cp "$f" "$T/$1/"; done; }
judge() { local o rc; o=$($P "$T/$1"); rc=$?; echo "$1 | expected rc=$2 and missing [$3] | observed rc=$rc missing [$(echo "$o" | grep '^MISSING' | cut -c10- | tr '\n' ';')] | $([ $rc -eq $2 ] && { [ -z "$3" ] || echo "$o" | grep -q "^MISSING  $3"; } && echo OK || echo DIFFERENT)"; }
copy whole; judge whole 0 ""
copy no_sample_after_the_exit AFTER.txt; judge no_sample_after_the_exit 5 "AFTER.txt: one good card reading"
copy pid_is_the_shell PROCESS.txt; echo $$ > "$T/pid_is_the_shell/PID"
echo "pid=$$ ppid=$PPID comm=$(cat /proc/$$/comm) exe=$(readlink /proc/$$/exe) cmd=$(tr '\0' ' ' < /proc/$$/cmdline)" > "$T/pid_is_the_shell/PROCESS.txt"; judge pid_is_the_shell 5 "PID: the label process of this call, not a shell"
copy reading_failed_after_the_exit AFTER.txt
sed 's/^gpu0 free_mib.*/SAMPLE FAILED memory rc=9 raw=[]/' "$EV/AFTER.txt" > "$T/reading_failed_after_the_exit/AFTER.txt"; judge reading_failed_after_the_exit 5 "AFTER.txt: one good card reading"
copy run_record_lost RUN.json; judge run_record_lost 5 "RUN.json: which run this is"
copy exit_report_lost POST_EXIT.json; judge exit_report_lost 5 "POST_EXIT.json"
