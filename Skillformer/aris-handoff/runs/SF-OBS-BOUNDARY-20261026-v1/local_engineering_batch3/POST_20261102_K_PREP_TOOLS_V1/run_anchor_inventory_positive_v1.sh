#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_anchor_inventory_positive_v1.sh REPO_ROOT" >&2
  exit 64
fi
REPO_ROOT="$(cd "$1" && pwd -P)"
PACKAGE="$REPO_ROOT/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1"
TOOLS="$REPO_ROOT/aris-handoff/tools"
PYTHON_BIN="${PYTHON_BIN:-python3}"
TMP_ROOT="$(mktemp -d)"
trap 'rm -rf -- "$TMP_ROOT"' EXIT
FIXTURES="$TMP_ROOT/fixtures"
sha_of() { sha256sum "$1" | awk '{print $1}'; }

"$PYTHON_BIN" -I -B "$PACKAGE/anchor_inventory_synthetic_fixture_v1.py" create \
  --root "$FIXTURES" --repo-root "$REPO_ROOT"
"$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_spec.json" "$(sha_of "$FIXTURES/certificate_spec.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/certificate.json"
"$PYTHON_BIN" -I -B "$PACKAGE/anchor_inventory_synthetic_fixture_v1.py" finish \
  --root "$FIXTURES" --certificate "$TMP_ROOT/certificate.json"

"$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/proxy_assemble_spec.json" \
  "$(sha_of "$FIXTURES/proxy_assemble_spec.json")" \
  > "$TMP_ROOT/proxy_inventory.json"
"$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/full_assemble_spec.json" \
  "$(sha_of "$FIXTURES/full_assemble_spec.json")" \
  > "$TMP_ROOT/full_inventory.json"
"$PYTHON_BIN" -I -B "$PACKAGE/anchor_inventory_synthetic_fixture_v1.py" compare \
  --root "$FIXTURES" --proxy "$TMP_ROOT/proxy_inventory.json" \
  --full "$TMP_ROOT/full_inventory.json"
"$PACKAGE/action_anchor_rule_compare_v2.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v2.py" \
  "$FIXTURES/generated_inventory_compare_spec.json" \
  "$(sha_of "$FIXTURES/generated_inventory_compare_spec.json")" \
  > "$TMP_ROOT/comparison.json"

"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="CERTIFIED_FIXED_TIMELINE_GRID" and p["parent_count"]==2 and p["total_grid_count"]==6 and not p["server_file_read"] and not p["array_read"] and not p["exclusion_file_read"]' "$TMP_ROOT/certificate.json"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["schema"]=="skillformer_anchor_rule_inventory_v2" and p["rule"]=="LIDAR_PROXY" and len(p["rows"])==6' "$TMP_ROOT/proxy_inventory.json"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["schema"]=="skillformer_anchor_rule_inventory_v2" and p["rule"]=="FULL_TIME_RULE" and len(p["rows"])==6' "$TMP_ROOT/full_inventory.json"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["comparison_complete"] and p["difference_count"]==1 and len(p["parent_row_counts"])==2 and all(r["lidar_proxy_rows"]==3 and r["full_time_rule_rows"]==3 for r in p["parent_row_counts"])' "$TMP_ROOT/comparison.json"
printf '%s\n' 'ANCHOR_INVENTORY_POSITIVE_PASS'
