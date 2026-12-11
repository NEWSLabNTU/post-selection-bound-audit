# Harness v2, the one run (CL534 section 2).  The record name is fixed, so a second run refuses.  Sends nothing to a server; deletes nothing.
# Exactly the six named scripts are frozen beforehand in records/harness_v2_frozen/frozen.sha256; they, the package and rehearsal_01 are
# re-hashed and re-listed on every exit after the record folder exists (after an interruption that may precede the end of the WSL side; a forced kill
# runs no re-hash).  Exit 0 needs the final check to be reached: 136 PASS lines and 136 observation files.
# Supersedes ../../20261122_cl526/run_package_rehearsal.sh.
# usage: bash run_package_rehearsal_v2.sh   (start it as a background task, without a time limit)
set -u
set -C
set -o pipefail
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
K=$D/harness_v2_r2
O=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
PKG=$O/records/package_build_01/package
OLD=$O/records/rehearsal_01
F=$D/records/harness_v2_frozen/frozen.sha256
R=$D/records/rehearsal_02
SIX='../../20261122_cl526/cl417_lib.py
make_fixtures_v2.py
rehearse_package_v2.py
run_package_rehearsal_v2.sh
sandbox_case_v2.py
wsl_rehearsal_v2.sh'
[ ! -e "$R" ] || { echo "STOP: rehearsal_02 exists; one run only"; exit 3; }
[ -f "$F" ] || { echo "STOP: not frozen"; exit 3; }
cd "$K" || exit 3
[ "$(sed -E 's/^[0-9a-f]{64} [ *]//' "$F" | LC_ALL=C sort)" = "$(printf '%s\n' "$SIX" | LC_ALL=C sort)" ] || { echo "STOP: not exactly the six named scripts"; exit 3; }
sha256sum -c --strict --quiet "$F" || { echo "STOP: a script differs from the frozen one"; exit 3; }
( cd "$PKG" && sha256sum -c --strict --quiet "$OLD/package.sha256" ) || { echo "STOP: the package differs from rehearsal_01's"; exit 3; }
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- python3 --version > /dev/null < /dev/null || { echo "STOP: no WSL python"; exit 3; }
mkdir "$R" || { echo "STOP: cannot make $R"; exit 3; }
list() { ( cd "$1" && find . -type f | LC_ALL=C sort ); }
after() {
  code=$?
  trap - EXIT
  bad=0
  [ "$code" != 0 ] || [ "$done_ok" = 1 ] || { echo "STOP: interrupted before the final check"; code=9; }
  ( cd "$K" && sha256sum -c --strict "$R/frozen.sha256" ) > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a frozen script changed during the run"; bad=9; }
  ( cd "$PKG" && sha256sum -c --strict "$OLD/package.sha256" ) > "$R/package_after.txt" 2>&1 || { echo "STOP: the package changed"; bad=9; }
  ( cd "$OLD" && sha256sum -c --strict "$R/rehearsal_01_before.sha256" ) > "$R/rehearsal_01_after.txt" 2>&1 || { echo "STOP: rehearsal_01 changed"; bad=9; }
  list "$PKG" > "$R/package_list_after.txt" && cmp -s "$R/package_list_before.txt" "$R/package_list_after.txt" || { echo "STOP: the package's file list changed"; bad=9; }
  list "$OLD" > "$R/rehearsal_01_list_after.txt" && cmp -s "$R/rehearsal_01_list_before.txt" "$R/rehearsal_01_list_after.txt" || { echo "STOP: rehearsal_01's file list changed"; bad=9; }
  echo "rehearsal_rc=$code integrity_rc=$bad"
  [ "$bad" = 0 ] || code=$bad
  echo "final_rc=$code" > "$R/final_rc.txt"
  exit "$code"
}
done_ok=
trap after EXIT
cp "$F" "$R/frozen.sha256" || { echo "STOP: freeze snapshot"; exit 3; }
list "$PKG" > "$R/package_list_before.txt" || { echo "STOP: package list"; exit 3; }
list "$OLD" > "$R/rehearsal_01_list_before.txt" || { echo "STOP: rehearsal_01 list"; exit 3; }
( cd "$OLD" && xargs -d '\n' sha256sum < "$R/rehearsal_01_list_before.txt" ) > "$R/rehearsal_01_before.sha256" || { echo "STOP: rehearsal_01 hashes"; exit 3; }
python -I -B make_fixtures_v2.py "$(cygpath -m "$PKG")" "$(cygpath -m "$R/fixtures")" > "$R/fixtures.txt" 2>&1 || { echo "STOP: fixtures"; cat "$R/fixtures.txt"; exit 3; }
WK=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- bash "$WK/harness_v2_r2/wsl_rehearsal_v2.sh" "$WK/harness_v2_r2" "$WK/records/rehearsal_02" < /dev/null > "$R/output.txt" 2> "$R/stderr.txt"
c=$?
echo "rc=$c" > "$R/rc.txt"
grep -E '^FAIL|^       !|^REHEARSAL|^WSL|^STOP' "$R/output.txt" || echo "no summary line"
p=$(grep -c '^PASS ' "$R/output.txt" || true)
n=$(find "$R/observations" -maxdepth 1 -type f -name '*.json' 2> /dev/null | grep -c . || true)
echo "pass_lines=$p observation_files=$n stderr_bytes=$(wc -c < "$R/stderr.txt")"
if [ "$c" = 0 ]; then
  s=$(grep -c '^REHEARSAL cases=136 failed=0 ' "$R/output.txt" || true)
  w=$(grep -c '^WSL finished=.* rc=0$' "$R/output.txt" || true)
  [ "$s $w $p $n" = "1 1 136 136" ] || { echo "STOP: exit 0 without 136 passes and 136 observations"; c=9; }
fi
[ "$c" != 0 ] || done_ok=1
exit "$c"
