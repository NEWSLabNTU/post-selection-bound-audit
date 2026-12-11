# Step-4 rehearsal in WSL: fixtures by SHA, frozen scripts, raw output kept.  Sends nothing to a server; deletes nothing.
# usage: bash run_package_rehearsal.sh PACKAGE_RECORD NEW_RECORD_NAME
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
PKG=$D/records/$1/package
R=$D/records/$2
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
cd "$D" || exit 3
sha256sum cl417_lib.py make_fixtures.py sandbox_case.py rehearse_package.py run_package_rehearsal.sh > "$R/frozen.sha256"
( cd "$PKG" && find . -type f | sort | xargs sha256sum ) > "$R/package.sha256"
python -I -B make_fixtures.py "$(cygpath -m "$PKG")" "$(cygpath -m "$R/fixtures")" > "$R/fixtures.txt" 2>&1 || { echo "STOP: fixtures"; cat "$R/fixtures.txt"; exit 3; }
WD=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- bash "$WD/wsl_rehearsal.sh" "$WD" "$WD/records/$2/fixtures" > "$R/output.txt" 2> "$R/stderr.txt"
c=$?
echo "rc=$c" > "$R/rc.txt"
grep -E '^FAIL|^       !|^REHEARSAL|^WSL|^STOP' "$R/output.txt"
echo "pass_lines=$(grep -c '^PASS' "$R/output.txt") stderr_bytes=$(wc -c < "$R/stderr.txt")"
tr -d '\0' < "$R/stderr.txt" | head -c 1500
sha256sum -c --quiet "$R/frozen.sha256" || { echo "STOP: a script changed"; exit 9; }
( cd "$PKG" && sha256sum -c --quiet "$R/package.sha256" ) || { echo "STOP: the package changed"; exit 9; }
echo "scripts_unchanged rehearsal_rc=$c"
exit "$c"
