# Harness v2, the one run (CL534 section 2).  The record name is fixed, so a second run refuses.  Sends nothing to a server; deletes nothing.
# Six scripts are frozen beforehand in records/harness_v2_frozen/frozen.sha256 and re-hashed after the run.
# Supersedes ../20261122_cl526/run_package_rehearsal.sh.
# usage: bash run_package_rehearsal_v2.sh
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
O=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
PKG=$O/records/package_build_01/package
OLD=$O/records/rehearsal_01
F=$D/records/harness_v2_frozen/frozen.sha256
R=$D/records/rehearsal_02
[ ! -e "$R" ] || { echo "STOP: rehearsal_02 exists; one run only"; exit 3; }
[ -f "$F" ] || { echo "STOP: not frozen"; exit 3; }
cd "$D" || exit 3
[ "$(grep -c . "$F")" = 6 ] || { echo "STOP: not six frozen scripts"; exit 3; }
sha256sum -c --quiet "$F" || { echo "STOP: a script differs from the frozen one"; exit 3; }
( cd "$PKG" && sha256sum -c --quiet "$OLD/package.sha256" ) || { echo "STOP: the package differs from rehearsal_01's"; exit 3; }
mkdir "$R" || { echo "STOP: cannot make $R"; exit 3; }
cp "$F" "$R/frozen.sha256"
( cd "$OLD" && find . -type f | sort | xargs sha256sum ) > "$R/rehearsal_01_before.sha256"
python -I -B make_fixtures_v2.py "$(cygpath -m "$PKG")" "$(cygpath -m "$R/fixtures")" > "$R/fixtures.txt" 2>&1 || { echo "STOP: fixtures"; cat "$R/fixtures.txt"; exit 3; }
WD=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- bash "$WD/wsl_rehearsal_v2.sh" "$WD" "$WD/records/rehearsal_02" > "$R/output.txt" 2> "$R/stderr.txt"
c=$?
echo "rc=$c" > "$R/rc.txt"
bad=0
sha256sum -c "$F" > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a frozen script changed during the run"; bad=9; }
( cd "$PKG" && sha256sum -c "$OLD/package.sha256" ) > "$R/package_after.txt" 2>&1 || { echo "STOP: the package changed"; bad=9; }
( cd "$OLD" && sha256sum -c "$R/rehearsal_01_before.sha256" ) > "$R/rehearsal_01_after.txt" 2>&1 || { echo "STOP: rehearsal_01 changed"; bad=9; }
grep -E '^FAIL|^       !|^REHEARSAL|^WSL|^STOP' "$R/output.txt"
echo "pass_lines=$(grep -c '^PASS' "$R/output.txt") observation_files=$(ls "$R/observations" 2>/dev/null | grep -c .) stderr_bytes=$(wc -c < "$R/stderr.txt")"
tr -d '\0' < "$R/stderr.txt" | head -c 1500
echo "rehearsal_rc=$c integrity_rc=$bad"
[ "$bad" = 0 ] || exit "$bad"
exit "$c"
