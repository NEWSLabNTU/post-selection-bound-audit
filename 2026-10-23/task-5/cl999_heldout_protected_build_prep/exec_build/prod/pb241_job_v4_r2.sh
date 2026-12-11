#!/bin/bash
# v4_r2 (supersedes pb241_job_v4.sh 52597c93, never sent): the writer-receipt INFO pattern now allows digits in key
# names (it missed h5_limit_bytes).
# v4 (CL999B supplement 04; supersedes pb241_job_v3.sh 99aad653): the plan stage runs pb_make_plan_v2.py with
# --limit-bytes $PB_LIMIT_BYTES (required; the writer's logical limit, H5 limit and reservation); controls P3 (v2 at
# 40000000000 byte-equal to v1, manifest equal to the r3 manifest at PB_R3_REF), P4 (40e9 vs 80e9: plans differ in
# limit_bytes only), P5 (the build plans carry PB_LIMIT_BYTES), N17-N21 (missing or non-positive-integer limit refused,
# nothing written); INFO lines: limit fields of the writer receipt, plan keys that differ from the r3 plan.
# v3 (CL999B supplement 03; supersedes pb241_job_v2.sh c6a18135): done_or_partial names the stage in its stop
# message (it used the first output path); nothing else changed.
# v2 (CL999B supplement 02; supersedes pb241_job.sh 9de2e8ec): pull also takes run/receipt243.json,
# run/list_recording_ids.json and run/coverage.out; stage mcheck after plan (item 6); elig runs the parameterised copy
# protected_eligibility_param_v1.py with the 0.h5 digest of the two equal builds (item 1); stage receipt after elig writes
# receipt/build_receipt_cl999b.json (item 8); controls P1, P2, N13-N16; PB_FORCE_REDO=<stage> (rehearsal hook) ignores
# that stage's .done marker to show the partial-state stop.
# CL999B protected build, 241 job (launched detached by launch_241.sh: setsid nohup nice -n 19). Every write goes under
# $T. One machine writes the H5 (this one); a rerun skips stages with a .done marker and stops on partial outputs.
# Stages (markers and outputs in $J = $T/run):
#  pre    host identity (hostname, CPU, OS, interpreter, h5py, numpy), df /home, stop below PB_MARGIN
#  pull   rsync from 243 (243 side nice -n 19 ionice -c2 -n7; key ~/.ssh/id_pull243) of out/scenarios,
#         out/dataset_summary.pkl, out/dataset_mapping.pkl into scenes/, and rows/rows.cbound.json, run/scene_sums.txt,
#         run/identity_sha256.txt into from243/; then sha256sum -c of scene_sums.txt inside scenes/ and file count
#  plan   pb_make_plan_v2.py --limit-bytes $PB_LIMIT_BYTES: manifest.json, plan_a.json (h5/), plan_b.json (h5_b/)
#  c0     sha256 of the CL133 files used in place (inputs/s07_cl133_sums.txt); stop on mismatch
#  builda, buildb  run_cl133_b1.py with plan_a / plan_b, launched as in CL968 s08_job.sh (same env, nice, cwd = work)
#  bytes  sha256 and cmp of every file of h5/ and h5_b/; 0.h5 and provenance.jsonl must be SAME
#  elig   protected_eligibility.py (unchanged, CL965) on h5/0.h5: rows from 243, scene sums, the independent identity
#         digest from 243; registered eligibility and counts sources passed by environment, digest-checked inside;
#         prints aggregate counts only; the safe projection (key, qualified) goes to safe/safe_keys.json
#  controls (PB_REHEARSAL=1): N10 one byte changed in a copy of 0.h5 -> the bytes comparison must say DIFFERENT;
#         N11 eligibility with a wrong identity digest -> must refuse; h5 digest vs CL968 1033df33 (information)
set -u
export LC_ALL=C
T=${PB_T:?}
REH=${PB_REHEARSAL:?}
SRC243=${PB_SRC243:?}
MARGIN=${PB_MARGIN:-100000000000}
LIMIT=${PB_LIMIT_BYTES:?}
B=/home/thsxw/cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PLAN_SHA133=d64482cc81ac891d14fe4eb76c9cdf8f50dde91e842139afa7c1de76062d1567
I=$T/inputs; J=$T/run; S=$T/scenes; F=$T/from243
mkdir -p "$J" "$T/tmp" || exit 9
cd "$J" || exit 9
stamp() { date '+%F %T.%N %z'; }
stopat() { echo "$1 $(stamp)" > job_stopped_at.txt; stamp > job_end.txt; exit 0; }
done_or_partial() { [ -e "$1.done" ] && [ "${PB_FORCE_REDO:-}" != "$1" ] && { echo "$1 skipped (done) $(stamp)" >> resume.txt; return 1; }
  local s=$1 p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$s: $p exists without $s.done"; done; return 0; }
CK=(env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR="$T/tmp" nice -n 19 ionice -c2 -n7 "$PY" -I -B)
stamp >> job_start.txt
MODE=$([ "$REH" = 1 ] && echo rehearsal || echo production)
{ echo "PB_T=$T PB_REHEARSAL=$REH PB_SRC243=$SRC243 PB_MARGIN=$MARGIN PB_FORCE_REDO=${PB_FORCE_REDO:-} PB_R1_REF=${PB_R1_REF:-} PB_R3_REF=${PB_R3_REF:-} PB_LIMIT_BYTES=$LIMIT"; echo "job file sha256 $(sha256sum "$0" | cut -c1-64)"; } >> params.txt

# ---- pre
{ echo "== $(stamp)"; hostname; nproc; grep -m1 'model name' /proc/cpuinfo; uname -sr; grep '^PRETTY_NAME=' /etc/os-release
  "$PY" -I -B -c 'import sys, h5py, numpy; print("python", sys.version.split()[0], "h5py", h5py.__version__, "hdf5", h5py.version.hdf5_version, "numpy", numpy.__version__)' 2>&1
  nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>&1; df -B1 /home; } >> pre.out 2>&1
AV=$(df -B1 --output=avail /home | tail -1 | tr -d ' ')
echo "available $AV margin $MARGIN" >> pre.out
{ [ -n "$AV" ] && [ "$AV" -ge "$MARGIN" ]; } || stopat "pre: below margin"

# ---- pull
if done_or_partial pull "$S" "$F"; then
  mkdir "$S" "$F" || stopat "pull: mkdir"
  SSHCMD="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10"
  RP="nice -n 19 ionice -c2 -n7 rsync"
  stamp > pull_start.txt
  RC=0
  for p in out/scenarios out/dataset_summary.pkl out/dataset_mapping.pkl; do
    nice -n 19 rsync -a --stats --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$SRC243/$p" "$S/" >> pull.out 2>&1 < /dev/null || RC=1; done
  for p in rows/rows.cbound.json run/scene_sums.txt run/identity_sha256.txt run/receipt243.json run/list_recording_ids.json run/coverage.out; do
    nice -n 19 rsync -a --stats --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$SRC243/$p" "$F/" >> pull.out 2>&1 < /dev/null || RC=1; done
  stamp > pull_end.txt
  [ $RC = 0 ] || stopat "pull: rsync"
  ( cd "$S" && sha256sum -c "$F/scene_sums.txt" ) > pullsum.out 2>&1; RC=$?
  NF=$(find "$S" -type f | wc -l); NX=$(wc -l < "$F/scene_sums.txt")
  echo "sha256sum -c rc $RC; OK lines $(grep -c ': OK$' pullsum.out); files under scenes $NF; sums lines $NX" >> pullsum.out
  { [ $RC -eq 0 ] && [ "$NF" -eq "$NX" ]; } || stopat "pull: digest or count mismatch"
  stamp > pull.done
fi

# ---- plan
if done_or_partial plan "$I/plan"; then
  "${CK[@]}" "$I/pb_make_plan_v2.py" "$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T" "$I/plan" \
    --limit-bytes "$LIMIT" > plan.out 2>&1 || stopat plan
  stamp > plan.done
fi

# ---- mcheck (supplement 02 item 6: the writer's input manifest against the checked list and the 243 scene sums)
if done_or_partial mcheck mcheck.out; then
  "${CK[@]}" "$I/pb_manifest_check.py" "$I/plan/manifest.json" "$F/list_recording_ids.json" "$F/scene_sums.txt" > mcheck.out 2>&1 || stopat mcheck
  stamp > mcheck.done
fi

# ---- c0
( cd "$B" && sha256sum -c "$I/s07_cl133_sums.txt" ) > c0.out 2>&1 || stopat "c0: CL133 file digest mismatch"

# ---- builds (as in CL968 s08_job.sh)
build() { local tag=$1 h5=$2 work=$3
  if done_or_partial "build$tag" "$T/$h5" "$T/$work"; then
    mkdir -p "$T/$work" && cd "$T/$work" || stopat "build$tag: work dir"
    local PL=$I/plan/plan_$tag.json PS; PS=$(sha256sum "$PL" | cut -c1-64)
    stamp > "$J/build${tag}_start.txt"
    /usr/bin/time -v env -i HOME=$HOME PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
      NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
      MPLCONFIGDIR=$T/$work/mpl XDG_CACHE_HOME=$T/$work/cache TMPDIR=$T/$work/tmp NUMBA_CACHE_DIR=$T/$work/numba \
      nice -n 19 $PY -I -B $B/code/run_cl133_b1.py "$PL" "$PS" > "$J/build$tag.out" 2> "$J/build$tag.err"
    local rc=$?; cd "$J"; stamp > "build${tag}_end.txt"; echo "build rc $rc" > "build$tag.rc"
    [ $rc = 0 ] || stopat "build$tag: rc $rc"
    stamp > "build$tag.done"
  fi; }
build a h5 work
build b h5_b work_b

# ---- bytes
cmpdirs() { local A=$1 Bd=$2 f a b v
  echo "files in A: $(ls "$A" | tr '\n' ' ')"; echo "files in B: $(ls "$Bd" | tr '\n' ' ')"
  for f in $( (ls "$A"; ls "$Bd") | sort -u); do
    a=$(sha256sum "$A/$f" 2>/dev/null | cut -c1-64); b=$(sha256sum "$Bd/$f" 2>/dev/null | cut -c1-64)
    if [ -z "$a" ] || [ -z "$b" ]; then v="ONLY IN ONE"; elif cmp -s "$A/$f" "$Bd/$f"; then v=SAME; else v=DIFFERENT; fi
    echo "BYTES $f: $v; size $(stat -c %s "$A/$f" 2>/dev/null) / $(stat -c %s "$Bd/$f" 2>/dev/null); sha ${a:-none} / ${b:-none}"
  done; }
if done_or_partial bytes; then
  cmpdirs "$T/h5" "$T/h5_b" > bytes.out 2>&1
  grep -q '^BYTES 0.h5: SAME;' bytes.out && grep -q '^BYTES provenance.jsonl: SAME;' bytes.out || stopat "bytes: 0.h5 or provenance.jsonl differ"
  stamp > bytes.done
fi

# ---- elig
if done_or_partial elig "$T/safe"; then
  mkdir "$T/safe"
  ID=$(head -c 64 "$F/identity_sha256.txt")
  H5A=$(sha256sum "$T/h5/0.h5" | cut -c1-64); H5B=$(sha256sum "$T/h5_b/0.h5" | cut -c1-64)
  [ "$H5A" = "$H5B" ] || stopat "elig: the two builds' 0.h5 differ"
  echo "h5 sha256 $(sha256sum "$T/h5/0.h5" | cut -c1-64); CL968 rehearsal H5 1033df33aa6356b183a4e56bb66104229ea5eff9b3ea85e0629ff36cdd453d19" > h5sha.out
  ( cd "$I" && env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \
      REGISTERED_ELIGIBILITY_SOURCE="$(base64 -w0 "$I/eligibility_v1_0_1.py")" REGISTERED_COUNTS_SOURCE="$(base64 -w0 "$I/registered_counts.py")" \
      nice -n 19 "$PY" -B "$I/protected_eligibility_param_v1.py" "$I/anchor_grid_v1.json" "$F/rows.cbound.json" "$F/scene_sums.txt" "$S" \
      "$T/h5/0.h5" - - "$ID" "$T/safe/safe_keys.json" "$H5A" ) > elig.out 2> elig.err
  echo $? > elig.rc
  [ "$(cat elig.rc)" = 0 ] || stopat "elig: rc $(cat elig.rc)"
  "$PY" -I -B "$I/pb_projection_fields.py" "$T/safe/safe_keys.json" >> elig.out 2>&1
  stamp > elig.done
fi

# ---- receipt (supplement 02 item 8: existing outputs and file digests only)
if done_or_partial receipt "$T/receipt"; then
  "$PY" -I -B "$I/pb_build_receipt.py" build "$MODE" "$T" "$J" "$B/code/base_dataset_provenance_cl133.py" \
    "$T/receipt/build_receipt_cl999b.json" > receipt.out 2>&1 || stopat receipt
  "$PY" -I -B "$I/pb_build_receipt.py" check "$T/receipt/build_receipt_cl999b.json" > receipt_check.out 2>&1 || stopat "receipt: check"
  stamp > receipt.done
fi

# ---- controls (rehearsal only)
if [ "$REH" = 1 ] && [ ! -e controls.done ]; then
  : > controls.out
  H5R=$(sha256sum "$T/h5/0.h5" | cut -c1-64); ID=$(head -c 64 "$F/identity_sha256.txt")
  N=$T/neg; mkdir -p "$N/a" "$N/b"
  cp "$T/h5/0.h5" "$N/a/0.h5"; cp "$T/h5/0.h5" "$N/b/0.h5"
  SZ=$(stat -c %s "$N/b/0.h5"); OFF=$((SZ / 2)); X=$(od -An -tu1 -j "$OFF" -N1 "$N/b/0.h5" | tr -d ' ')
  printf "$(printf '\\%03o' $(( (X + 1) % 256 )))" | dd of="$N/b/0.h5" bs=1 seek="$OFF" conv=notrunc status=none
  cmpdirs "$N/a" "$N/b" > "$N/n10.out" 2>&1
  if grep -q '^BYTES 0.h5: DIFFERENT;' "$N/n10.out"; then v=PASS; else v=FAIL; fi
  echo "CONTROL N10_bytes_one_byte_changed: $(grep '^BYTES 0.h5' "$N/n10.out" | cut -d';' -f1), wanted DIFFERENT, $v" >> controls.out
  ( cd "$I" && env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \
      REGISTERED_ELIGIBILITY_SOURCE="$(base64 -w0 "$I/eligibility_v1_0_1.py")" REGISTERED_COUNTS_SOURCE="$(base64 -w0 "$I/registered_counts.py")" \
      nice -n 19 "$PY" -B "$I/protected_eligibility_param_v1.py" "$I/anchor_grid_v1.json" "$F/rows.cbound.json" "$F/scene_sums.txt" "$S" \
      "$T/h5/0.h5" - - "$(printf '%064d' 0)" "$N/safe_wrong.json" "$H5R" ) > "$N/n11.out" 2>&1; rc=$?
  if [ $rc != 0 ] && [ ! -e "$N/safe_wrong.json" ]; then v=PASS; else v=FAIL; fi
  echo "CONTROL N11_elig_wrong_identity: rc $rc, projection written $([ -e "$N/safe_wrong.json" ] && echo yes || echo no), wanted nonzero and no, $v" >> controls.out
  # supplement 02 item 1: the copy against the unchanged original (same H5, which equals 1033df33 in the rehearsal)
  ( cd "$I" && env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \
      REGISTERED_ELIGIBILITY_SOURCE="$(base64 -w0 "$I/eligibility_v1_0_1.py")" REGISTERED_COUNTS_SOURCE="$(base64 -w0 "$I/registered_counts.py")" \
      nice -n 19 "$PY" -B "$I/protected_eligibility.py" "$I/anchor_grid_v1.json" "$F/rows.cbound.json" "$F/scene_sums.txt" "$S" \
      "$T/h5/0.h5" - - "$ID" "$N/orig_safe_keys.json" ) > "$N/orig.out" 2> "$N/orig.err"; rc=$?
  if [ $rc = 0 ] && cmp -s "$N/orig_safe_keys.json" "$T/safe/safe_keys.json" && [ "$(head -1 "$N/orig.out")" = "$(head -1 elig.out)" ]; then v=PASS; else v=FAIL; fi
  echo "CONTROL P1_elig_copy_equals_original: original rc $rc, projection and count line equal, $v" >> controls.out
  if [ -n "${PB_R1_REF:-}" ] && cmp -s "$PB_R1_REF/safe/safe_keys.json" "$T/safe/safe_keys.json" && [ "$(head -1 "$PB_R1_REF/run/elig.out")" = "$(head -1 elig.out)" ]; then v=PASS; else v=FAIL; fi
  echo "CONTROL P2_elig_copy_equals_first_rehearsal: projection and count line equal to the earlier rehearsal, $v" >> controls.out
  HX=$("$PY" -I -B "$I/pb_neg_fixtures241.py" hexflip "$H5R")
  ( cd "$I" && env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= \
      REGISTERED_ELIGIBILITY_SOURCE="$(base64 -w0 "$I/eligibility_v1_0_1.py")" REGISTERED_COUNTS_SOURCE="$(base64 -w0 "$I/registered_counts.py")" \
      nice -n 19 "$PY" -B "$I/protected_eligibility_param_v1.py" "$I/anchor_grid_v1.json" "$F/rows.cbound.json" "$F/scene_sums.txt" "$S" \
      "$T/h5/0.h5" - - "$ID" "$N/safe_wrong_h5.json" "$HX" ) > "$N/n13.out" 2>&1; rc=$?
  if [ $rc != 0 ] && [ ! -e "$N/safe_wrong_h5.json" ]; then v=PASS; else v=FAIL; fi
  echo "CONTROL N13_elig_h5_param_one_hex_changed: rc $rc, projection written $([ -e "$N/safe_wrong_h5.json" ] && echo yes || echo no), wanted nonzero and no, $v" >> controls.out
  # supplement 02 item 6: manifest check must refuse a foreign recording and a changed scene digest
  "$PY" -I -B "$I/pb_neg_fixtures241.py" manifest_rec "$I/plan/manifest.json" "$N/manifest_rec.json"
  "${CK[@]}" "$I/pb_manifest_check.py" "$N/manifest_rec.json" "$F/list_recording_ids.json" "$F/scene_sums.txt" > "$N/n14.out" 2>&1; rc=$?
  echo "CONTROL N14_mcheck_foreign_recording: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)" >> controls.out
  "$PY" -I -B "$I/pb_neg_fixtures241.py" manifest_sha "$I/plan/manifest.json" "$N/manifest_sha.json"
  "${CK[@]}" "$I/pb_manifest_check.py" "$N/manifest_sha.json" "$F/list_recording_ids.json" "$F/scene_sums.txt" > "$N/n15.out" 2>&1; rc=$?
  echo "CONTROL N15_mcheck_scene_digest_changed: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)" >> controls.out
  # supplement 02 item 8: the receipt check must refuse a receipt without one field
  "$PY" -I -B "$I/pb_neg_fixtures241.py" receipt_drop "$T/receipt/build_receipt_cl999b.json" h5_sha256 "$N/receipt_drop.json"
  "$PY" -I -B "$I/pb_build_receipt.py" check "$N/receipt_drop.json" > "$N/n16.out" 2>&1; rc=$?
  echo "CONTROL N16_receipt_missing_field: rc $rc, wanted nonzero, $([ $rc != 0 ] && echo PASS || echo FAIL)" >> controls.out
  # supplement 04 item 2: the plan generator v2 and its --limit-bytes argument (same arguments and output path for every
  # run, outputs moved aside between runs, so the embedded manifest path is the same)
  P=$N/plan; mkdir -p "$P"
  G=("$F/rows.cbound.json" "$F/scene_sums.txt" "$I/plan_cl133_b1.json" "$PLAN_SHA133" "$T")
  "${CK[@]}" "$I/pb_make_plan.py" "${G[@]}" "$P/x" > "$P/v1.out" 2>&1 && mv "$P/x" "$P/x_v1"
  "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/x" --limit-bytes 40000000000 > "$P/v2_40.out" 2>&1 && mv "$P/x" "$P/x_40"
  "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/x" --limit-bytes 80000000000 > "$P/v2_80.out" 2>&1 && mv "$P/x" "$P/x_80"
  ok=1; for f in manifest.json plan_a.json plan_b.json; do cmp -s "$P/x_v1/$f" "$P/x_40/$f" || ok=0; done
  cmp -s "$P/x_40/manifest.json" "${PB_R3_REF:-/nonexistent}/inputs/plan/manifest.json" || ok=0
  echo "CONTROL P3_plan_v2_40e9_equals_v1: manifest, plan_a, plan_b byte-equal to v1, manifest equal to r3, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out
  ok=1; cmp -s "$P/x_40/manifest.json" "$P/x_80/manifest.json" || ok=0
  for t in a b; do "$PY" -I -B "$I/pb_plan_compare.py" keys "$P/x_40/plan_$t.json" "$P/x_80/plan_$t.json" limit_bytes >> "$P/p4.out" 2>&1 || ok=0; done
  echo "CONTROL P4_plan_80e9_differs_in_limit_only: manifest equal, both plans differ in limit_bytes only, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out
  ok=1; for t in a b; do [ "$("$PY" -I -B "$I/pb_plan_compare.py" get "$I/plan/plan_$t.json" limit_bytes)" = "PLANCMP limit_bytes $LIMIT" ] || ok=0; done
  echo "CONTROL P5_build_plans_carry_limit: plan_a and plan_b limit_bytes = $LIMIT, $([ $ok = 1 ] && echo PASS || echo FAIL)" >> controls.out
  negp() { local name=$1; shift; "${CK[@]}" "$I/pb_make_plan_v2.py" "${G[@]}" "$P/$name" "$@" > "$P/$name.out" 2>&1; local rc=$?
    if [ $rc != 0 ] && [ ! -e "$P/$name" ]; then v=PASS; else v=FAIL; fi
    echo "CONTROL $name: rc $rc, output written $([ -e "$P/$name" ] && echo yes || echo no), wanted nonzero and no, $v" >> controls.out; }
  negp N17_plan_limit_missing
  negp N18_plan_limit_zero --limit-bytes 0
  negp N19_plan_limit_exponent --limit-bytes 8e10
  negp N20_plan_limit_negative --limit-bytes -80000000000
  negp N21_plan_limit_no_value --limit-bytes
  echo "INFO writer receipt limit fields: $(grep -o '"[a-z0-9_]*\(limit\|reserv\)[a-z0-9_]*": *[0-9]*' "$T/h5/build_receipt.json" | tr '\n' ' ')" >> controls.out
  echo "INFO plan_a keys differing from r3: $("$PY" -I -B "$I/pb_plan_compare.py" keys "${PB_R3_REF:-/nonexistent}/inputs/plan/plan_a.json" "$I/plan/plan_a.json" - 2>&1)" >> controls.out
  echo "controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)" >> controls.out
  stamp > controls.done
fi
{ echo "== after $(stamp)"; df -B1 /home; du -sb "$T"; } > post.out 2>&1
stamp > job_end.txt
echo JOB_DONE >> job_end.txt
