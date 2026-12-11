#!/bin/bash
# CL968 supplement 07 final local rehearsal f1 (WSL; STAND-IN driver and synthetic data; nothing is sent to a server).
# New name for rehearse_s07_wsl.sh (run twice as dev1/dev2 while drafting); adds R3 and R4.
# R1: launcher generated from r20_241_launch.sh.in with the real job / check scripts, stand-in dev H5 holding one class-1
#     and one class-2 difference -> expect P1 PASS, P2 PASS, P3 PASS, compare ALL_DIFFERENCES_CLASSIFIED, X1/X2 PASS.
# R2: same with a dev H5 that also holds one unclassified difference -> expect compare STOP with the field path.
# R3: one source scene changed by one byte after its sum was taken -> expect the job to stop at the pull check (X2).
# R4: the REAL r20_241_launch.sh (real payload) with T redirected to the rehearsal dir and the stand-in cl133 dir ->
#     all payload digests ok, job launched, job stops at c0 (stand-in files differ from the 241 sums); then the same
#     launcher again on the same T -> refused with exit 4.
# Must-fail cases on R1 outputs: P1 with one extra list row; P2 with the receipt naming another copy (changed bytes) and
# another path (same bytes); P3 with the comparison stubbed to always-same.
set -u
E=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre
S=$E/scripts; RI=$E/rehearse_s07_inputs
C=/mnt/d/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/tools
PY=/usr/bin/python3
TOP=$(mktemp -d /tmp/cl968_s07_XXXXXX)
echo "== rehearsal dir $TOP"
run_case() { # label base dev [corrupt]
  local L=$1 BASE=$2 DEV=$3
  $PY -I -B "$RI/build_fixture.py" all "$BASE" 6 "$RI/standin_driver.py" "$C/base_dataset_provenance_cl133.py" "$C/cl133_compare.py"
  cp "$BASE/cl133/cl133_sums.txt" "$BASE/inputs/s07_cl133_sums.txt"
  if [ "${4:-}" = corrupt ]; then
    F=$(ls "$BASE/src/scenarios/" | head -1); printf 'x' >> "$BASE/src/scenarios/$F"; echo "== $L: one source scene changed by one byte"
  fi
  $PY -I -B "$S/make_r20_script.py" "$S/r20_241_launch.sh.in" "$BASE/launch.sh" "$S/s07_job.sh" "$S/s07_compare.py" \
    "$S/s07_p1check.py" "$S/s07_p2check.py" "$S/s06_treesnap.py" "$S/s06_treecmp.py" "$BASE/inputs/s07_rows.json" \
    "$BASE/inputs/manifest_s07.json" "$BASE/inputs/s07_pull_sums.txt" "$BASE/inputs/plan_s07.json" "$BASE/inputs/s07_cl133_sums.txt" | tail -1
  echo "== $L: launcher run"
  env CL968_T=$BASE/T CL968_B=$BASE/cl133 CL968_PY=$PY CL968_DH=$BASE/$DEV CL968_SRC=$BASE/src CL968_DFP=/tmp \
      CL968_DEV_SHA=$(cat "$BASE/inputs/$DEV.sha") CL968_T_OVERRIDE=$BASE/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=20 \
      bash "$BASE/launch.sh" 2>&1 | grep -v '^ok   ' | tail -60
  for i in $(seq 1 60); do [ -e "$BASE/T/run/job_end.txt" ] && break; sleep 2; done
  echo "== $L: final outputs"
  for f in overrides.txt c0.out pullsum.out p2.out p1.out cmp.out cmp.rc x1.out job_stopped_at.txt job_end.txt; do
    [ -s "$BASE/T/run/$f" ] && { echo "-- $f"; grep -v ': OK$' "$BASE/T/run/$f" | tail -45; }; done
  echo "-- build.err tail"; tail -3 "$BASE/T/run/build.err"
  echo "-- scenes dir entries: $(find "$BASE/T/scenes" | wc -l); .runtime pulled: $(find "$BASE/T/scenes" -name .runtime | wc -l)"
}
run_case R1 "$TOP/a" dev_ok
run_case R2 "$TOP/b" dev_bad
run_case R3 "$TOP/c" dev_ok corrupt
echo "== R4: real launcher r20_241_launch.sh (digest $(sha256sum "$S/r20_241_launch.sh" | cut -c1-64))"
mkdir "$TOP/d"
env CL968_T=$TOP/d/T CL968_B=$TOP/a/cl133 CL968_PY=$PY CL968_DH=$TOP/a/dev_ok CL968_SRC=$TOP/a/src CL968_DFP=/tmp \
    CL968_T_OVERRIDE=$TOP/d/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=15 bash "$S/r20_241_launch.sh" > "$TOP/d/launch1.out" 2>&1
echo "launcher rc $?; payload lines ok $(grep -c '^ok   ' "$TOP/d/launch1.out"); BAD lines $(grep -c '^BAD' "$TOP/d/launch1.out")"
grep -E "^(STOP|job pid|created)" "$TOP/d/launch1.out" | sed 's/[0-9]\{4,\}/N/'
for i in $(seq 1 30); do [ -e "$TOP/d/T/run/job_end.txt" ] && break; sleep 2; done
echo "-- job_stopped_at: $(cut -d' ' -f1-6 "$TOP/d/T/run/job_stopped_at.txt" 2>&1)"; tail -2 "$TOP/d/T/run/c0.out"
env CL968_T_OVERRIDE=$TOP/d/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=1 bash "$S/r20_241_launch.sh" > "$TOP/d/launch2.out" 2>&1
echo "second launcher rc $? ($(grep '^STOP' "$TOP/d/launch2.out"))"
A=$TOP/a; T=$A/T
echo "== must-fail P1: list with one extra row"
$PY -I -B "$S/s07_p1check.py" "$A/inputs/s07_rows_plus1.json" "$T/h5/0.h5" "$T/h5/provenance.jsonl" | tail -3
echo "== must-fail P2 (a): receipt names another copy with changed bytes"
mkdir "$A/other"; cp "$A/cl133/code/base_dataset_provenance_cl133.py" "$A/other/base_dataset_provenance_cl133.py"
printf '\n# changed\n' >> "$A/other/base_dataset_provenance_cl133.py"
$PY -I -B - "$T/h5/build_receipt.json" "$A/other/base_dataset_provenance_cl133.py" "$A/rc_other.json" <<'PYEOF'
import json, sys
rc = json.load(open(sys.argv[1])); rc['modules']['unitraj.datasets.base_dataset'] = sys.argv[2]
json.dump(rc, open(sys.argv[3], 'x'))
PYEOF
$PY -I -B "$S/s07_p2check.py" check "$A/rc_other.json" "$T/run/p2_pre.json" "$T/run/p2_post.json" 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7 "$T/inputs/plan_s07.json" | tail -9
echo "== must-fail P2 (b): receipt names another path with the same bytes"
mkdir "$A/other2"; cp "$A/cl133/code/base_dataset_provenance_cl133.py" "$A/other2/base_dataset_provenance_cl133.py"
$PY -I -B - "$T/h5/build_receipt.json" "$A/other2/base_dataset_provenance_cl133.py" "$A/rc_other2.json" <<'PYEOF'
import json, sys
rc = json.load(open(sys.argv[1])); rc['modules']['unitraj.datasets.base_dataset'] = sys.argv[2]
json.dump(rc, open(sys.argv[3], 'x'))
PYEOF
$PY -I -B "$S/s07_p2check.py" check "$A/rc_other2.json" "$T/run/p2_pre.json" "$T/run/p2_post.json" 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7 "$T/inputs/plan_s07.json" | tail -9
echo "== must-fail P3: comparison stubbed to always-same"
$PY -I -B "$S/s07_compare.py" --rows "$T/inputs/s07_rows.json" --new-h5 "$T/h5/0.h5" --new-prov "$T/h5/provenance.jsonl" \
  --dev-h5 "$A/dev_ok/0.h5" --dev-h5-sha "$(cat "$A/inputs/dev_ok.sha")" --dev-prov "$A/dev_ok/provenance.jsonl" \
  --cmp-module "$A/cl133/code/cl133_compare.py" --cmp-module-sha 25cea6d8bf46a54ac9bd4d2983f52eaf7cea82cb91c809a108bfd2e2e74469f8 \
  --out-json "$A/stub.json" --p3-stub-always-same | grep -E "STUB|P3|VERDICT"; echo "stub compare rc ${PIPESTATUS[0]}"
echo "== end; rehearsal dir kept at $TOP"
