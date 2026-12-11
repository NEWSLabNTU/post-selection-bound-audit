#!/bin/bash
# CL968 supplement 08 item 1 local rehearsal (WSL; STAND-IN driver standin_driver_s08.py and synthetic data; nothing is
# sent to a server). Each case first recreates the supplement 07 state with the real r20 template and s07_job.sh
# (stage 1, build 1 into T/h5), then runs a launcher made from r24_241_launch.sh.in with the real s08_job.sh and
# s08_p1check.py (stage 2, build 2 into T/h5_b).
# R1: unchanged inputs -> expect P1 PASS, P2 PASS, bytes of 0.h5 and provenance.jsonl SAME, comparison skipped, X1 PASS.
# R2: PERTURB_B present (stand-in build 2 swaps two object slots in one record) -> bytes DIFFERENT, the field comparison
#     runs with build 1 as reference and stops on the unclassified obj_trajs difference with its field path; P1 PASS.
# R3: one scene file under T/scenes changed by one byte between build 1 and build 2 -> the stand-in refuses the scene
#     (build 2 stops); P1 must fail: s08_p1check.py on R3's scene tables with R1's receipts.
# R4: the REAL r24_241_launch.sh (real payload) with T redirected: (a) without the fixed-list override -> stops at the
#     reused-file check, nothing written; (b) with it -> payload ok, job launched, stops at the build (the real plan's
#     /home/thsxw paths do not exist here); (c) the same launcher again -> refused with exit 4 (run_b exists).
set -u
exec 2>&1   # one stream: the caller's file then holds stdout and stderr in order
E=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre
S=$E/scripts; RI=$E/rehearse_s07_inputs; R8=$E/rehearse_s08_inputs
C=/mnt/d/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/tools
PY=/usr/bin/python3
TOP=$(mktemp -d /tmp/cl968_s08_XXXXXX)
echo "== rehearsal dir $TOP"
stage1() { # BASE
  local BASE=$1
  $PY -I -B "$RI/build_fixture.py" all "$BASE" 55 "$R8/standin_driver_s08.py" "$C/base_dataset_provenance_cl133.py" "$C/cl133_compare.py"
  cp "$BASE/cl133/cl133_sums.txt" "$BASE/inputs/s07_cl133_sums.txt"
  $PY -I -B "$S/make_r20_script.py" "$S/r20_241_launch.sh.in" "$BASE/launch20.sh" "$S/s07_job.sh" "$S/s07_compare.py" \
    "$S/s07_p1check.py" "$S/s07_p2check.py" "$S/s06_treesnap.py" "$S/s06_treecmp.py" "$BASE/inputs/s07_rows.json" \
    "$BASE/inputs/manifest_s07.json" "$BASE/inputs/s07_pull_sums.txt" "$BASE/inputs/plan_s07.json" "$BASE/inputs/s07_cl133_sums.txt" > /dev/null
  env CL968_T=$BASE/T CL968_B=$BASE/cl133 CL968_PY=$PY CL968_DH=$BASE/dev_ok CL968_SRC=$BASE/src CL968_DFP=/tmp \
      CL968_DEV_SHA=$(cat "$BASE/inputs/dev_ok.sha") CL968_T_OVERRIDE=$BASE/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=1 \
      bash "$BASE/launch20.sh" > "$BASE/launch20.out" 2>&1
  for i in $(seq 1 90); do [ -e "$BASE/T/run/job_end.txt" ] && break; sleep 2; done
  echo "stage 1: build 1 $(cat "$BASE/T/run/build.rc" 2>&1); pull check: $(tail -1 "$BASE/T/run/pullsum.out" | cut -c1-60); job_end $(tail -1 "$BASE/T/run/job_end.txt")"
  (cd "$BASE/T/inputs" && sha256sum s06_treesnap.py s06_treecmp.py s07_p1check.py s07_p2check.py s07_compare.py s07_cl133_sums.txt \
     s07_pull_sums.txt s07_rows.json manifest_s07.json plan_s07.json | sed 's/  / inputs\//') > "$BASE/fixed_override.txt"
  $PY -I -B "$S/make_s08_inputs.py" "$BASE/inputs/plan_s07.json" "$BASE/inputs/plan_s08.json" "$BASE/T" | grep -v "^source\|^output"
  $PY -I -B "$S/make_r20_script.py" "$S/r24_241_launch.sh.in" "$BASE/launch24.sh" "$S/s08_job.sh" "$S/s08_p1check.py" \
    "$BASE/inputs/plan_s08.json" | tail -1 | cut -c1-20
}
stage2() { # BASE LABEL
  local BASE=$1 L=$2
  echo "== $L: r24 launcher run"
  env CL968_T=$BASE/T CL968_B=$BASE/cl133 CL968_PY=$PY CL968_DFP=/tmp CL968_A_SHA=$(sha256sum "$BASE/T/h5/0.h5" | cut -c1-64) \
      CL968_T_OVERRIDE=$BASE/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=1 CL968_FIXED_OVERRIDE=$BASE/fixed_override.txt \
      bash "$BASE/launch24.sh" > "$BASE/launch24.out" 2>&1
  echo "launcher rc $?; $(grep -c '^ok   ' "$BASE/launch24.out") ok lines; $(grep -c '^BAD' "$BASE/launch24.out") BAD lines; $(grep -E '^(STOP|created)' "$BASE/launch24.out" | tr '\n' ' ')"
  for i in $(seq 1 90); do [ -e "$BASE/T/run_b/job_end.txt" ] && break; sleep 2; done
  echo "== $L: final outputs"
  for f in overrides.txt c0.out tpre.out build.rc tpost.out p2.out p1list.out p1.out bytes.out cmp.out cmp.rc x1.out job_stopped_at.txt job_end.txt; do
    [ -s "$BASE/T/run_b/$f" ] && { echo "-- $f"; grep -v ': OK$' "$BASE/T/run_b/$f" | cut -c1-200 | tail -40; }; done
  echo "-- build.err tail"; tail -3 "$BASE/T/run_b/build.err"
  echo "-- written outside run_b/h5_b/work_b/tmp since stage 1: $(find "$BASE/T" -newer "$BASE/launch24.sh" -not -path "$BASE/T/run_b*" -not -path "$BASE/T/h5_b*" -not -path "$BASE/T/work_b*" -not -path "$BASE/T/tmp*" -not -path "$BASE/T/inputs/s08_job.sh" -not -path "$BASE/T/inputs/s08_p1check.py" -not -path "$BASE/T/inputs/plan_s08.json" -not -path "$BASE/T/inputs" -not -path "$BASE/T" | wc -l)"
}
echo "== R1"; stage1 "$TOP/a"; stage2 "$TOP/a" R1
echo "== R2"; stage1 "$TOP/b"; touch "$TOP/b/T/PERTURB_B"; stage2 "$TOP/b" R2
echo "== R3"; stage1 "$TOP/c"; F=$(ls "$TOP/c/T/scenes/scenarios/" | head -1); printf 'x' >> "$TOP/c/T/scenes/scenarios/$F"
echo "one scene file under T/scenes changed by one byte after build 1"; stage2 "$TOP/c" R3
echo "== must-fail P1: R3 scene tables with R1 receipts"
$PY -I -B "$S/s08_p1check.py" "$TOP/a/T/inputs/s07_pull_sums.txt" "$TOP/a/T/run/pullsum.out" "$TOP/c/T/run_b/scenes_b_pre.txt" \
  "$TOP/c/T/run_b/scenes_b_post.txt" "$TOP/a/T/h5/build_receipt.json" "$TOP/a/T/h5_b/build_receipt.json" \
  "$TOP/a/T/inputs/plan_s07.json" "$TOP/a/T/inputs/plan_s08.json" 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
echo "s08_p1check rc $?"
echo "== R4: real launcher r24_241_launch.sh (digest $(sha256sum "$S/r24_241_launch.sh" | cut -c1-64))"
stage1 "$TOP/d" > /dev/null
echo "    /home/thsxw/cl968_h5rehearsal in this WSL before R4: $([ -e /home/thsxw/cl968_h5rehearsal ] && echo present || echo absent)"
env CL968_T_OVERRIDE=$TOP/d/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=1 bash "$S/r24_241_launch.sh" > "$TOP/d/real1.out" 2>&1
echo "(a) without fixed override: rc $?; BAD lines $(grep -c '^BAD' "$TOP/d/real1.out"); $(grep '^STOP' "$TOP/d/real1.out"); run_b exists: $([ -e "$TOP/d/T/run_b" ] && echo yes || echo no)"
env CL968_T=$TOP/d/T CL968_B=$TOP/d/cl133 CL968_PY=$PY CL968_DFP=/tmp CL968_T_OVERRIDE=$TOP/d/T CL968_DFP_OVERRIDE=/tmp \
    CL968_SLEEP_OVERRIDE=5 CL968_FIXED_OVERRIDE=$TOP/d/fixed_override.txt bash "$S/r24_241_launch.sh" > "$TOP/d/real2.out" 2>&1
echo "(b) with fixed override: rc $?; ok lines $(grep -c '^ok   ' "$TOP/d/real2.out"); BAD lines $(grep -c '^BAD' "$TOP/d/real2.out"); $(grep -E '^(STOP|job pid)' "$TOP/d/real2.out" | sed 's/[0-9]\{4,\}/N/g')"
for i in $(seq 1 30); do [ -e "$TOP/d/T/run_b/job_end.txt" ] && break; sleep 2; done
echo "    job_stopped_at: $(cut -d' ' -f1-3 "$TOP/d/T/run_b/job_stopped_at.txt" 2>&1); build.err: $(tail -1 "$TOP/d/T/run_b/build.err" | cut -c1-120)"
echo "    /home/thsxw/cl968_h5rehearsal in this WSL after R4 (b): $([ -e /home/thsxw/cl968_h5rehearsal ] && echo present || echo absent)"
env CL968_T_OVERRIDE=$TOP/d/T CL968_DFP_OVERRIDE=/tmp CL968_SLEEP_OVERRIDE=1 CL968_FIXED_OVERRIDE=$TOP/d/fixed_override.txt bash "$S/r24_241_launch.sh" > "$TOP/d/real3.out" 2>&1
echo "(c) second launcher rc $? ($(grep '^STOP' "$TOP/d/real3.out"))"
echo "== end; rehearsal dir kept at $TOP"
