#!/bin/bash
# Command record v2 only. MAP_RECHECK_PASS_REQUIRED; do not run without separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PYTHON="$WORK/env/sf_server_cu128/bin/python"
TOOLS="$WORK/code/aris-handoff/tools"
SUPERVISOR="$WORK/tools/first_d0_gate_v1/proc_io_supervisor_v4.py"
SUPERVISOR_SHA=cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f
EXTRACT="$TOOLS/formal_data_extract_v5.py"
CONTROL="$WORK/requests/first_d0_extract_v1"
REQUEST="$CONTROL/request.json"
REQUEST_SHA=51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79
POLICY="$CONTROL/policy.json"
POLICY_SHA=f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223
FREEZE="$WORK/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json"
FREEZE_SHA=e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392
PARENTS="$WORK/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv"
PARENTS_SHA=ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca
CONTRACT="$WORK/code/aris-handoff/idea-stage/docs/research_contract.md"
CONTRACT_SHA=7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354
MAP_REPORT="$WORK/runs/first_d0_map_recheck_v2_20261031/report.json"
MAP_REQUEST_SHA=64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653
RUN="$WORK/runs/first_d0_extract_v1_20261031_attempt1"
DATA_OUT="$RUN/formal_output"
RECEIPT="$RUN/supervisor_receipt.json"
S=765145088
M=523767808

read_pressure() {
  label=$1
  test -r /proc/loadavg
  test -r /proc/meminfo
  test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"
  test -n "$mem_kib"
  test -n "$io_some"
  test -n "$io_full"
  printf '%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$label" "$load1" "$mem_kib" "$io_some" "$io_full"
}

preflight=$(read_pressure PREFLIGHT)
printf '%s\n' "$preflight"
load1=$(printf '%s\n' "$preflight" | sed -n 's/.*load1=\([^ ]*\).*/\1/p')
mem_kib=$(printf '%s\n' "$preflight" | sed -n 's/.*mem_available_kib=\([^ ]*\).*/\1/p')
io_some=$(printf '%s\n' "$preflight" | sed -n 's/.*io_some_avg60=\([^ ]*\).*/\1/p')
io_full=$(printf '%s\n' "$preflight" | sed -n 's/.*io_full_avg60=\([^ ]*\).*/\1/p')
test -n "$load1"
test -n "$mem_kib"
test -n "$io_some"
test -n "$io_full"
[[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$mem_kib" =~ ^[0-9]+$ ]]
[[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]
[[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -d "$WORK"
test ! -L "$WORK"
test "$(realpath "$WORK")" = "$WORK"
test -d "$WORK/runs"
test ! -L "$WORK/runs"
test "$(realpath "$WORK/runs")" = "$WORK/runs"
test ! -e "$RUN"
test ! -L "$RUN"
test -x "$PYTHON"
case "$(realpath "$PYTHON")" in
  "$WORK"/env/sf_server_cu128/*) ;;
  *) printf 'PYTHON_ESCAPES_DEPLOYED_ENV\n' >&2; exit 44 ;;
esac
for command_path in /usr/bin/nice /usr/bin/timeout /usr/bin/env /usr/bin/choom /usr/bin/prlimit /usr/bin/time; do
  test -x "$command_path"
done
for pair in \
  "$SUPERVISOR:$SUPERVISOR_SHA" \
  "$REQUEST:$REQUEST_SHA" \
  "$POLICY:$POLICY_SHA" \
  "$FREEZE:$FREEZE_SHA" \
  "$PARENTS:$PARENTS_SHA" \
  "$CONTRACT:$CONTRACT_SHA"; do
  path=${pair%%:*}
  expected=${pair#*:}
  test -f "$path"
  test ! -L "$path"
  test "$(stat -c %h "$path")" -eq 1
  test "$(sha256sum "$path" | awk '{print $1}')" = "$expected"
done
test "$(stat -c %a "$REQUEST")" = 400
test "$(stat -c %a "$POLICY")" = 400
test -f "$MAP_REPORT"
test ! -L "$MAP_REPORT"
test "$(stat -c %a "$MAP_REPORT")" = 400
test "$(stat -c %h "$MAP_REPORT")" -eq 1
"$PYTHON" -I -B - "$MAP_REPORT" "$MAP_REQUEST_SHA" <<'PY'
import json
import sys

report = json.load(open(sys.argv[1], "r", encoding="utf-8"))
assert report["schema"] == "skillformer_server_parent_map_report_v2"
assert report["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
assert report["role"] == "D0"
assert report["parent_log"] == "2021.05.14.00.01.18_veh-30"
assert report["request_sha256"] == sys.argv[2]
assert report["aligned_by_precommitted_rule"] is True
assert report["future_target_or_label_read"] is False
assert report["directory_listing"] is False
assert len(report["db_files"]) == 4
assert report["map"]["location"] == "us-nv-las-vegas-strip"
assert report["map"]["version"] == "9.15.1915"
PY

umask 077
mkdir -m 700 "$RUN"
printf '%s\n' "$preflight" > "$RUN/preflight.txt"
sha256sum "$MAP_REPORT" > "$RUN/map_recheck_report_sha256.txt"
printf 'S=%s\nM=%s\nphysical_read_limit=3436396544\nlogical_rchar_limit=5692522496\n' \
  "$S" "$M" > "$RUN/hard_limits.txt"

set +e
/usr/bin/nice -n 19 "$PYTHON" -I -B "$SUPERVISOR" \
  --record "$RECEIPT" \
  --output-root "$DATA_OUT" \
  --work-root "$RUN" \
  --shard-bytes 765145088 \
  --map-bytes 523767808 \
  --poll-seconds 0.1 \
  --term-grace-seconds 5 \
  --residual-grace-seconds 2 \
  --kill-grace-seconds 2 \
  -- \
  /usr/bin/nice -n 19 \
  /usr/bin/timeout -k 5 900 \
  /usr/bin/env -i \
    PATH=/usr/bin:/bin \
    LANG=C.UTF-8 LC_ALL=C.UTF-8 \
    HOME="$WORK/tmp/home" \
    XDG_CACHE_HOME="$WORK/tmp/home/.cache" \
    XDG_CONFIG_HOME="$WORK/tmp/home/.config" \
    MPLCONFIGDIR="$WORK/tmp/mpl" \
    TMPDIR="$WORK/tmp/t" \
    CUDA_VISIBLE_DEVICES= \
    OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  /usr/bin/choom -n 1000 -- \
  /usr/bin/prlimit --as=8589934592 --fsize=50331648 -- \
  /usr/bin/time -v -o "$RUN/gnu_time.txt" \
  "$PYTHON" -E -s -B "$EXTRACT" \
    --policy "$POLICY" --policy-sha256 "$POLICY_SHA" \
    --freeze "$FREEZE" --freeze-sha256 "$FREEZE_SHA" \
    --parents "$PARENTS" --parents-sha256 "$PARENTS_SHA" \
    --request "$REQUEST" --request-sha256 "$REQUEST_SHA" \
    --contract "$CONTRACT" --contract-sha256 "$CONTRACT_SHA" \
    --output "$DATA_OUT" \
  > "$RUN/stdout.bin" 2> "$RUN/stderr.bin"
supervisor_exit=$?
set -e
printf '%s\n' "$supervisor_exit" > "$RUN/supervisor_exit_code.txt"
read_pressure POSTFLIGHT > "$RUN/postflight.txt" || printf 'POSTFLIGHT_UNAVAILABLE\n' > "$RUN/postflight.txt"
/usr/bin/date -u -d '+120 seconds' --iso-8601=seconds > "$RUN/not_before_next_preflight_utc.txt"

if test "$supervisor_exit" -ne 0; then
  printf 'FIRST_D0_EXTRACTION_FAILED exit=%s output=%s no_retry=1\n' "$supervisor_exit" "$RUN" >&2
  exit "$supervisor_exit"
fi

test -f "$RECEIPT"
test -f "$DATA_OUT/D0/summary.json"
test -f "$DATA_OUT/D0/inputs_manifest.json"
test -f "$DATA_OUT/D0/targets_manifest.json"
test ! -e "$DATA_OUT/D0/summary.json.pending"
test ! -e "$DATA_OUT/D0/inputs_manifest.json.pending"
test ! -e "$DATA_OUT/D0/targets_manifest.json.pending"
"$PYTHON" -I -B - "$RECEIPT" "$DATA_OUT/D0/summary.json" <<'PY'
import json
import sys

receipt = json.load(open(sys.argv[1], "r", encoding="utf-8"))
summary = json.load(open(sys.argv[2], "r", encoding="utf-8"))
assert receipt["schema"] == "skillformer_proc_io_supervisor_receipt_v4"
assert receipt["status"] == "completed" and receipt["leader_exit_code"] == 0
assert receipt["shard_bytes"] == 765145088 and receipt["map_bytes"] == 523767808
assert receipt["limits"] == {"read_bytes": 3436396544, "rchar": 5692522496, "output_bytes": 67108864}
assert receipt["group_clear"] is True and receipt["final_measurement_complete"] is True
assert receipt["final_measurement_error"] is False
assert receipt["early_stop_trigger"] is None and receipt["final_limit_trigger"] is None
assert receipt["monitor_error"] is None and receipt["errors"] == []
assert receipt["partial_output_deleted"] is False and receipt["retry_performed"] is False
assert receipt["killpg_pid_reuse_risk_disclosed"] is True
assert receipt["final_cumulative"]["read_bytes"] <= receipt["limits"]["read_bytes"]
assert receipt["final_cumulative"]["rchar"] <= receipt["limits"]["rchar"]
assert receipt["final_output_bytes"] <= receipt["limits"]["output_bytes"]
assert summary["schema"] == "skillformer_formal_extract_summary_v5"
assert summary["role"] == "D0" and summary["parents"] == 1
assert summary["A_future_read"] is False and summary["B_access"] is False
assert summary["sampling_rule"] == "nearest_grid_v3"
print("ACTUAL_RECORDS=%d" % summary["records"])
PY
find "$DATA_OUT" -type f -print0 | sort -z | xargs -0 sha256sum > "$RUN/output_sha256.txt"
sha256sum "$REQUEST" "$POLICY" "$FREEZE" "$PARENTS" "$CONTRACT" \
  "$SUPERVISOR" "$MAP_REPORT" > "$RUN/control_sha256.txt"
sha256sum "$RECEIPT" "$RUN/stdout.bin" "$RUN/stderr.bin" "$RUN/gnu_time.txt" \
  "$RUN/preflight.txt" "$RUN/postflight.txt" "$RUN/supervisor_exit_code.txt" \
  "$RUN/hard_limits.txt" "$RUN/map_recheck_report_sha256.txt" \
  "$RUN/not_before_next_preflight_utc.txt" "$RUN/output_sha256.txt" \
  "$RUN/control_sha256.txt"
printf 'FIRST_D0_EXTRACTION_COMPLETED output=%s next_preflight_not_before_file=%s\n' \
  "$RUN" "$RUN/not_before_next_preflight_utc.txt"

