# CL521 section 2 point 1: build, freeze, send each read-only query once through the original ssh_log.py, then list the facts.
# usage: bash run_queries.sh NEW_RECORD_NAME
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl521
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records/$1
mkdir -p "$D/records"
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
cd "$D" || exit 3
echo "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2 *$P/ssh_log.py" | sha256sum -c - > "$R/wrapper_sha.txt" || { echo "STOP: wrapper SHA"; exit 3; }
python -I -B "$(cygpath -m "$D/build_queries.py")" "$(cygpath -m "$R/built")" > "$R/build.txt" || { echo "STOP: build"; exit 3; }
bash -n "$R/built/query_241.sh" && bash -n "$R/built/query_243.sh" || { echo "STOP: syntax"; exit 3; }
sha256sum build_queries.py list_old_runs.py run_queries.sh "records/$1/built/query_241.sh" "records/$1/built/query_243.sh" > "$R/frozen.sha256"
cat "$R/frozen.sha256"
for h in 241 243; do
  ( cd "$P" && python ssh_log.py "10.4.42.$h" --script "$(cygpath -m "$R/built/query_$h.sh")" --timeout 330 ) > "$R/output_$h.txt" 2> "$R/stderr_$h.txt"
  echo "rc=$?" > "$R/wrapper_rc_$h.txt"
  echo "== $h"; grep -E '^\[ssh_log\]|^SWEEP|^QUERY|REFUSED' "$R/output_$h.txt"; head -c 1500 "$R/stderr_$h.txt"
  if grep -q '^REFUSED' "$R/output_$h.txt"; then echo "STOP: refused on $h; nothing more is sent"; exit 4; fi
  grep -qE "^\[ssh_log\] #[0-9]+ host=10\.4\.42\.$h rc=0" "$R/output_$h.txt" && grep -q '^QUERY_END' "$R/output_$h.txt" || { echo "STOP: incomplete on $h; not resent"; exit 5; }
done
python -I -B "$(cygpath -m "$D/list_old_runs.py")" "$(cygpath -m "$R/output_241.txt")" "$(cygpath -m "$R/output_243.txt")" > "$R/old_runs.txt" 2>&1
rc=$?
echo "rc=$rc" > "$R/listing_rc.txt"
sha256sum -c "$R/frozen.sha256" > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a script changed"; exit 9; }
cat "$R/old_runs.txt"
echo "listing_rc=$rc"
exit $rc
