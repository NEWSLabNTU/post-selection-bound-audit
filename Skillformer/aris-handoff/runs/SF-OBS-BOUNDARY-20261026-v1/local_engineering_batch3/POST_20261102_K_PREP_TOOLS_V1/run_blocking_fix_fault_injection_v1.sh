#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: run_blocking_fix_fault_injection_v1.sh REPO_ROOT" >&2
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

# B3: real comparator entry rejects zero-row and one-sided/missing-parent scopes.
expect_code 2 "$PACKAGE/action_anchor_rule_compare_v2.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v2.py" \
  "$FIXTURES/anchor_zero_spec_v2.json" \
  "$(sha_of "$FIXTURES/anchor_zero_spec_v2.json")" \
  > "$TMP_ROOT/anchor_zero.out" 2> "$TMP_ROOT/anchor_zero.err"
grep -F 'lidar_proxy_rows=0 full_time_rule_rows=0' "$TMP_ROOT/anchor_zero.err" > /dev/null
expect_code 2 "$PACKAGE/action_anchor_rule_compare_v2.sh" \
  "$PACKAGE/formal_anchor_rule_compare_v2.py" \
  "$FIXTURES/anchor_missing_parent_spec_v2.json" \
  "$(sha_of "$FIXTURES/anchor_missing_parent_spec_v2.json")" \
  > "$TMP_ROOT/anchor_missing.out" 2> "$TMP_ROOT/anchor_missing.err"
grep -F 'lidar_proxy_rows=1 full_time_rule_rows=0' "$TMP_ROOT/anchor_missing.err" > /dev/null

# B2 boundary remains D0/V0 only; A is still unsupported.
expect_code 2 "$PACKAGE/action_exclusion_reason_counts_v2.sh" \
  "$PACKAGE/formal_exclusion_reason_counts_v2.py" \
  "$FIXTURES/exclusion_A_fault_spec_v2.json" \
  "$(sha_of "$FIXTURES/exclusion_A_fault_spec_v2.json")" \
  > "$TMP_ROOT/exclusion_A.out" 2> "$TMP_ROOT/exclusion_A.err"

# B1 accepts exactly one LF and rejects a timeline with no LF.
expect_code 2 "$PACKAGE/action_k_filter_synthetic_v2.sh" \
  "$PACKAGE/formal_k_run_v6.py" \
  "$FIXTURES/k_no_lf_fault_spec_v2.json" \
  "$(sha_of "$FIXTURES/k_no_lf_fault_spec_v2.json")" \
  "$PACKAGE:$TOOLS" > "$TMP_ROOT/k_no_lf.out" 2> "$TMP_ROOT/k_no_lf.err"

# B3/B4: use temporary synthetic policy and controls, then call the real k_gate.
# The test includes the requested positive and seven negative cases.
(
  ulimit -t 180
  ulimit -v 4194304
  exec timeout --signal=TERM --kill-after=5s 180s \
    "$K_PYTHON_BIN" -I -B "$PACKAGE/test_formal_k_gate_v6.py" \
      --repo-root "$REPO_ROOT" --package-root "$PACKAGE" \
      --temp-root "$TMP_ROOT/k_gate_controls"
) > "$TMP_ROOT/k_gate_dynamic.out"
"$PYTHON_BIN" -I -B -c 'import json,sys; p=json.load(open(sys.argv[1])); assert p["status"]=="PASS" and p["real_k_gate_called"] and p["synthetic_policy_and_controls_in_temp"] and not p["real_execution_policy_read"] and not p["actual_K_run"] and len(p["cases"])==8 and sum(c["observed"]=="REJECT" for c in p["cases"])==7' "$TMP_ROOT/k_gate_dynamic.out"
printf '%s\n' 'BLOCKING_FIX_FAULT_INJECTION_PASS'
