#!/bin/bash
# v4 (CL999B supplement 03; supersedes pb243_job_v3.sh 849fa968): overlap20 runs pb_overlap20_v2.py over the
# directories on levels 1 and 2 under the 12-05 directory (the range of the 12-05 find -maxdepth 4), integers only;
# done_or_partial names the stage in its stop message (it used the first output path); controls C7, C7b, C8-C11.
# v3 (CL999B supplement 02; supersedes pb243_job_v2.sh 025c7a2e): stage overlap20 after list (item 7: entry names of
# the 12-05 directory against the checked list, two integers only); stage receipt243 after sums (items 6 and 8: digests
# and counts for the build receipt, list recording ids for the 241 manifest check); controls C6, C7, C8, N13. The list
# now reaches 243 as ciphertext and is decrypted by the launcher (item 3); this job reads inputs/list.csv as before.
# v2 (CL999B, after the first rehearsal run of pb243_job.sh 34157b2b): PB_FORCE_REDO_EXTRACT_K now also bypasses
# extract.done (rehearsal-only hook for the leftover stop); control N5 renamed so the filter does not drop its line.
# CL999B protected build, 243 job (launched detached by launch_243.sh: setsid nohup nice -n 19). Every write goes under
# $R. The same file runs the production build (PB_REHEARSAL=0) and the development rehearsal (PB_REHEARSAL=1: a 3-row
# development list in the place of the confirmation-side list, plus the controls stage). Stages, in order; each leaves
# $J/<stage>.done when it has finished and been checked; a rerun skips a done stage, and stops on a stage whose outputs
# exist without its .done marker (partial state: decided by the operator, never cleaned here):
#  pre       host identity (hostname, CPU, OS, interpreter and library versions), df of /mnt/disk1, stop below PB_MARGIN
#  list      pb_listcheck.py on $I/list.csv: digest = $I/expected_list_sha256.txt, header = $I/reference_header.csv,
#            data rows = PB_ROWS; FAIL = stop (nothing extracted)
#  overlap20 pb_overlap20_v2.py: directories on levels 1-2 under $OV20 (names only, links not followed) against the
#            list; integers only (printable by the 12-05 filter, distinct ids, overlaps)
#  allow     pb_allowlist_from_zips.py: shards of the listed recordings from the package central directories
#  extract   s05_extract.py once per recording (members of row k only); extract/<k>.done per recording; a recording
#            without .done whose target or .part files exist = stop (interrupted extraction; not cleaned here)
#  maps      the shared map tree copied to $R/maps with cp -a; snapshots S0 (before copy) and S1 (after) of the shared
#            tree with sha256 must be identical; copy must equal S1 (s06_treecmp.py same / copy)
#  taskb     enumerate_anchors_param_v1.py (Task B v3 copy) --split <list split value> --expected-recordings PB_ROWS
#  taskd     build_c_bound_lists_param_v1.py (Task D copy) --expected-rows <Task B run_result selected_anchor_count>
#  readers   readers_done.py over the two remaining DB readers, in order: enumerate_recordings_v1.py (independent
#            keys) then s05_drive.py (conversion, PYTHONHASHSEED=0, map root = the copy); receipt run/readers_done.json
#  coverage  coverage_v1.py: Task D copy rows (expected side read from the conversion list) against the independent
#            enumerator keys, both directions and order; any difference = stop (comparator receipt before any forward)
#  sums      sha256 of dataset_summary.pkl, dataset_mapping.pkl and every scenarios/*.pkl of the conversion output
#  receipt243 pb_receipt243.py: run/receipt243.json and run/list_recording_ids.json from existing outputs
#  delchk    cl965_delete_extracted.py --check-only with the readers receipt (nothing deleted in this job)
#  after     shared map tree snapshot S2 = S0; files newer than the job start in the shared dirs (information)
#  controls  rehearsal only: positive controls against the original development products and must-fail cases
# Production parameters are fixed below; PB_* variables are set by the launcher (rehearsal) and listed first in
# $J/params.txt. PB_FORCE_REDO_EXTRACT_K (rehearsal only) ignores extract/<k>.done for one k, to show the leftover stop.
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=${PB_R:?}
REH=${PB_REHEARSAL:?}
ROWS=${PB_ROWS:?}
MARGIN=${PB_MARGIN:-200000000000}
CP=$P/env/miniforge3/envs/convert_nuplan/bin/python
ENVP=$P/env/miniforge3/envs/convert_nuplan
T=$P/code/task_C_cross_stage_ledger_v1_0
M=$P/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0
Z=$P/data/raw/nuplan/zips
SNP=$P/repos/ScenarioNet
TB=$P/code/task_B_dev_manifest_2026-10-23_v3
OV20=$P/data/cache/gate_s_pilot_v0_1/published
ENTRY_SHA=550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae
I=$R/inputs; J=$R/run; MC=$R/maps/nuplan-maps-v1.0
mkdir -p "$J" || exit 9
cd "$J" || exit 9
stamp() { date '+%F %T.%N %z'; }
stopat() { echo "$1 $(stamp)" > job_stopped_at.txt; stamp > job_end.txt; exit 0; }
done_or_partial() { # $1 stage, $2... outputs: 0 = run it, 1 = already done
  [ -e "$1.done" ] && { echo "$1 skipped (done) $(stamp)" >> resume.txt; return 1; }
  local s=$1 p; shift; for p in "$@"; do [ -e "$p" ] && stopat "partial_$s: $p exists without $s.done"; done; return 0; }
ENV1=(env -i HOME="$HOME" PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
      OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1)
stamp >> job_start.txt
{ echo "PB_R=$R PB_REHEARSAL=$REH PB_ROWS=$ROWS PB_MARGIN=$MARGIN PB_FORCE_REDO_EXTRACT_K=${PB_FORCE_REDO_EXTRACT_K:-}"
  echo "job file sha256 $(sha256sum "$0" | cut -c1-64)"; } >> params.txt

# ---- pre (always runs; it only reads)
{ echo "== $(stamp)"; hostname; nproc; grep -m1 'model name' /proc/cpuinfo; uname -sr; grep '^PRETTY_NAME=' /etc/os-release
  "$CP" -I -B -c 'import sys, sqlite3, numpy; print("python", sys.version.split()[0], "sqlite", sqlite3.sqlite_version, "numpy", numpy.__version__)' 2>&1
  df -B1 /mnt/disk1; } >> pre.out 2>&1
AV=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' ')
echo "available $AV margin $MARGIN" >> pre.out
{ [ -n "$AV" ] && [ "$AV" -ge "$MARGIN" ]; } || stopat "pre: below margin"

# ---- list
if done_or_partial list; then
  nice -n 19 "$CP" -I -B "$I/pb_listcheck.py" "$I/list.csv" "$I/expected_list_sha256.txt" "$I/reference_header.csv" "$ROWS" > list.out 2>&1
  echo $? > list.rc
  grep -qx 'LISTCHECK VERDICT: PASS' list.out || stopat list
  stamp > list.done
fi

# ---- overlap20 (names of the entries of one directory only; nothing under it is opened)
if done_or_partial overlap20 overlap20.out; then
  nice -n 19 "$CP" -I -B "$I/pb_overlap20_v2.py" "$I/list.csv" "$OV20" > overlap20.out 2>&1
  echo $? > overlap20.rc
  grep -qx 'OVERLAP20 VERDICT: PASS' overlap20.out || stopat overlap20
  stamp > overlap20.done
fi

# ---- allow
if done_or_partial allow "$R/allow"; then
  nice -n 19 "$CP" -I -B "$I/pb_allowlist_from_zips.py" "$I/list.csv" "$Z" "$R/dbroot" "$R/allow" > allow.out 2>&1
  echo $? > allow.rc
  grep -qx 'ALLOWLIST VERDICT: PASS' allow.out || stopat allow
  stamp > allow.done
fi

# ---- extract (per recording)
if [ ! -e extract.done ] || [ -n "${PB_FORCE_REDO_EXTRACT_K:-}" ]; then
  mkdir -p extract "$R/dbroot"
  for k in $(cut -d' ' -f1 "$R/allow/members.txt" | sort -n -u); do
    awk -v k="$k" '$1 == k' "$R/allow/members.txt" > "extract/members_$k.txt"
    if [ -e "extract/$k.done" ] && [ "${PB_FORCE_REDO_EXTRACT_K:-}" != "$k" ]; then continue; fi
    while read -r _ m; do
      { [ -e "$R/dbroot/$m" ] || [ -e "$R/dbroot/$m.part" ]; } && stopat "extract: recording row $k has files without extract/$k.done (interrupted extraction)"
    done < "extract/members_$k.txt"
    nice -n 19 ionice -c2 -n7 "$CP" -I -B "$I/s05_extract.py" "$Z" "extract/members_$k.txt" "$R/dbroot" > "extract/$k.out" 2>&1
    echo $? > "extract/$k.rc"
    [ "$(cat "extract/$k.rc")" = 0 ] || stopat "extract: recording row $k rc $(cat "extract/$k.rc")"
    stamp > "extract/$k.done"
  done
  N1=$(wc -l < "$R/allow/members.txt"); N2=$(cat extract/*.out | grep -c '^member [0-9]*: ')
  echo "members planned $N1, member lines across recordings $N2" > extract.out
  [ "$N1" = "$N2" ] || [ -n "${PB_FORCE_REDO_EXTRACT_K:-}" ] || stopat "extract: count"
  stamp > extract.done
fi

# ---- maps
if done_or_partial maps "$R/maps"; then
  { [ -d "$M" ] && [ ! -L "$M" ]; } || stopat "maps: shared map root is not a directory"
  nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" snap_map0.txt --sha > snap_map0.out 2>&1 || stopat "maps: snap0"
  mkdir "$R/maps" && nice -n 19 cp -a "$M" "$R/maps/" > copy.out 2>&1; echo $? > copy.rc
  [ "$(cat copy.rc)" = 0 ] || stopat "maps: copy"
  nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" snap_map1.txt --sha > snap_map1.out 2>&1 || stopat "maps: snap1"
  nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$MC" snap_copy1.txt --sha > snap_copy1.out 2>&1 || stopat "maps: snapcopy"
  nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" same MAP-S0-S1 snap_map0.txt snap_map1.txt > maps_same.out 2>&1
  nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" copy MAP-COPY snap_map1.txt snap_copy1.txt > maps_copy.out 2>&1
  grep -qx 'MAP-S0-S1 VERDICT: PASS' maps_same.out || stopat "maps: shared tree changed"
  grep -qx 'MAP-COPY VERDICT: PASS' maps_copy.out || stopat "maps: copy differs"
  stamp > maps.done
fi

# ---- taskb
if done_or_partial taskb "$R/task_b"; then
  SPLITV=$(head -1 "$R/allow/split_value.txt")
  ( cd "$J" && "${ENV1[@]}" nice -n 19 "$CP" -B "$I/enumerate_anchors_param_v1.py" --allowlist "$R/allow/allowlist.csv" \
      --dev-split "$I/list.csv" --dbroot "$R/dbroot" --outdir "$R/task_b" --config "$TB/task_B_config.json" \
      --split "$SPLITV" --expected-recordings "$ROWS" ) > taskb.out 2> taskb.err
  echo $? > taskb.rc
  [ "$(cat taskb.rc)" = 0 ] || stopat "taskb: rc $(cat taskb.rc)"
  stamp > taskb.done
fi

# ---- taskd
if done_or_partial taskd "$R/rows"; then
  NB=$("$CP" -I -B "$I/pb_json_get.py" get "$R/task_b/run_result.json" selected_anchor_count) || stopat "taskd: Task B count"
  SB=$(sha256sum "$R/task_b/dev_anchors.csv" | cut -c1-64)
  echo "Task B selected_anchor_count $NB; dev_anchors.csv sha256 $SB" > taskd.in
  ( cd "$J" && "${ENV1[@]}" nice -n 19 "$CP" -B "$I/build_c_bound_lists_param_v1.py" --task-b-csv "$R/task_b/dev_anchors.csv" \
      --task-b-csv-sha256 "$SB" --dbroot "$R/dbroot" --smoke-output "$R/rows/smoke.cbound.json" \
      --dev-output "$R/rows/rows.cbound.json" --expected-rows "$NB" ) > taskd.out 2> taskd.err
  echo $? > taskd.rc
  [ "$(cat taskd.rc)" = 0 ] || stopat "taskd: rc $(cat taskd.rc)"
  stamp > taskd.done
fi

# ---- readers (enumerator, then conversion; receipt only after both succeed and the list bytes are unchanged)
if done_or_partial readers "$R/enum" "$R/out" readers_done.json readers_cmd.json; then
  mkdir -p "$R/enum" cwd xdg
  RS=$(sha256sum "$R/rows/rows.cbound.json" | cut -c1-64)
  "$CP" -I -B "$I/pb_json_get.py" cmdfile readers_cmd.json \
    "${ENV1[@]}" nice -n 19 "$CP" -B "$I/enumerate_recordings_v1.py" "$R/dbroot" "$R/allow/recordings.json" \
      "$I/anchor_grid_v1.json" "$TB/enumerate_dev_anchors.py" "$TB/task_B_config.json" "$R/enum/independent.json" \
    -- "${ENV1[@]}" PYTHONPATH="$SNP" PYTHONHASHSEED=0 XDG_DATA_HOME="$J/xdg" nice -n 19 "$CP" -B "$I/s05_drive.py" \
      --code-dir "$T" --expect-entry-sha "$ENTRY_SHA" --env-prefix "$ENVP" --list "$R/rows/rows.cbound.json" \
      --list-sha256 "$RS" --dbroot "$R/dbroot" --map-root "$MC" --output "$R/out" --runtime-root "$R/out/.runtime" \
      --allowed-root "$R" --report "$J/drive_report.json" || stopat "readers: command file"
  stamp > readers_start.txt
  ( cd "$J/cwd" && nice -n 19 "$CP" -I -B "$I/readers_done.py" "$R/allow/extracted_paths.txt" "$J/readers_done.json" "$J/readers_cmd.json" ) > readers.out 2> readers.err
  echo $? > readers.rc
  stamp > readers_end.txt
  [ "$(cat readers.rc)" = 0 ] || stopat "readers: rc $(cat readers.rc)"
  stamp > readers.done
fi

# ---- coverage
if done_or_partial coverage coverage.out; then
  RS=$(sha256sum "$R/rows/rows.cbound.json" | cut -c1-64)
  nice -n 19 "$CP" -B "$I/coverage_v1.py" "$R/rows/rows.cbound.json" "$RS" "$R/allow/recordings.json" "$R/enum/independent.json" "$I/anchor_grid_v1.json" > coverage.out 2>&1
  echo $? > coverage.rc
  [ "$(cat coverage.rc)" = 0 ] || stopat "coverage: rc $(cat coverage.rc)"
  "$CP" -I -B "$I/pb_json_get.py" lastjson readers.out identity_sha256 > identity_sha256.txt || stopat "coverage: identity digest"
  stamp > coverage.done
fi

# ---- sums
if done_or_partial sums scene_sums.txt; then
  ( cd "$R/out" && sha256sum dataset_summary.pkl dataset_mapping.pkl && find scenarios -maxdepth 1 -type f -name '*.pkl' -print0 | sort -z | xargs -0 sha256sum ) > scene_sums.txt 2> sums.err
  NS=$(grep -c ' scenarios/' scene_sums.txt); NR=$("$CP" -I -B "$I/pb_neg_fixtures.py" rowcount "$R/rows/rows.cbound.json")
  echo "scene files $NS; conversion rows $NR" > sums.out
  [ "$NS" = "$NR" ] || stopat "sums: scene count differs from rows"
  stamp > sums.done
fi

# ---- receipt243 (digests and counts for the build receipt; list recording ids for the 241 manifest check)
if done_or_partial receipt243 receipt243.json list_recording_ids.json; then
  nice -n 19 "$CP" -I -B "$I/pb_receipt243.py" "$I/list.csv" overlap20.out "$R/allow/extracted_paths.txt" scene_sums.txt \
    identity_sha256.txt coverage.out "$J" > receipt243.out 2>&1
  echo $? > receipt243.rc
  grep -qx 'RECEIPT243 VERDICT: PASS' receipt243.out || stopat receipt243
  stamp > receipt243.done
fi

# ---- delchk (check only: nothing is deleted by this job)
if done_or_partial delchk delete_check.json; then
  nice -n 19 "$CP" -I -B "$I/cl965_delete_extracted.py" --list "$R/allow/extracted_paths.txt" --root "$R/dbroot" --zip-dir "$Z" \
    --map-dir "$M" --readers-done "$J/readers_done.json" --check-only --out-json "$J/delete_check.json" > delchk.out 2>&1
  echo $? > delchk.rc
  [ "$(cat delchk.rc)" = 0 ] || stopat "delchk: rc $(cat delchk.rc)"
  stamp > delchk.done
fi

# ---- after (information; the shared map tree must be unchanged)
if [ ! -e after.done ]; then
  nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" snap_map2.txt --sha > snap_map2.out 2>&1
  nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" same MAP-S0-S2 snap_map0.txt snap_map2.txt > maps_after.out 2>&1
  { for d in "$M" "$T" "$SNP" "$Z" "$TB"; do
      echo "-- newer than job start in $d: $(find "$d" -newer job_start.txt 2>/dev/null | wc -l)"; done; } > newer_after.txt 2>&1
  grep -qx 'MAP-S0-S2 VERDICT: PASS' maps_after.out || stopat "after: shared map tree changed during the job"
  stamp > after.done
fi

# ---- controls (rehearsal only)
if [ "$REH" = 1 ] && [ ! -e controls.done ]; then
  C=$R/controls; mkdir -p "$C"
  PY=(nice -n 19 "$CP" -I -B)
  ctl() { local name=$1 want=$2; shift 2; "$@" > "$C/$name.out" 2>&1; local rc=$?
    if { [ "$want" = 0 ] && [ $rc = 0 ]; } || { [ "$want" = F ] && [ $rc != 0 ]; }; then v=PASS; else v=FAIL; fi
    echo "CONTROL $name: rc $rc, wanted $([ "$want" = 0 ] && echo 0 || echo nonzero), $v" >> controls.out; }
  : > controls.out
  # positive controls
  ctl C1_members 0 "${PY[@]}" "$I/pb_rows_compare.py" members "$P/cl968_rehearsal/inputs/s05_members.txt" "$R/allow/members.txt"
  ctl C1b_manifest 0 "${PY[@]}" "$I/pb_rows_compare.py" manifest "$P/cl965_stage2/a1/recordings.json" "$R/allow/recordings.json"
  ctl C2_taskb 0 "${PY[@]}" "$I/pb_rows_compare.py" taskb "$P/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1/dev_anchors.csv" "$R/task_b/dev_anchors.csv"
  ctl C3_taskd 0 "${PY[@]}" "$I/pb_rows_compare.py" cbound "$P/cl968_rehearsal/inputs/s05_rows.json" "$R/rows/rows.cbound.json"
  "${PY[@]}" "$I/s05_compare.py" --rows "$R/rows/rows.cbound.json" --out "$R/out" --dev "$P/cl968_rehearsal/out_h0_a" --report "$C/compare_out_vs_h0a.json" > "$C/C4_scenes.out" 2>&1
  echo "C4 (information) $(grep -m1 '^main comparison:' "$C/C4_scenes.out")" >> controls.out
  ( cd "$P/cl968_rehearsal/out_h0_a" && find scenarios -maxdepth 1 -type f -name '*.pkl' -print0 | sort -z | xargs -0 sha256sum ) > "$C/h0a_scene_sums.txt" 2>&1
  ctl C4b_scene_bytes 0 cmp "$C/h0a_scene_sums.txt" <(grep ' scenarios/' scene_sums.txt)
  echo "identity_sha256 $(cat identity_sha256.txt) (CL965 A1: 16c9e55b113efacd408b25214eebab8faa9abe44f0e139d1cdae65576a7554d7)" >> controls.out
  ctl C5_identity 0 test "$(cat identity_sha256.txt)" = 16c9e55b113efacd408b25214eebab8faa9abe44f0e139d1cdae65576a7554d7
  # must-fail cases (each one field wrong)
  N=$C/neg; mkdir -p "$N"
  printf '%064d\n' 0 > "$N/wrong_sha.txt"
  ctl N1_list_wrong_digest F "${PY[@]}" "$I/pb_listcheck.py" "$I/list.csv" "$N/wrong_sha.txt" "$I/reference_header.csv" "$ROWS"
  { head -1 "$I/list.csv" | sed 's/^split,/splitX,/'; tail -n +2 "$I/list.csv"; } > "$N/list_header.csv"
  sha256sum "$N/list_header.csv" | cut -c1-64 > "$N/list_header_sha.txt"
  ctl N2_list_wrong_header F "${PY[@]}" "$I/pb_listcheck.py" "$N/list_header.csv" "$N/list_header_sha.txt" "$I/reference_header.csv" "$ROWS"
  ctl N3_list_wrong_rows F "${PY[@]}" "$I/pb_listcheck.py" "$I/list.csv" "$I/expected_list_sha256.txt" "$I/reference_header.csv" "$((ROWS + 1))"
  "$CP" -I -B "$I/pb_neg_fixtures.py" shards "$I/list.csv" "$N/list_shards.csv"
  ctl N4_allow_db_shards F "${PY[@]}" "$I/pb_allowlist_from_zips.py" "$N/list_shards.csv" "$Z" "$R/dbroot" "$N/allow_shards"
  SPLITV=$(head -1 "$R/allow/split_value.txt")
  ctl N5_taskb_wrong_subset_value F "${ENV1[@]}" nice -n 19 "$CP" -B "$I/enumerate_anchors_param_v1.py" --allowlist "$R/allow/allowlist.csv" \
      --dev-split "$I/list.csv" --dbroot "$R/dbroot" --outdir "$N/taskb_split" --config "$TB/task_B_config.json" --split "${SPLITV}X" --expected-recordings "$ROWS"
  ctl N6_taskb_wrong_count F "${ENV1[@]}" nice -n 19 "$CP" -B "$I/enumerate_anchors_param_v1.py" --allowlist "$R/allow/allowlist.csv" \
      --dev-split "$I/list.csv" --dbroot "$R/dbroot" --outdir "$N/taskb_count" --config "$TB/task_B_config.json" --split "$SPLITV" --expected-recordings "$((ROWS + 1))"
  NB=$("$CP" -I -B "$I/pb_json_get.py" get "$R/task_b/run_result.json" selected_anchor_count)
  SB=$(sha256sum "$R/task_b/dev_anchors.csv" | cut -c1-64)
  ctl N7_taskd_wrong_rows F "${ENV1[@]}" nice -n 19 "$CP" -B "$I/build_c_bound_lists_param_v1.py" --task-b-csv "$R/task_b/dev_anchors.csv" \
      --task-b-csv-sha256 "$SB" --dbroot "$R/dbroot" --smoke-output "$N/smoke_rows.json" --dev-output "$N/dev_rows.json" --expected-rows "$((NB + 1))"
  "$CP" -I -B "$I/pb_neg_fixtures.py" rowsminus1 "$R/rows/rows.cbound.json" "$N/rows_minus1.json"
  ctl N8_coverage_missing_row F nice -n 19 "$CP" -B "$I/coverage_v1.py" "$N/rows_minus1.json" "$(sha256sum "$N/rows_minus1.json" | cut -c1-64)" "$R/allow/recordings.json" "$R/enum/independent.json" "$I/anchor_grid_v1.json"
  head -n -1 "$R/allow/extracted_paths.txt" > "$N/paths_minus1.txt"
  ctl N9_delete_other_list F "${PY[@]}" "$I/cl965_delete_extracted.py" --list "$N/paths_minus1.txt" --root "$R/dbroot" --zip-dir "$Z" \
      --map-dir "$M" --readers-done "$J/readers_done.json" --check-only --out-json "$N/delete_other.json"
  # supplement 02: list ciphertext (item 3) and overlap20 counter (item 7)
  ctl C6_list_decrypt_again 0 bash -c 'bash "$1" "$2" "$3" "$4" "$5" && "$6" -I -B "$7" "$5" "$8" "$9" "${10}"' _ \
    "$I/pb_list_decrypt.sh" "$R/transfer/key.pem" "$I/listkey.enc" "$I/list.enc" "$N/list_again.csv" "$CP" "$I/pb_listcheck.py" \
    "$I/expected_list_sha256.txt" "$I/reference_header.csv" "$ROWS"
  cp "$I/list.enc" "$N/list_flip.enc"; X=$(od -An -tu1 -j 5 -N1 "$N/list_flip.enc" | tr -d ' ')
  printf "$(printf '\\%03o' $(( (X + 1) % 256 )))" | dd of="$N/list_flip.enc" bs=1 seek=5 conv=notrunc status=none
  ctl N13_list_cipher_one_byte F bash -c 'bash "$1" "$2" "$3" "$4" "$5" && "$6" -I -B "$7" "$5" "$8" "$9" "${10}"' _ \
    "$I/pb_list_decrypt.sh" "$R/transfer/key.pem" "$I/listkey.enc" "$N/list_flip.enc" "$N/list_flip.csv" "$CP" "$I/pb_listcheck.py" \
    "$I/expected_list_sha256.txt" "$I/reference_header.csv" "$ROWS"
  [ "$(head -1 "$I/list.csv" | cut -d, -f4)" = recording_id ] && mkdir -p "$N/ov20_one/$(sed -n 2p "$I/list.csv" | cut -d, -f4)" "$N/ov20_one/not_a_recording" "$N/ov20_none/not_a_recording"
  # supplement 03: pb_overlap20_v2.py on synthetic trees (LR = a listed recording id; others are not recording ids)
  LR=$(sed -n 2p "$I/list.csv" | cut -d, -f4)
  [ "$(head -1 "$I/list.csv" | cut -d, -f4)" = recording_id ] && mkdir -p "$N/ov2_l2/a_dir/$LR" "$N/ov2_l2/not_a_recording" \
    "$N/ov2_deep/a/b/$LR" "$N/ov2_filt/x_split_x/$LR" "$N/ov2_link" && ln -s "$N/ov2_l2/a_dir" "$N/ov2_link/lnk"
  ctl C7_overlap20_finds_one 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 2; overlap 1; level 1 dirs 2; level 2 dirs 0;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov20_one"
  ctl C7b_overlap20_level2_finds_one 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 3; overlap 1; level 1 dirs 2; level 2 dirs 1;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_l2"
  ctl C8_overlap20_finds_none 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 1; overlap 0;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov20_none"
  ctl C9_overlap20_level3_not_counted 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 2; overlap 0;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_deep"
  ctl C10_overlap20_hidden_path 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "; overlap of those with the list 0; overlap of the not printable shaped entries with the list 1;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_filt"
  ctl C11_overlap20_link_not_followed 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 0; overlap 0;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_link"
  echo "controls PASS $(grep -c ', PASS$' controls.out) FAIL $(grep -c ', FAIL$' controls.out)" >> controls.out
  stamp > controls.done
fi
stamp > job_end.txt
echo JOB_DONE >> job_end.txt
