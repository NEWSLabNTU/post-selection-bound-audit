# Supplement 09 section 3.1: build the collector, freeze, regenerate into a new directory, collect from 241, verify. One run; nothing overwritten.
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_supp09_s3
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records
mkdir "$D/built" "$R/v31" || { echo "STOP: output exists"; exit 3; }
python -I -B "$(cygpath -m "$D/build_collect_31.py")" "$(cygpath -m "$D/built/collect_31_241.sh")" || exit 3
bash -n "$D/built/collect_31_241.sh" || exit 3
( cd "$D" && sha256sum build_collect_31.py verify_31.py run_31.sh built/collect_31_241.sh > "$R/v31/frozen.sha256" )
cat "$R/v31/frozen.sha256"
echo "== regenerate with the current generator bytes"
L=$(cygpath -m "$C/launch")
( cd "$C/launch" && python -B make_payload_cl417.py --arm mx --host 241 --bus 00000000:04:00.0 --by-bus --arm-dir mx_r2 --version v2 \
    --placement "$L/placement_241_r2.json" --out-root "$(cygpath -m "$R/v31/regen")" ) > "$R/v31/regen.txt" 2>&1
echo "regen_rc=$?"
echo "== collect"
( cd "$P" && python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/built/collect_31_241.sh")" --timeout 280 ) > "$R/v31/collected.txt" 2> "$R/v31/collected.err"
echo "collect_rc=$?"
grep '^COLLECT_END' "$R/v31/collected.txt" | cut -c1-120
grep '^\[ssh_log\]' "$R/v31/collected.txt"
head -c 600 "$R/v31/collected.err"
echo "== verify"
python -I -B "$(cygpath -m "$D/verify_31.py")" "$(cygpath -m "$R/v31/collected.txt")" "$(cygpath -m "$R/v31/regen")" "$(cygpath -m "$R/v31/verify.json")" > "$R/v31/verify.txt" 2>&1
echo "verify_rc=$?"
cat "$R/v31/verify.txt"
( cd "$D" && sha256sum -c --quiet "$R/v31/frozen.sha256" ) && echo "scripts_unchanged"
