# Part 5 runs, each into a new record folder: the frozen bytes and their pinned inputs are checked before and after, the raw output is kept,
# and the exit code is the tool's own.  Sends nothing; deletes nothing.
# usage: bash run_part5.sh poststart RECORD [SAVED_241_OUTPUT]
#        bash run_part5.sh effects RECORD
#        bash run_part5.sh world RECORD           (poll4's states in WSL; then its rehearsal, if every state was produced)
set -u
set -C
set -o pipefail
[ "$#" -ge 2 ] || { echo "usage"; exit 2; }
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
O=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
PK=$O/records/package_build_01/package
W=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks
PS=$D/part5/poststart/frozen
P4=$D/part5/poll4/frozen
EF=$D/part5/effects/frozen
R=$D/records/$2
[ ! -e "$R" ] || { echo "STOP: $R exists"; exit 3; }
if [ "$1" != world ]; then mkdir "$R" || exit 3; fi
integrity() {
  ( cd "$PS" && sha256sum -c --strict --quiet frozen.sha256 ) &&
  ( cd "$O" && sha256sum -c --strict --quiet "$PS/INPUTS.sha256" ) &&
  ( cd "$P4" && sha256sum -c --strict --quiet records/rehearsal_01/frozen.sha256 ) &&
  ( cd "$EF" && sha256sum -c --strict --quiet frozen.sha256 ) &&
  ( cd "$PK" && sha256sum -c --strict --quiet "$O/records/rehearsal_01/package.sha256" )
}
integrity || { echo "STOP: frozen bytes or inputs differ before the run"; exit 9; }
self=$(sha256sum < "$0" | cut -c1-64)
started=$(date -Iseconds)

case "$1" in
poststart)
  extra=()
  if [ "$#" -ge 3 ]; then extra=("$(cygpath -m "$3")"); fi
  python -I -B "$(cygpath -m "$PS/rehearse_verify_poststart.py")" "$(cygpath -m "$PS/verify_poststart.py")" "$(cygpath -m "$R/work")" ${extra[@]+"${extra[@]}"} > "$R/output.txt" 2> "$R/stderr.txt"
  c=$?
  ;;
effects)
  files=("$PK/watch_241_v4.py" "$PK/install_watch4_241.sh" "$PK/cpu_probe.py" "$PK/plain/start_241_my_cl526.plain.txt"
         "$PK/plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt" "$PK/plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt"
         "$PS/collect_poststart_my.sh" "$P4/poll4_probe_241.sh")
  args=()
  for f in "${files[@]}"; do args+=("$(cygpath -m "$f")"); done
  python -I -B "$(cygpath -m "$EF/extract_effects.py")" "$(cygpath -m "$R/out")" "${args[@]}" > "$R/output.txt" 2> "$R/stderr.txt"
  c=$?
  ;;
world)
  # the record launch_poll4.sh reads is poll4/frozen/records/rehearsal_01, so this mode has that one record
  [ "$2" = poll4_rehearsal_01 ] || { echo "STOP: the world's record is poll4_rehearsal_01"; exit 3; }
  mkdir "$R" || exit 3
  L=$P4/records/rehearsal_01
  F=$W/20261123_cl534/part5/poll4/frozen
  MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- python3 -I -B "$F/wsl_watch_states.py" "$W/20261122_cl526/records/package_build_01/package" \
    "$W/20261123_cl534/harness_v2_r2/sandbox_case_v2.py" "$W/20261123_cl534/records/rehearsal_02/fixtures" "$F/poll4_probe_241.sh" \
    "$W/20261123_cl534/part5/poststart/frozen/collect_poststart_my.sh" < /dev/null > "$L/world_output.txt" 2> "$L/world_stderr.txt"
  c=$?
  echo "world_rc=$c"
  grep -E '^WORLD_STOP|^WORLD_END|^CONFINED|^STOP' "$L/world_output.txt" | cut -c1-600 || true
  if [ "$c" = 0 ]; then
    python -I -B "$(cygpath -m "$P4/rehearse_poll4.py")" "$(cygpath -m "$P4/poll4.py")" "$(cygpath -m "$L/work")" "$(cygpath -m "$L/world_output.txt")" > "$L/output.txt" 2> "$L/stderr.txt"
    c=$?
    echo "rc=$c" > "$L/rc.txt"
    cp "$L/output.txt" "$R/output.txt"
    cp "$L/stderr.txt" "$R/stderr.txt"
  else
    cp "$L/world_output.txt" "$R/output.txt"
    cp "$L/world_stderr.txt" "$R/stderr.txt"
  fi
  ;;
*)
  echo "usage"; exit 2
  ;;
esac

echo "started=$started finished=$(date -Iseconds) rc=$c runner_sha256=$self" > "$R/run.txt"
integrity || { echo "STOP: frozen bytes or inputs changed during the run"; c=9; }
[ "$(sha256sum < "$0" | cut -c1-64)" = "$self" ] || { echo "STOP: this runner changed during the run"; c=9; }
echo "rc=$c" > "$R/rc.txt"
grep -E '^FAIL|MISMATCH|^REHEARSAL|^RESULT|^STOP' "$R/output.txt" | cut -c1-500 | head -120 || true
echo "stderr_bytes=$(wc -c < "$R/stderr.txt")"
head -c 2000 "$R/stderr.txt"
echo "part5 $1 $2 rc=$c $(date -Iseconds)"
exit "$c"
