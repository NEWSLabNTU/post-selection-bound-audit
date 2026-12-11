# CL526 section 2, in the ruled order: unwrap and check; rehearse the verdict on stand-ins; run seed 2; only if it meets the
# expectation run M_X v2's and M_Y's configs; verdict.  Each once.  Any failure stops; nothing is repaired or rerun.
# usage: bash run_rebuild.sh NEW_RECORD_NAME
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
mkdir -p "$D/records"
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
cd "$D" || exit 3
w() { cygpath -m "$1"; }
sha256sum build_rebuild.py verify_rebuild.py send_one.py run_rebuild.sh > "$R/frozen.sha256"
cat "$R/frozen.sha256"
python -I -B "$(w "$D/build_rebuild.py")" "$(w "$R/built")" > "$R/build.txt" 2>&1 || { echo "STOP: build"; grep -E 'PROBLEM|STOP|FAILED|Error' "$R/build.txt"; exit 10; }
grep -E '^CONFIG|^KEYS|^DIAG_READS|^SCRIPT|^BUILD' "$R/build.txt"
echo "KEY lines: equal=$(grep -c '^KEY .* EQUAL$' "$R/build.txt") different=$(grep -c '^KEY .* DIFFERENT$' "$R/build.txt")"
bash -n "$R/built/remote_A.sh" && bash -n "$R/built/remote_B.sh" || { echo "STOP: syntax"; exit 3; }
( cd "$R/built" && find . -type f | sort | xargs sha256sum ) > "$R/built.sha256"
python -I -B "$(w "$D/verify_rebuild.py")" --rehearse "$(w "$R/built/BUILT.json")" > "$R/rehearsal.txt" 2>&1 || { echo "STOP: verdict rehearsal"; grep -E 'FAIL|REHEARSAL|Error' "$R/rehearsal.txt"; exit 3; }
grep '^REHEARSAL' "$R/rehearsal.txt"
echo "== part A: seed 2"
python -I -B "$(w "$D/send_one.py")" "$(w "$R/built/remote_A.sh")" "$(w "$R/A")" 180 > "$R/A.send.txt" 2>&1
c=$?
cat "$R/A.send.txt"
[ "$c" -eq 0 ] || { echo "STOP: send A rc=$c"; cat "$R/A.stdout.txt" 2>/dev/null | tail -n 30; exit "$c"; }
python -I -B "$(w "$D/verify_rebuild.py")" "$(w "$R/built/BUILT.json")" "$(w "$R/A.stdout.txt")" > "$R/verdict_A.txt" 2>&1
c=$?
echo "rc=$c" > "$R/verdict_A.rc"
cat "$R/verdict_A.txt"
[ "$c" -eq 0 ] || { echo "STOP: the first config does not meet the expectation; the other two are not run"; exit "$c"; }
echo "== part B: M_X v2 and M_Y"
python -I -B "$(w "$D/send_one.py")" "$(w "$R/built/remote_B.sh")" "$(w "$R/B")" 180 > "$R/B.send.txt" 2>&1
c=$?
cat "$R/B.send.txt"
[ "$c" -eq 0 ] || { echo "STOP: send B rc=$c"; cat "$R/B.stdout.txt" 2>/dev/null | tail -n 30; exit "$c"; }
python -I -B "$(w "$D/verify_rebuild.py")" "$(w "$R/built/BUILT.json")" "$(w "$R/A.stdout.txt")" "$(w "$R/B.stdout.txt")" > "$R/verdict_AB.txt" 2>&1
c=$?
echo "rc=$c" > "$R/verdict_AB.rc"
cat "$R/verdict_AB.txt"
( cd "$R/built" && sha256sum -c --quiet "$R/built.sha256" ) && sha256sum -c "$R/frozen.sha256" > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a script changed"; exit 9; }
echo "scripts_unchanged"
exit "$c"
