#!/bin/bash
# Command record only. Do not run before map recheck PASS and separate user approval.
set -eu

WORK=/mnt/disk1/thsxw/skillformer_obs_boundary_v1
PYTHON="$WORK/env/sf_server_cu128/bin/python"
partial="$WORK/requests/first_d0_extract_v1.partial"
final="$WORK/requests/first_d0_extract_v1"
request="$partial/request.json"
policy="$partial/policy.json"
REQUEST_SHA=51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79
REQUEST_BYTES=4681
POLICY_SHA=f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223
POLICY_BYTES=2141
FREEZE="$WORK/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json"
FREEZE_SHA=e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392
PARENTS="$WORK/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv"
PARENTS_SHA=ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca
CONTRACT="$WORK/code/aris-handoff/idea-stage/docs/research_contract.md"
CONTRACT_SHA=7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354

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
printf 'PREFLIGHT load1=%s mem_available_kib=%s io_some_avg60=%s io_full_avg60=%s\n' \
  "$load1" "$mem_kib" "$io_some" "$io_full"
awk -v l="$load1" -v m="$mem_kib" -v s="$io_some" -v f="$io_full" \
  'BEGIN {exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)}'

test -d "$partial"
test ! -L "$partial"
test "$(realpath "$partial")" = "$partial"
test ! -e "$final"
test ! -L "$final"
set -- "$partial"/*
test "$#" -eq 2
for item in "$request" "$policy"; do
  test -f "$item"
  test ! -L "$item"
  test "$(stat -c %h "$item")" -eq 1
done
test "$(stat -c %s "$request")" -eq "$REQUEST_BYTES"
test "$(sha256sum "$request" | awk '{print $1}')" = "$REQUEST_SHA"
test "$(stat -c %s "$policy")" -eq "$POLICY_BYTES"
test "$(sha256sum "$policy" | awk '{print $1}')" = "$POLICY_SHA"
for pair in "$FREEZE:$FREEZE_SHA" "$PARENTS:$PARENTS_SHA" "$CONTRACT:$CONTRACT_SHA"; do
  path=${pair%%:*}
  expected=${pair#*:}
  test -f "$path"
  test ! -L "$path"
  test "$(sha256sum "$path" | awk '{print $1}')" = "$expected"
done
test -x "$PYTHON"
case "$(realpath "$PYTHON")" in
  "$WORK"/env/sf_server_cu128/*) ;;
  *) printf 'PYTHON_ESCAPES_DEPLOYED_ENV\n' >&2; exit 44 ;;
esac
"$PYTHON" -I -B - "$request" "$policy" <<'PY'
import hashlib
import json
import pathlib
import sys

request_path, policy_path = map(pathlib.Path, sys.argv[1:])
request_raw = request_path.read_bytes()
request = json.loads(request_raw)
policy = json.loads(policy_path.read_bytes())
auth = policy["formal_data_extraction"]
assert hashlib.sha256(request_raw).hexdigest() == auth["request_sha256"]
assert request["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
assert request["role"] == "D0" and request["targets"] is True
assert request["parent_logs"] == ["2021.05.14.00.01.18_veh-30"]
assert len(request["db_files"]) == 4 and request["all_registered_shards_included"] is True
assert request["max_records"] == 248 and request["sampling_rule"] == "nearest_grid_v3"
assert request["hard_limit_inputs"] == {"shard_bytes": 765145088, "map_bytes": 523767808}
assert auth["authorized"] is True and auth["roles"] == ["D0"]
assert auth["sampling_rule"] == request["sampling_rule"]
assert auth["tool_sha256"] == request["code_sha256"]
PY
chmod 400 "$request" "$policy"
mv -n "$partial" "$final"
test -d "$final"
test ! -L "$final"
test "$(stat -c %a "$final")" = 700
for item in "$final/request.json" "$final/policy.json"; do
  test -f "$item"
  test ! -L "$item"
  test "$(stat -c %a "$item")" = 400
  test "$(stat -c %h "$item")" -eq 1
done
printf 'schema=skillformer_first_d0_extraction_control_upload_v1\n'
printf 'REQUEST_SHA256=%s\n' "$REQUEST_SHA"
printf 'POLICY_SHA256=%s\n' "$POLICY_SHA"
printf 'CONTROL_DIRECTORY=%s\n' "$final"

