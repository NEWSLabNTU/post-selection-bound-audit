#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_synthetic_positive_v1.sh REPO_ROOT" >&2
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
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" create \
  --root "$FIXTURES" --repo-root "$REPO_ROOT"

sha_of() { sha256sum "$1" | awk '{print $1}'; }

"$PACKAGE/action_missing_ego_pose_count_v1.sh" \
  "$PACKAGE/formal_missing_ego_pose_count_v1.py" \
  "$FIXTURES/missing_clear_spec.json" "$(sha_of "$FIXTURES/missing_clear_spec.json")" \
  > "$TMP_ROOT/missing_clear.out"
"$PACKAGE/action_anchor_rule_compare_v1.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v1.py" \
  "$FIXTURES/anchor_match_spec.json" "$(sha_of "$FIXTURES/anchor_match_spec.json")" \
  > "$TMP_ROOT/anchor_match.out"
"$PACKAGE/action_anchor_rule_compare_v1.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v1.py" \
  "$FIXTURES/anchor_diff_spec.json" "$(sha_of "$FIXTURES/anchor_diff_spec.json")" \
  > "$TMP_ROOT/anchor_diff.out"
"$PACKAGE/action_exclusion_reason_counts_v1.sh" \
  "$PACKAGE/formal_exclusion_reason_counts_v1.py" \
  "$FIXTURES/exclusion_spec.json" "$(sha_of "$FIXTURES/exclusion_spec.json")" \
  > "$TMP_ROOT/exclusion_counts.out"
"$PACKAGE/action_k_filter_synthetic_v1.sh" \
  "$PACKAGE/formal_k_run_v5.py" \
  "$FIXTURES/k_synthetic_spec.json" "$(sha_of "$FIXTURES/k_synthetic_spec.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/k_filter.out"
(
  ulimit -t 180
  ulimit -v 4194304
  exec timeout --signal=TERM --kill-after=5s 180s \
    "$K_PYTHON_BIN" -I -B -c 'import pathlib,sys; package=pathlib.Path(sys.argv[1]); tools=pathlib.Path(sys.argv[2]); sys.path[:0]=[str(package),str(tools)]; import formal_k_run_v5 as run; m=run._load_exact_dependency("formal_k_math_v2", tools/"formal_k_math_v2.py", "536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5"); s=run._load_exact_dependency("formal_k_select_v3", tools/"formal_k_select_v3.py", "3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc"); assert s.select_level.__module__==m.__name__' "$PACKAGE" "$TOOLS"
)
SOURCE_SHA="$(sha_of "$FIXTURES/batch_sources.synthetic")"
"$PACKAGE/action_batch_source_guard_synthetic_v1.sh" \
  "$PACKAGE/formal_batch_source_guard_v1.py" \
  "$FIXTURES/batch_guard_spec.json" "$(sha_of "$FIXTURES/batch_guard_spec.json")" \
  "$SOURCE_SHA" > "$TMP_ROOT/batch_guard.out"

"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="CLEAR" and p["missing_count"]==0' "$TMP_ROOT/missing_clear.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="MATCH" and p["difference_count"]==0' "$TMP_ROOT/anchor_match.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="DIFFERENCES_REPORTED_REQUIRES_USER_INTERPRETATION" and p["difference_count"]==1 and not p["materiality_decision_made"]' "$TMP_ROOT/anchor_diff.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="COUNTED_D0_V0_ONLY" and p["total_count"]==3 and not p["A_exclusions_supported"]' "$TMP_ROOT/exclusion_counts.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="SYNTHETIC_FILTER_WIRING_PASS" and len(p["filtered_parents"][0]["record_ids"])==1 and not p["actual_K_computed"]' "$TMP_ROOT/k_filter.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="PASS" and p["mode"]=="SYNTHETIC" and p["observed_expiry_margin_seconds"]==3000 and p["excluded_D0_parent_absent"]' "$TMP_ROOT/batch_guard.out"
printf '%s\n' 'SYNTHETIC_POSITIVE_PASS'
