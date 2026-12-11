#!/bin/bash
# Command record only. Reads one fixed D0 parent and its city map after approval.
set -eu

WORK=/mnt/d/Codex/Skillformer/aris-handoff/test-evidence/POST_REVIEW_100_ATTEMPT7/MAP_E2E/WSL_FIXTURE/work
PYTHON="$WORK/env/sf_server_cu128/bin/python"
TOOLS="$WORK/code/aris-handoff/tools_post091_v1"
TOOL="$TOOLS/verify_server_parent_map_v4.py"
TOOL_SHA=690914f8f3ed1ad0637c7e558dab621a66422f8b0c1feaa88e8bc7669c65afd4
HELPER="$TOOLS/formal_frozen_parents_v1.py"
HELPER_SHA=fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377
SUPERVISOR="$WORK/tools/first_d0_gate_v1/proc_io_supervisor_v4.py"
SUPERVISOR_SHA=cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f
city=${1-}
attempt=${2-}
[[ "$attempt" =~ ^[1-9][0-9]*$ ]]
case "$city" in
  singapore) REQUEST_SHA=cd37b326815c15f718da7e8cdafc19a666d1cacb3fc4dc7abe577fc350b9ee10; REQUEST_BYTES=2544; S=154406912; M=317575168 ;;
  boston) REQUEST_SHA=fb59b8be03cd5dc6bdf144f94b0bf0c3d9db454aef0f45028e9e17a75e5ad6e7; REQUEST_BYTES=2524; S=278966272; M=254087168 ;;
  pittsburgh) REQUEST_SHA=0995da0c228571bc06c3ecc53980080232d28d9dfbdad92757f985533c9bf318; REQUEST_BYTES=1863; S=313593856; M=186761216 ;;
  las_vegas) REQUEST_SHA=8ccef3a52e3ff8c072adfede4132c9e5a059582036aa48197a419c0fa5c5068f; REQUEST_BYTES=7630; S=2883121152; M=523767808 ;;
  *) exit 40 ;;
esac
RUN="$WORK/runs/map_recheck_v4_${city}_attempt${attempt}"
REQUEST_PARTIAL="$RUN/request.json.partial"
REQUEST="$RUN/request.json"
REPORT="$RUN/report.json"
RECEIPT="$RUN/supervisor_receipt.json"
VISIBLE_OUTPUT="$RUN/visible_output"
ARTIFACT_SIZES="$RUN/artifact_sizes.txt"

read_pressure() {
  label=$1
  test -r /proc/loadavg; test -r /proc/meminfo; test -r /proc/pressure/io
  load1=$(awk 'NR==1 {print $1}' /proc/loadavg)
  mem_kib=$(awk '$1=="MemAvailable:" {print $2}' /proc/meminfo)
  io_some=$(awk '$1=="some" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  io_full=$(awk '$1=="full" {for (i=2;i<=NF;i++) if ($i ~ /^avg60=/) {split($i,a,"="); print a[2]}}' /proc/pressure/io)
  test -n "$load1"; test -n "$mem_kib"; test -n "$io_some"; test -n "$io_full"
  [[ "$load1" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$mem_kib" =~ ^[0-9]+$ ]]
  [[ "$io_some" =~ ^[0-9]+(\.[0-9]+)?$ ]]; [[ "$io_full" =~ ^[0-9]+(\.[0-9]+)?$ ]]
  printf '%s load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
    "$label" "$load1" "$mem_kib" "$io_some" "$io_full"
  if test "$label" = PREFLIGHT; then
    awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
      'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'
  fi
}

check_file() {
  file=$1; expected=$2
  test -f "$file"; test ! -L "$file"; test "$(realpath "$file")" = "$file"
  test "$(stat -c %h "$file")" -eq 1
  test "$(sha256sum "$file" | awk '{print $1}')" = "$expected"
}

read_pressure PREFLIGHT > "$RUN/preflight.txt"
test -d "$RUN"; test ! -L "$RUN"; test "$(realpath "$RUN")" = "$RUN"
check_file "$TOOL" "$TOOL_SHA"
check_file "$HELPER" "$HELPER_SHA"
check_file "$SUPERVISOR" "$SUPERVISOR_SHA"
test -x "$PYTHON"; case "$(realpath "$PYTHON")" in "$WORK"/env/sf_server_cu128/*) ;; *) exit 44 ;; esac
test -f "$REQUEST_PARTIAL"; test ! -L "$REQUEST_PARTIAL"
test "$(realpath "$REQUEST_PARTIAL")" = "$REQUEST_PARTIAL"
test "$(stat -c %h "$REQUEST_PARTIAL")" -eq 1
test "$(stat -c %s "$REQUEST_PARTIAL")" -eq "$REQUEST_BYTES"
test "$(sha256sum "$REQUEST_PARTIAL" | awk '{print $1}')" = "$REQUEST_SHA"
test ! -e "$REQUEST"; test ! -e "$REPORT"; test ! -e "$RECEIPT"
test ! -e "$VISIBLE_OUTPUT"; test ! -L "$VISIBLE_OUTPUT"
test ! -e "$ARTIFACT_SIZES"; test ! -L "$ARTIFACT_SIZES"
chmod 400 "$REQUEST_PARTIAL"
mv -n "$REQUEST_PARTIAL" "$REQUEST"
printf 'shard_bytes=%s\nmap_bytes=%s\nphysical_read_limit=%s\nlogical_rchar_limit=%s\nfsize_bytes=%s\nvisible_output_limit_inactive_expected_final_bytes=0\n' \
  "$S" "$M" "$((S + M + 2147483648))" "$((4 * (S + M) + 536870912))" 50331648 > "$RUN/hard_limits.txt"

set +e
/usr/bin/nice -n 19 "$PYTHON" -E -s -B "$SUPERVISOR" \
  --record "$RECEIPT" --output-root "$VISIBLE_OUTPUT" --work-root "$RUN" \
  --shard-bytes "$S" --map-bytes "$M" --poll-seconds 0.1 \
  --term-grace-seconds 5 --residual-grace-seconds 2 --kill-grace-seconds 2 -- \
  /usr/bin/nice -n 19 /usr/bin/timeout -k 5 900 \
  /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 \
    HOME="$WORK/tmp/home" XDG_CACHE_HOME="$WORK/tmp/home/.cache" \
    XDG_CONFIG_HOME="$WORK/tmp/home/.config" MPLCONFIGDIR="$WORK/tmp/mpl" \
    TMPDIR="$WORK/tmp/t" CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  /usr/bin/choom -n 1000 -- /usr/bin/prlimit --as=8589934592 --fsize=50331648 -- \
  /usr/bin/time -v -o "$RUN/gnu_time.txt" \
  "$PYTHON" -E -s -B "$TOOL" "$REQUEST" "$REQUEST_SHA" "$REPORT" \
  > "$RUN/stdout.bin" 2> "$RUN/stderr.bin"
supervisor_exit=$?
set -e
printf '%s\n' "$supervisor_exit" > "$RUN/supervisor_exit_code.txt"
read_pressure POSTFLIGHT > "$RUN/postflight.txt" || printf 'POSTFLIGHT_UNAVAILABLE\n' > "$RUN/postflight.txt"
test "$supervisor_exit" -eq 0
test ! -s "$RUN/stderr.bin"
test ! -e "$VISIBLE_OUTPUT"
report_bytes=$(stat -c %s "$REPORT")
stdout_bytes=$(stat -c %s "$RUN/stdout.bin")
stderr_bytes=$(stat -c %s "$RUN/stderr.bin")
test "$report_bytes" -le 50331648
test "$stdout_bytes" -le 50331648
test "$stderr_bytes" -le 50331648
printf 'report_bytes=%s\nstdout_bytes=%s\nstderr_bytes=%s\n' \
  "$report_bytes" "$stdout_bytes" "$stderr_bytes" > "$ARTIFACT_SIZES"

"$PYTHON" -E -s -B - "$city" "$REQUEST_SHA" "$REPORT" "$RECEIPT" \
  "$ARTIFACT_SIZES" "$VISIBLE_OUTPUT" <<'PY'
import hashlib, json, pathlib, sys
city, request_sha, report_path, receipt_path, sizes_path, visible_output = sys.argv[1:]
report_raw = pathlib.Path(report_path).read_bytes()
receipt_raw = pathlib.Path(receipt_path).read_bytes()
report = json.loads(report_raw)
receipt = json.loads(receipt_raw)
sizes = {}
for line in pathlib.Path(sizes_path).read_text(encoding="ascii").splitlines():
    key, value = line.split("=", 1)
    sizes[key] = int(value)
assert report["schema"] == "skillformer_server_parent_map_report_v4"
assert report["city"] == city and report["role"] == "D0"
assert report["request_sha256"] == request_sha
assert report["aligned_by_precommitted_rule"] is True
assert report["future_target_or_label_read"] is False
assert report["directory_listing"] is False
assert receipt["schema"] == "skillformer_proc_io_supervisor_receipt_v4"
assert receipt["status"] == "completed" and receipt["leader_exit_code"] == 0
assert receipt["group_clear"] is True and receipt["final_measurement_complete"] is True
assert receipt["final_measurement_error"] is False
assert receipt["early_stop_trigger"] is None and receipt["final_limit_trigger"] is None
assert receipt["monitor_error"] is None and receipt["errors"] == []
assert receipt["final_output_bytes"] == 0
assert not pathlib.Path(visible_output).exists()
assert sizes == {"report_bytes": len(report_raw),
                 "stdout_bytes": pathlib.Path(receipt_path).with_name("stdout.bin").stat().st_size,
                 "stderr_bytes": pathlib.Path(receipt_path).with_name("stderr.bin").stat().st_size}
out = {"schema":"skillformer_map_recheck_transport_summary_v2","city":city,
       "parent_log":report["parent_log"],"aligned_by_precommitted_rule":True,
       "report_remote_path":str(pathlib.Path(report_path)),
       "report_sha256":hashlib.sha256(report_raw).hexdigest(),"report_bytes":len(report_raw),
       "receipt_sha256":hashlib.sha256(receipt_raw).hexdigest(),"receipt_bytes":len(receipt_raw),
       "final_cumulative":receipt["final_cumulative"],
       "limits":receipt["limits"],"final_output_bytes":receipt["final_output_bytes"],
       "visible_output_root":visible_output,"visible_output_root_exists":False,
       "fsize_bytes":50331648,"artifact_sizes":sizes,
       "supervisor_status":receipt["status"],"retry_performed":False}
print(json.dumps(out, sort_keys=True, separators=(",",":")))
PY
chmod 400 "$RUN"/*
