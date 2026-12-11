#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_blocking_fix_positive_v1.sh REPO_ROOT" >&2
  exit 64
fi
REPO_ROOT="$(cd "$1" && pwd -P)"
PACKAGE="$REPO_ROOT/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1"
TOOLS="$REPO_ROOT/aris-handoff/tools"
PYTHON_BIN="${PYTHON_BIN:-python3}"
K_PYTHON_BIN="${K_PYTHON_BIN:-/home/thsxw/skillformer_envs/sf_server_cu128/bin/python}"
TMP_ROOT="$(mktemp -d)"
trap 'rm -rf -- "$TMP_ROOT"' EXIT
FIXTURES="$TMP_ROOT/fixtures"

"$PYTHON_BIN" -I -B "$PACKAGE/blocking_fix_fixture_builder_v1.py" \
  --root "$FIXTURES" --repo-root "$REPO_ROOT"
sha_of() { sha256sum "$1" | awk '{print $1}'; }

"$PACKAGE/action_anchor_rule_compare_v2.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v2.py" \
  "$FIXTURES/anchor_match_spec_v2.json" \
  "$(sha_of "$FIXTURES/anchor_match_spec_v2.json")" \
  > "$TMP_ROOT/anchor_match.out"
"$PACKAGE/action_anchor_rule_compare_v2.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v2.py" \
  "$FIXTURES/anchor_diff_spec_v2.json" \
  "$(sha_of "$FIXTURES/anchor_diff_spec_v2.json")" \
  > "$TMP_ROOT/anchor_diff.out"
"$PACKAGE/action_exclusion_reason_counts_v2.sh" \
  "$PACKAGE/formal_exclusion_reason_counts_v2.py" \
  "$FIXTURES/exclusion_spec_v2.json" \
  "$(sha_of "$FIXTURES/exclusion_spec_v2.json")" \
  > "$TMP_ROOT/exclusion_counts.out"
"$PACKAGE/action_k_filter_synthetic_v2.sh" \
  "$PACKAGE/formal_k_run_v6.py" \
  "$FIXTURES/k_synthetic_spec_v2.json" \
  "$(sha_of "$FIXTURES/k_synthetic_spec_v2.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/k_filter.out"

# User-approved local read of exactly the four fixed timeline JSON files.
# This calls prepare_binding only and emits no timeline body or parent identity.
(
  ulimit -t 180
  ulimit -v 4194304
  exec timeout --signal=TERM --kill-after=5s 180s \
    "$K_PYTHON_BIN" -I -B "$PACKAGE/test_real_timelines_prepare_binding_v1.py" \
      --repo-root "$REPO_ROOT" --package-root "$PACKAGE" \
      --work-root "$TMP_ROOT/real_timeline_binding"
) > "$TMP_ROOT/real_timeline_prepare_binding.out"

"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="MATCH" and p["difference_count"]==0 and len(p["parent_row_counts"])==2 and all(r["lidar_proxy_rows"]>0 and r["full_time_rule_rows"]>0 for r in p["parent_row_counts"])' "$TMP_ROOT/anchor_match.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="DIFFERENCES_REPORTED_REQUIRES_USER_INTERPRETATION" and p["difference_count"]==1 and len(p["parent_row_counts"])==2' "$TMP_ROOT/anchor_diff.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="COUNTED_D0_V0_ONLY" and p["total_count"]==3 and not p["A_exclusions_supported"]' "$TMP_ROOT/exclusion_counts.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="SYNTHETIC_FILTER_WIRING_PASS" and not p["actual_K_computed"] and p["filter_provenance"]["timeline_source_file_count"]==1' "$TMP_ROOT/k_filter.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="PASS" and p["operation"]=="prepare_binding_only" and p["timeline_file_count"]==4 and p["selected_parent_count"]==45 and p["selected_frozen_a_per_source"]==[12,10,10,13] and p["non_a_records_skipped_without_body_output"]==444 and not p["timeline_content_emitted"] and not p["actual_K_computed"]' "$TMP_ROOT/real_timeline_prepare_binding.out"
printf '%s\n' 'BLOCKING_FIX_POSITIVE_PASS'
