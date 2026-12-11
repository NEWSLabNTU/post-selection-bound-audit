#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_synthetic_fault_injection_v1.sh REPO_ROOT" >&2
  exit 64
fi
REPO_ROOT="$(cd "$1" && pwd -P)"
PACKAGE="$REPO_ROOT/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1"
TOOLS="$REPO_ROOT/aris-handoff/tools"
PYTHON_BIN="${PYTHON_BIN:-python3}"
TMP_ROOT="$(mktemp -d)"
trap 'rm -rf -- "$TMP_ROOT"' EXIT
FIXTURES="$TMP_ROOT/fixtures"
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" create \
  --root "$FIXTURES" --repo-root "$REPO_ROOT"
sha_of() { sha256sum "$1" | awk '{print $1}'; }
expect_code() {
  expected="$1"
  shift
  set +e
  "$@"
  actual="$?"
  set -e
  if [[ "$actual" -ne "$expected" ]]; then
    echo "expected exit $expected, got $actual: $*" >&2
    exit 1
  fi
}

# Real missing-row entry: a valid finding must be fully itemized and stop with 3.
expect_code 3 "$PACKAGE/action_missing_ego_pose_count_v1.sh" \
  "$PACKAGE/formal_missing_ego_pose_count_v1.py" \
  "$FIXTURES/missing_found_spec.json" "$(sha_of "$FIXTURES/missing_found_spec.json")" \
  > "$TMP_ROOT/missing_found.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["missing_count"]==2 and len(p["missing_rows"])==2 and any(r["ego_pose_token_is_null"] and r["ego_pose_token_hex"] is None for r in p["missing_rows"]) and not p["automatic_continue_authorized"]' "$TMP_ROOT/missing_found.out"

# Real entries reject a caller-injected wrong authenticated spec hash.
expect_code 2 "$PACKAGE/action_missing_ego_pose_count_v1.sh" \
  "$PACKAGE/formal_missing_ego_pose_count_v1.py" \
  "$FIXTURES/missing_clear_spec.json" "$(printf '0%.0s' {1..64})" \
  > "$TMP_ROOT/wrong_sha.out" 2> "$TMP_ROOT/wrong_sha.err"

# Inject unsupported A exclusion scope and unsupported A anchor-comparison scope.
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case exclusion_A_role
expect_code 2 "$PACKAGE/action_exclusion_reason_counts_v1.sh" \
  "$PACKAGE/formal_exclusion_reason_counts_v1.py" \
  "$FIXTURES/exclusion_fault_spec.json" "$(sha_of "$FIXTURES/exclusion_fault_spec.json")" \
  > "$TMP_ROOT/exclusion_fault.out" 2> "$TMP_ROOT/exclusion_fault.err"
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case anchor_add_A_role
expect_code 2 "$PACKAGE/action_anchor_rule_compare_v1.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v1.py" \
  "$FIXTURES/anchor_fault_spec.json" "$(sha_of "$FIXTURES/anchor_fault_spec.json")" \
  > "$TMP_ROOT/anchor_fault.out" 2> "$TMP_ROOT/anchor_fault.err"

# The real K v5 diagnostic entry invokes the real pinned filter and rejects
# duplicate parent/grid identities plus a tampered full-timeline SHA.
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case k_duplicate_grid
expect_code 2 "$PACKAGE/action_k_filter_synthetic_v1.sh" \
  "$PACKAGE/formal_k_run_v5.py" \
  "$FIXTURES/k_fault_spec.json" "$(sha_of "$FIXTURES/k_fault_spec.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/k_duplicate.out" 2> "$TMP_ROOT/k_duplicate.err"
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case k_timeline_sha
expect_code 2 "$PACKAGE/action_k_filter_synthetic_v1.sh" \
  "$PACKAGE/formal_k_run_v5.py" \
  "$FIXTURES/k_timeline_fault_spec.json" "$(sha_of "$FIXTURES/k_timeline_fault_spec.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/k_sha.out" 2> "$TMP_ROOT/k_sha.err"

# Production batch guard walks its hard-coded SHA path and rejects the
# synthetic source. Synthetic mode injects each remaining semantic fault.
expect_code 2 "$PACKAGE/action_batch_source_guard_v1.sh" \
  "$PACKAGE/formal_batch_source_guard_v1.py" \
  "$FIXTURES/batch_guard_spec.json" "$(sha_of "$FIXTURES/batch_guard_spec.json")" \
  > "$TMP_ROOT/batch_prod_sha.out" 2> "$TMP_ROOT/batch_prod_sha.err"
SOURCE_SHA="$(sha_of "$FIXTURES/batch_sources.synthetic")"
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case batch_forbidden_parent
expect_code 2 "$PACKAGE/action_batch_source_guard_synthetic_v1.sh" \
  "$PACKAGE/formal_batch_source_guard_v1.py" \
  "$FIXTURES/batch_guard_parent_fault_spec.json" "$(sha_of "$FIXTURES/batch_guard_parent_fault_spec.json")" \
  "$SOURCE_SHA" > "$TMP_ROOT/batch_parent.out" 2> "$TMP_ROOT/batch_parent.err"
"$PYTHON_BIN" -I -B "$PACKAGE/synthetic_fixture_builder_v1.py" mutate --root "$FIXTURES" --case batch_short_expiry
expect_code 2 "$PACKAGE/action_batch_source_guard_synthetic_v1.sh" \
  "$PACKAGE/formal_batch_source_guard_v1.py" \
  "$FIXTURES/batch_guard_expiry_fault_spec.json" "$(sha_of "$FIXTURES/batch_guard_expiry_fault_spec.json")" \
  "$SOURCE_SHA" > "$TMP_ROOT/batch_expiry.out" 2> "$TMP_ROOT/batch_expiry.err"
printf '%s\n' 'SYNTHETIC_FAULT_INJECTION_PASS'
