# CL514 sections 2 and 3: pyc time gate on saved records, then check 3.1b on 241.  Each once; raw outputs kept; SHAs before and after.
# usage: bash run_gate_and_31b.sh NEW_RECORD_NAME
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl514
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
cd "$D" || exit 3
echo "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2 *$P/ssh_log.py" | sha256sum -c - > "$R/wrapper_sha.txt" || { echo "STOP: wrapper SHA"; exit 3; }
bash -n check_31b_presence_241.sh || { echo "STOP: syntax"; exit 3; }
sha256sum pyc_gate.py check_31b_presence_241.sh classify_31b.py run_gate_and_31b.sh > "$R/frozen.sha256"
cat "$R/frozen.sha256"
python -I -B "$(cygpath -m "$D/pyc_gate.py")" > "$R/pyc_gate.txt" 2>&1
g=$?
echo "rc=$g" > "$R/pyc_gate_rc.txt"
cat "$R/pyc_gate.txt"
echo "pyc_gate_rc=$g"
if [ "$g" -ne 0 ]; then echo "STOP: pyc gate; 3.1b not sent"; exit "$g"; fi
( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/check_31b_presence_241.sh")" --timeout 120 ) > "$R/wrapper_output.txt" 2> "$R/wrapper_stderr.txt"
w=$?
echo "rc=$w" > "$R/wrapper_rc.txt"
python -I -B "$(cygpath -m "$D/classify_31b.py")" "$(cygpath -m "$D/check_31b_presence_241.sh")" "$(cygpath -m "$R/wrapper_output.txt")" "$w" > "$R/classified.txt" 2>&1
c=$?
echo "rc=$c" > "$R/classified_rc.txt"
cat "$R/wrapper_output.txt" "$R/wrapper_stderr.txt" "$R/classified.txt"
sha256sum -c "$R/frozen.sha256" > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a script changed"; exit 9; }
cat "$R/frozen_after.txt"
echo "check_31b_rc=$c"
exit "$c"
