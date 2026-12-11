#!/bin/bash
# Revision r2 of s05_job.sh (s05_job.sh ran once in the local rehearsal records/rehearse_s05_wsl_dev2.txt, so it keeps its bytes).
# Change: the conversion env gets XDG_DATA_HOME under $J (the PROJ C library puts its user-writable dir there; C-level
# writes are not seen by the driver write guard), and step 5 also counts entries newer than the conversion start under
# $HOME/.cache, $HOME/.local/share and $HOME/.config (depth 3). Everything else is unchanged.
# CL968 supplement 05 job, launched detached on 243 by round 11 (setsid nohup nice -n 19). Every write goes under $R.
# Steps: 1 extract the planned members (s05_extract.py) -> 2 P1 check (s05_p1_check.py; stop unless PASS)
#        -> 3 snapshot before -> 4 conversion (s05_drive.py: production_entry.convert_scenarios, ledger stubbed, P2 inside)
#        -> 5 snapshot after + files newer than the conversion start in the named shared dirs -> 6 compare + P3.
# Marker files in $J: job_start.txt, <step>.rc, convert_start.txt, convert_end.txt, convert.rc, job_end.txt,
# job_stopped_at.txt (only when a step stops the job). Nothing is deleted.
# Parameter basis (also written to $J/convert_params.txt):
#  --dbroot   $R/dbroot: supplement 05 item 4 (the item 2 directory); the entry joins dbroot/member_path
#             (anchor_81_adapter.py line 69, records/r8_243_console.txt line 311), so dbroot is the dir holding data/cache.
#  --map-root $M: NuPlanScenario gets map_root + map version 'nuplan-maps-v1.0' and reads <map_root>/nuplan-maps-v1.0.json
#             (records/r3_243_console.txt lines 775 and 799); the smoke v1 run failed with map_root maps/extracted;
#             the only nuplan-maps-v1.0.json on disk is in $M (records/r8_243_console.txt line 407).
#  --list / --list-sha256: the subset rows file and its digest (select_s05.py, records/select_s05_01.txt).
#  --output $R/out, --runtime-root $R/out/.runtime: supplement 05 item 4 and production_entry.py lines 91-94.
#  --reservation-token / --config: replaced by the ledger stub (s05_drive.py docstring; round 9 reading).
#  interpreter: convert_nuplan python (supplement 05 item 4); -B so no __pycache__ is written into the code dir.
#  PYTHONPATH=$P/repos/ScenarioNet: the 10-23 smoke traceback imported scenarionet from repos/ScenarioNet
#             (records/r3_243_console.txt line 790); that tree equals the env copy (records/r10_243_console.txt line 44).
#  env -i with CUDA_VISIBLE_DEVICES empty and the THREAD_ENV values of production_entry.py lines 20-28.
#  XDG_DATA_HOME=$J/xdg_data: keeps the PROJ user-writable dir inside $R (r2 change; output-neutral).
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
I=$R/inputs
J=$R/run
stamp() { date '+%F %T.%N %z'; }
stop_at() { echo "$1" > "$J/job_stopped_at.txt"; stamp > "$J/job_end.txt"; exit 0; }
stamp > "$J/job_start.txt"

# 1 extract
nice -n 19 "$CP" -I -B "$I/s05_extract.py" "$Z" "$I/s05_members.txt" "$R/dbroot" > "$J/extract.out" 2> "$J/extract.err"
echo $? > "$J/extract.rc"
[ "$(cat "$J/extract.rc")" = 0 ] || stop_at extract
# 2 P1
nice -n 19 "$CP" -I -B "$I/s05_p1_check.py" "$R/dbroot" "$I/s05_members.txt" > "$J/p1.out" 2>&1
echo $? > "$J/p1.rc"
grep -qx 'P1 VERDICT: PASS' "$J/p1.out" || stop_at p1

# 3 snapshot before
snapshot() {
  echo "-- map dir and .maplocks"; ls -la --time-style=full-iso "$M" "$M/.maplocks" 2>&1
  echo "-- map files"; find "$M" -mindepth 2 -maxdepth 2 -type f -printf '%TY-%Tm-%Td %TT %s %P\n' 2>&1 | sort -k4
  echo "-- dev scene dir"; stat -c '%n %y %s' "$D" "$D/scenarios" "$D/dataset_summary.pkl" "$D/dataset_mapping.pkl" "$D/production_manifest.json" 2>&1
  echo "-- zips"; stat -c '%y %s %n' "$Z"/*.zip 2>&1
  echo "-- code dir"; ls -la --time-style=full-iso "$T" 2>&1
}
snapshot > "$J/snap_before.txt"

# 4 conversion
mkdir -p "$J/cwd" "$J/xdg_data"
CMD=(env -i HOME="$HOME" PATH=/usr/bin:/bin PYTHONPATH="$SNP"
     CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
     VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 XDG_DATA_HOME="$J/xdg_data"
     nice -n 19 "$CP" -B "$I/s05_drive.py"
     --code-dir "$T" --expect-entry-sha "$ENTRY_SHA" --env-prefix "$ENVP"
     --list "$I/s05_rows.json" --list-sha256 "$ROWS_SHA"
     --dbroot "$R/dbroot" --map-root "$M" --output "$R/out" --runtime-root "$R/out/.runtime"
     --allowed-root "$R" --report "$J/drive_report.json")
printf '%q ' "${CMD[@]}" > "$J/convert_cmdline.txt"; echo >> "$J/convert_cmdline.txt"
sed -n '/^# Parameter basis/,/^#  XDG_DATA_HOME/p' "$0" > "$J/convert_params.txt"
stamp > "$J/convert_start.txt"
( cd "$J/cwd" && "${CMD[@]}" ) > "$J/convert.stdout" 2> "$J/convert.stderr"
echo $? > "$J/convert.rc"
stamp > "$J/convert_end.txt"

# 5 snapshot after; files newer than the conversion start in the shared dirs this run reads
snapshot > "$J/snap_after.txt"
{ for d in "$M" "$T" "$SNP" "$ENVP/src" "$Z"; do
    echo "-- newer than convert_start in $d: $(find "$d" -newer "$J/convert_start.txt" 2>/dev/null | wc -l)"
    find "$d" -newer "$J/convert_start.txt" 2>/dev/null | head -20
  done
  echo "-- newer than convert_start in $D (depth 1): $(find "$D" -maxdepth 1 -newer "$J/convert_start.txt" 2>/dev/null | wc -l)"
  for h in "$HOME/.cache" "$HOME/.local/share" "$HOME/.config"; do
    echo "-- newer than convert_start in $h (depth 3): $(find "$h" -maxdepth 3 -newer "$J/convert_start.txt" 2>/dev/null | wc -l)"
    find "$h" -maxdepth 3 -newer "$J/convert_start.txt" 2>/dev/null | head -10
  done
} > "$J/newer_after.txt" 2>&1

# 6 compare and P3 (always; P3 uses dev files even if the conversion failed)
nice -n 19 "$CP" -I -B "$I/s05_compare.py" --rows "$I/s05_rows.json" --out "$R/out" --dev "$D" \
  --report "$J/compare_report.json" > "$J/compare.out" 2> "$J/compare.err"
echo $? > "$J/compare.rc"
stamp > "$J/job_end.txt"
