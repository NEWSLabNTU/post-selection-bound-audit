#!/bin/bash
# CL968 supplement 06 job, launched detached on 243 by round 15 (setsid nohup nice -n 19). Every write goes under $R.
# Steps:
#  0 precondition: the supplement 05 dbroot still holds exactly the 4 planned members (s05_p1_check.py, read-only)
#  1 snapshot of the shared map tree M at every depth with sha256 (S0)
#  2 copy M to $R/maps/nuplan-maps-v1.0 with cp -a (supplement 06 item 1)
#  3 snapshots S1 (M) and C1 (copy), both with sha256; S06-P3 = S0 vs S1 identical; COPY = S1 vs C1 same entries,
#    sizes and sha256; stop unless both PASS
#  4 snapshot of the dev scene dir (D0, no sha256) and the supplement 05 style snapshot of zips and code dir
#  5 pass A then pass B (item 2): s05_drive.py with PYTHONHASHSEED=0, --map-root = the copy, output out_h0_a / out_h0_b;
#    while each converter is alive: /proc/<pid>/environ, cmdline, exe and the resolved --map-root are captured, and the
#    open files under either map root are polled every 1 s (for S06-P1 and S06-P2)
#  6 after both passes (item 4): S2 (M, sha256) vs S0, D1 vs D0, C2 vs C1 (information: what the run changed in the
#    copy), supplement 05 style snapshot and files newer than the job start in the shared dirs
#  7 S06-P1 / S06-P2 (s06_pcheck.py)
#  8 comparisons (item 3, s05_compare.py): A vs B, A vs dev scenes, A vs supplement 05 out/; if A vs B is not all SAME,
#    the round 13 byte diagnostic (s05_bytediag.py) on A vs B
# Marker files in $J: job_start.txt, <step>.rc, copy_start/end.txt, convert_start_<p>.txt, convert_end_<p>.txt,
# convert_<p>.rc, job_end.txt, job_stopped_at.txt (only when a step stops the job). Nothing is deleted.
# CL968_REH_* variables exist for the local rehearsal only (must-fail cases); the job prints their values first.
# Parameter basis (also written to $J/convert_params.txt):
#  everything as in supplement 05 (records/r12_243_console.txt line 38 and s05_job_r2.sh lines 12-25), except:
#  --map-root $MC: supplement 06 item 2 (the item 1 copy of the shared map tree)
#  --output $R/out_h0_a, $R/out_h0_b and --runtime-root <output>/.runtime: supplement 06 item 2
#  --report $J/drive_report_<p>.json, XDG_DATA_HOME=$J/xdg_<p>: kept apart per pass, inside $R
#  PYTHONHASHSEED=0: supplement 06 item 2, both passes
set -u
P=${CL968_P:-/mnt/disk1/thsxw/unitraj_av2_v1}
R=${CL968_R:-$P/cl968_rehearsal}
CP=${CL968_CP:-$P/env/miniforge3/envs/convert_nuplan/bin/python}
ENVP=${CL968_ENVP:-$P/env/miniforge3/envs/convert_nuplan}
T=${CL968_T:-$P/code/task_C_cross_stage_ledger_v1_0}
M=${CL968_M:-$P/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0}
D=${CL968_D:-$P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1}
Z=${CL968_Z:-$P/data/raw/nuplan/zips}
SNP=${CL968_SNP:-$P/repos/ScenarioNet}
ENTRY_SHA=${CL968_ENTRY_SHA:-550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae}
ROWS_SHA=${CL968_ROWS_SHA:-78c9cf9c5f43259fbc9240e840d313a51ca05d68988f49b5038fde743282db95}
SEED_A=${CL968_REH_SEED_A:-0}
SEED_B=${CL968_REH_SEED_B:-0}
MAPROOT_B_OVERRIDE=${CL968_REH_MAPROOT_B:-}
I5=$R/inputs
I=$R/inputs06
J=$R/run06
MC=$R/maps/nuplan-maps-v1.0
stamp() { date '+%F %T.%N %z'; }
stop_at() { echo "$1" > "$J/job_stopped_at.txt"; stamp > "$J/job_end.txt"; exit 0; }
stamp > "$J/job_start.txt"
echo "rehearsal overrides: SEED_A=$SEED_A SEED_B=$SEED_B MAPROOT_B_OVERRIDE='$MAPROOT_B_OVERRIDE'" > "$J/overrides.txt"
sed -n '/^# Parameter basis/,/^#  PYTHONHASHSEED/p' "$0" > "$J/convert_params.txt"

# 0 precondition
nice -n 19 "$CP" -I -B "$I5/s05_p1_check.py" "$R/dbroot" "$I5/s05_members.txt" > "$J/p1pre.out" 2>&1
echo $? > "$J/p1pre.rc"
grep -qx 'P1 VERDICT: PASS' "$J/p1pre.out" || stop_at p1pre

# 1 S0 (M must be a real directory: cp -a of a symlink would copy only the link)
{ [ -d "$M" ] && [ ! -L "$M" ]; } || stop_at map_root_not_a_directory
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" "$J/snap_src0.txt" --sha > "$J/snap_src0.out" 2>&1 || stop_at snap_src0

# 2 copy
[ -e "$R/maps" ] && stop_at maps_exists
mkdir -p "$R/maps" || stop_at mkdir_maps
stamp > "$J/copy_start.txt"
nice -n 19 cp -a "$M" "$R/maps/" > "$J/copy.out" 2>&1
echo $? > "$J/copy.rc"
stamp > "$J/copy_end.txt"
[ "$(cat "$J/copy.rc")" = 0 ] || stop_at copy

# 3 S1, C1, S06-P3, COPY
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" "$J/snap_src1.txt" --sha > "$J/snap_src1.out" 2>&1 || stop_at snap_src1
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$MC" "$J/snap_copy1.txt" --sha > "$J/snap_copy1.out" 2>&1 || stop_at snap_copy1
nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" same S06-P3 "$J/snap_src0.txt" "$J/snap_src1.txt" > "$J/p3.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" copy COPY "$J/snap_src1.txt" "$J/snap_copy1.txt" > "$J/copycheck.out" 2>&1
grep -qx 'S06-P3 VERDICT: PASS' "$J/p3.out" || stop_at p3
grep -qx 'COPY VERDICT: PASS' "$J/copycheck.out" || stop_at copycheck

# 4 D0 and the supplement 05 style snapshot
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$D" "$J/snap_dev0.txt" > "$J/snap_dev0.out" 2>&1 || stop_at snap_dev0
snapshot() {
  echo "-- zips"; stat -c '%y %s %n' "$Z"/*.zip 2>&1
  echo "-- code dir"; ls -la --time-style=full-iso "$T" 2>&1
}
snapshot > "$J/snap_before.txt"

# 5 passes
MR_SHARED=$(readlink -f "$M"); MR_COPY=$(readlink -f "$MC"); WANT_EXE=$(readlink -f "$CP")
run_pass() {
  local p=$1 seed=$2 mroot=$3
  local out=$R/out_h0_$p cap=$J/cap_$p
  [ -e "$out" ] && stop_at "out_exists_$p"
  mkdir -p "$cap" "$J/cwd_$p" "$J/xdg_$p"
  local CMD=(env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONPATH="$SNP")
  [ "$seed" != UNSET ] && CMD+=(PYTHONHASHSEED="$seed")
  CMD+=(CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
        VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 XDG_DATA_HOME="$J/xdg_$p"
        nice -n 19 "$CP" -B "$I5/s05_drive.py"
        --code-dir "$T" --expect-entry-sha "$ENTRY_SHA" --env-prefix "$ENVP"
        --list "$I5/s05_rows.json" --list-sha256 "$ROWS_SHA"
        --dbroot "$R/dbroot" --map-root "$mroot" --output "$out" --runtime-root "$out/.runtime"
        --allowed-root "$R" --report "$J/drive_report_$p.json")
  printf '%q ' "${CMD[@]}" > "$J/convert_cmdline_$p.txt"; echo >> "$J/convert_cmdline_$p.txt"
  stamp > "$J/convert_start_$p.txt"
  ( cd "$J/cwd_$p" && exec "${CMD[@]}" ) > "$J/convert_$p.stdout" 2> "$J/convert_$p.stderr" &
  local pid=$!
  echo "$pid" > "$J/pid_$p.txt"
  local e="" i
  for i in $(seq 1 150); do
    e=$(readlink -f "/proc/$pid/exe" 2>/dev/null)
    [ "$e" = "$WANT_EXE" ] && break
    [ -e "/proc/$pid" ] || break
    sleep 0.1
  done
  if [ "$e" = "$WANT_EXE" ]; then
    echo "$e" > "$cap/exe.txt"
    tr '\0' '\n' < "/proc/$pid/environ" > "$cap/environ.txt"
    tr '\0' '\n' < "/proc/$pid/cmdline" > "$cap/cmdline.txt"
    readlink -f "$(awk 'f {print; exit} $0 == "--map-root" {f = 1}' "$cap/cmdline.txt")" > "$cap/mapres.txt"
    stamp > "$cap/captured_at.txt"
  else
    echo "capture missed: exe '$e'" > "$cap/capture_missed.txt"
  fi
  : > "$cap/fdseen.raw"
  local st l t
  while :; do
    st=$(awk '{print $3}' "/proc/$pid/stat" 2>/dev/null)
    { [ -z "$st" ] || [ "$st" = Z ]; } && break
    for l in "/proc/$pid/fd/"*; do
      t=$(readlink "$l" 2>/dev/null) || continue
      case "$t" in "$MR_SHARED"/*|"$MR_COPY"/*) echo "$t";; esac
    done >> "$cap/fdseen.raw"
    sleep 1
  done
  wait "$pid"; echo $? > "$J/convert_$p.rc"
  sort -u "$cap/fdseen.raw" | sed 's/ (deleted)$//' | sort -u > "$cap/fdseen.txt"
  stamp > "$J/convert_end_$p.txt"
}
run_pass a "$SEED_A" "$MC"
[ "$(cat "$J/convert_a.rc")" = 0 ] || stop_at convert_a
run_pass b "$SEED_B" "${MAPROOT_B_OVERRIDE:-$MC}"
[ "$(cat "$J/convert_b.rc")" = 0 ] || stop_at convert_b

# 6 after both passes
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$M" "$J/snap_src2.txt" --sha > "$J/snap_src2.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$D" "$J/snap_dev1.txt" > "$J/snap_dev1.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treesnap.py" "$MC" "$J/snap_copy2.txt" --sha > "$J/snap_copy2.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" same X1-MAP "$J/snap_src0.txt" "$J/snap_src2.txt" > "$J/x1_map.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" same X1-DEV "$J/snap_dev0.txt" "$J/snap_dev1.txt" > "$J/x1_dev.out" 2>&1
nice -n 19 "$CP" -I -B "$I/s06_treecmp.py" info COPY-AFTER-RUNS "$J/snap_copy1.txt" "$J/snap_copy2.txt" > "$J/copy_after.out" 2>&1
snapshot > "$J/snap_after.txt"
{ for d in "$M" "$T" "$SNP" "$ENVP/src" "$Z"; do
    echo "-- newer than job_start in $d: $(find "$d" -newer "$J/job_start.txt" 2>/dev/null | wc -l)"
    find "$d" -newer "$J/job_start.txt" 2>/dev/null | head -20
  done
  echo "-- newer than job_start in $D (all depths): $(find "$D" -newer "$J/job_start.txt" 2>/dev/null | wc -l)"
  for h in "$HOME/.cache" "$HOME/.local/share" "$HOME/.config"; do
    echo "-- newer than job_start in $h (depth 3): $(find "$h" -maxdepth 3 -newer "$J/job_start.txt" 2>/dev/null | wc -l)"
    find "$h" -maxdepth 3 -newer "$J/job_start.txt" 2>/dev/null | head -10
  done
} > "$J/newer_after.txt" 2>&1

# 7 S06-P1, S06-P2
nice -n 19 "$CP" -I -B "$I/s06_pcheck.py" --cap-a "$J/cap_a" --cap-b "$J/cap_b" --copy-maps "$R/maps" \
  --shared-maps "$M" > "$J/pcheck.out" 2>&1
echo $? > "$J/pcheck.rc"

# 8 comparisons
cmpr() {
  nice -n 19 "$CP" -I -B "$I5/s05_compare.py" --rows "$I5/s05_rows.json" --out "$1" --dev "$2" \
    --report "$J/compare_$3.json" > "$J/compare_$3.out" 2> "$J/compare_$3.err"
  echo $? > "$J/compare_$3.rc"
}
cmpr "$R/out_h0_a" "$R/out_h0_b" AB
cmpr "$R/out_h0_a" "$D" AD
cmpr "$R/out_h0_a" "$R/out" A5
if grep '^main comparison:' "$J/compare_AB.out" | grep -q 'DIFFERENT\|MISSING'; then
  nice -n 19 "$CP" -I -B "$I/s05_bytediag.py" "$R/out_h0_a/scenarios" "$R/out_h0_b/scenarios" > "$J/bytediag_AB.out" 2>&1
  echo $? > "$J/bytediag_AB.rc"
fi
stamp > "$J/job_end.txt"
