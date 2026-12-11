#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_anchor_inventory_fault_injection_v1.sh REPO_ROOT" >&2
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

"$PYTHON_BIN" -I -B "$PACKAGE/anchor_inventory_synthetic_fixture_v1.py" create \
  --root "$FIXTURES" --repo-root "$REPO_ROOT"

# Real certificate entry rejects non-real timeline bytes and incomplete scope.
expect_code 2 "$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_no_lf_spec.json" \
  "$(sha_of "$FIXTURES/certificate_no_lf_spec.json")" "$PACKAGE:$TOOLS" \
  > "$TMP_ROOT/no_lf.out" 2> "$TMP_ROOT/no_lf.err"
expect_code 2 "$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_missing_parent_spec.json" \
  "$(sha_of "$FIXTURES/certificate_missing_parent_spec.json")" "$PACKAGE:$TOOLS" \
  > "$TMP_ROOT/missing_parent.out" 2> "$TMP_ROOT/missing_parent.err"
expect_code 2 "$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_cross_role_parent_spec.json" \
  "$(sha_of "$FIXTURES/certificate_cross_role_parent_spec.json")" \
  "$PACKAGE:$TOOLS" \
  > "$TMP_ROOT/cross_role_parent.out" 2> "$TMP_ROOT/cross_role_parent.err"
expect_code 2 "$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_oversized_grid_spec.json" \
  "$(sha_of "$FIXTURES/certificate_oversized_grid_spec.json")" \
  "$PACKAGE:$TOOLS" \
  > "$TMP_ROOT/oversized_grid.out" 2> "$TMP_ROOT/oversized_grid.err"
deadline_started="$(date +%s)"
expect_code 124 "$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_deadline_spec.json" \
  "$(sha_of "$FIXTURES/certificate_deadline_spec.json")" \
  "$PACKAGE:$TOOLS" \
  > "$TMP_ROOT/deadline.out" 2> "$TMP_ROOT/deadline.err"
deadline_elapsed="$(( $(date +%s) - deadline_started ))"
if [[ "$deadline_elapsed" -gt 3 || -s "$TMP_ROOT/deadline.out" ]]; then
  echo "deadline action exceeded bound or emitted success output" >&2
  exit 1
fi

"$PACKAGE/action_anchor_timeline_certificate_v1.sh" \
  "$PACKAGE/formal_anchor_timeline_certificate_v1.py" \
  "$FIXTURES/certificate_spec.json" "$(sha_of "$FIXTURES/certificate_spec.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/certificate.json"
"$PYTHON_BIN" -I -B "$PACKAGE/anchor_inventory_synthetic_fixture_v1.py" finish \
  --root "$FIXTURES" --certificate "$TMP_ROOT/certificate.json"

# Real assembler rejects missing grids, altered proxy decisions, and array paths.
expect_code 2 "$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/proxy_missing_grid_assemble_spec.json" \
  "$(sha_of "$FIXTURES/proxy_missing_grid_assemble_spec.json")" \
  > "$TMP_ROOT/missing_grid.out" 2> "$TMP_ROOT/missing_grid.err"
expect_code 2 "$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/proxy_wrong_decision_assemble_spec.json" \
  "$(sha_of "$FIXTURES/proxy_wrong_decision_assemble_spec.json")" \
  > "$TMP_ROOT/wrong_decision.out" 2> "$TMP_ROOT/wrong_decision.err"
expect_code 2 "$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/proxy_array_path_assemble_spec.json" \
  "$(sha_of "$FIXTURES/proxy_array_path_assemble_spec.json")" \
  > "$TMP_ROOT/array_path.out" 2> "$TMP_ROOT/array_path.err"
expect_code 2 "$PACKAGE/action_anchor_inventory_assemble_v1.sh" \
  "$PACKAGE/formal_anchor_inventory_assemble_v1.py" \
  "$FIXTURES/proxy_oversized_certificate_assemble_spec.json" \
  "$(sha_of "$FIXTURES/proxy_oversized_certificate_assemble_spec.json")" \
  > "$TMP_ROOT/oversized_certificate.out" \
  2> "$TMP_ROOT/oversized_certificate.err"

grep -F 'exactly one trailing LF' "$TMP_ROOT/no_lf.err" > /dev/null
grep -F 'fixed timelines omit a declared parent' "$TMP_ROOT/missing_parent.err" > /dev/null
grep -F 'one parent cannot be declared in more than one role' "$TMP_ROOT/cross_role_parent.err" > /dev/null
grep -F 'preflight grid count exceeds limit' "$TMP_ROOT/oversized_grid.err" > /dev/null
grep -F 'row count differs' "$TMP_ROOT/missing_grid.err" > /dev/null
grep -F 'decisions differ from fixed timeline certificate' "$TMP_ROOT/wrong_decision.err" > /dev/null
grep -F 'must be JSON, not an array/store file' "$TMP_ROOT/array_path.err" > /dev/null
grep -F 'certificate row count exceeds limit' "$TMP_ROOT/oversized_certificate.err" > /dev/null
printf '%s\n' 'ANCHOR_INVENTORY_FAULT_INJECTION_PASS'
