VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I read every supplied artifact. This includes the request, the init draft, the approval template, the verbatim standing authorization and the remote shell script. It also includes the runner, the gate, the test file, the test stdout/stderr/exit evidence and the local test report. Finally, it includes the source projections, the source execution report, the source `SUMMARY.json` and `METHOD.json`, the remote controller `k_select_remote_v3.py`, the pinned transport, the coexistence validator, the base policy writer v8 and `AGENTS.md`.

I checked all seven blocking obligations against this text. I ran nothing. Shell, Python and coreutils behavior is reasoned from the source.

## Blocking Findings

None.

## Non-Blocking Findings

1. **Window id is not pinned.** In `update_k_bracket_reader_failure_readback_gate_v1.py`, `read_approval` checks `occupancy_window_id` only against the `WINDOW_ID` regex. It does not require the exact value `read2-final-20261105-hold`.
   - The template and the standing authorization fix this value.
   - The runner copies it into `SUMMARY.json`.
   - Pinning it would be a small hardening step. It is not an authorization escape, because hold/VPN/awake/mutex booleans are enforced exactly.

2. **Review SHA is format-checked only.** `review_response_sha256` is validated only by `valid_sha`. No tool compares it against a response file.
   - The operator must place the true SHA of this response in the approval.
   - This is procedural and not executable.

3. **The real script output is never parsed in testing.** The tests feed a synthetic payload to the real parser. Only `bash -n` was run on the real script.
   - I reasoned the script output against `parse_payload` and they are compatible:
     - GNU `base64 -w 0` emits no trailing newline.
     - The following `printf '\nEND…'` terminates the line.
     - A zero-byte stderr yields an empty line 4, which decodes to `b""`.
     - The total is exactly 8 lines.
   - Any mismatch would fail closed to `FAILED_NO_RETRY`, but it would consume the one shot.

4. **Negative coverage is meaningful but thin.** The following cases are not tested:
   - invalid base64;
   - size/SHA mismatch;
   - a nonzero return code or non-empty transport stderr;
   - the runner refusing when the gate is not open;
   - another `k_*` entry being open;
   - a mismatched approval runner/script/request SHA;
   - a tampered local `reader.stderr` at record-result.

   The code paths for all of these are present and fail closed on inspection.

5. **"Close before evidence is read" is a wording issue.** The runner decodes, verifies and writes `RECORD/reader.stderr` while the gate is still open. This is mechanical validation, not interpretation. Close and record-result precede any human use of the content. Wording only.

6. **A missing report aborts after the stderr payload.** If `report.json` is missing or over its cap, the script exits nonzero after the stderr payload has been printed. The result is `FAILED_NO_RETRY` with the base64 retained only in `stdout.bin`.
   - This is acceptable fail-closed behavior.
   - `report.json` should exist, because the controller created it with `open(..., "xb")`.

7. **Preflight values are not re-checked locally.** The local parser checks the `PREFLIGHT` field count only. The remote `awk` hard gate is the enforcement point, and that is adequate.

## Evidence

### 1. Source binding

The source constants are identical across the runner, the gate, the request, the init draft and the approval-relevant fields:
- `SOURCE_ENTRY=k_bracket_real_v1_read_reapply1`
- `SOURCE_SUMMARY_SHA256=2740e0d37613…`
- `SOURCE_STDOUT_SHA256=c624c2b7…`
- `SOURCE_STATUS=FAILED_NO_RETRY`
- `REMOTE_ROOT=/mnt/disk1/…/k_bracket_real_v1_20261106`

The supplied source `ATTEMPT1/SUMMARY.json` has SHA `2740e0d37613…` and status `FAILED_NO_RETRY`. This confirms the corrected value; the preserved V1 failure had transcribed `…37693…`.

Fail-closed checks:
- **Gate `--mode init`:**
  - requires an exact `INIT_KEYS` set;
  - requires each pin to equal its constant;
  - runs `validate_source_files()` (plain file, SHA, status);
  - requires the policy source status.
- **Gate `--mode open` (`build`):** repeats `validate_entry`, `validate_source_files` and the source policy status check.
- **Runner `validate_policy`:** rechecks the source status and every entry pin.
- **Remote root:** the script hardcodes the same `root`.

### 2. Minimal server read

`k_bracket_reader_failure_readback_v1.sh` runs under `set -euo pipefail` and touches only the following:
- `/proc/loadavg`, `/proc/meminfo` and `/proc/pressure/io`;
  - malformed fields are rejected by `grep`/`awk exit 2`/regex checks;
  - the hard gate is `awk` with thresholds 24, 8388608 KiB, 10 and 5, applied before the file read.
- `reader.stderr`:
  - checked with `test -e/-f/! -L`;
  - its size is read with `stat` and capped with `-le 1048576`;
  - it is read with `sha256sum` and `base64`.
- `report.json`: checked with `test -e/-f/! -L`, sized with `stat` and capped at 134217728, then emitted as `CONTENT_NOT_READ`.
- `date` at start and finish.

There is no `ls`/`find` and no write, `rm` or `mv`. The remote command `env -i … bash --noprofile --norc -s` is wrapped in nice 19 and `timeout -k 5 120`. The local timeout is 150.

### 3. Payload integrity

Runner `parse_payload`:
- requires exactly 8 lines, with fixed tags at each index;
- checks the size bound;
- decodes with `b64decode(validate=True)`;
- requires `len(content)==size` and `digest(content)==remote_sha`;
- checks `END` exactness;
- requires the `REPORT_META … CONTENT_NOT_READ` marker with its size bound;
- requires the exact `READBACK_COMPLETE\t1`.

`run()` accepts PASS only when `returncode==0 and not stderr_raw` and parsing succeeds. Any other outcome is `FAILED_NO_RETRY`.

The runner writes only `RECORD/{METHOD.json, stdout.bin, stderr.bin, reader.stderr, SUMMARY.json}`. `RECORD` is created with `mkdir` and the streams with `xb`.

### 4. Policy and one-shot behavior

- **Switch set:** gate `true_switches` requires the present switch set to equal `AUTH`, the three named switches. Open sets only those to true. The runner requires `true_auth == ALLOWED_TRUE`.
- **Other K actions:** open refuses if any other `k_*` entry has `execution_forbidden is False`.
- **One-shot:** open requires:
  - `attempts_started==0`;
  - `NOT_STARTED`;
  - the locked status;
  - `RECORD` absent.

  The runner refuses if `RECORD` exists.
- **Close:**
  - binds the expected-before value to the open audit's `policy_sha256_after`;
  - requires the started fact to equal the existence of `RECORD`;
  - sets all switches false and `execution_forbidden=True`;
  - calls `require_locked`.
- **Record-result:**
  - requires a locked `CLOSED_PENDING_RESULT` entry;
  - binds summary schema, entry, source, root, runner, script and request;
  - for PASS, checks the local `reader.stderr` SHA and size;
  - stays locked.
- **Base writer:** `base.write_entry` keeps non-target entries and key order unchanged, writes the audit before replacement, and replaces atomically.

### 5. Approval and coexistence

- **Gate `read_approval`:**
  - requires the exact key set, `APPROVAL_KEYS_BASE ∪ APPROVAL_FIELDS`;
  - requires `attempt_number==1`;
  - requires a non-empty verbatim string;
  - enforces hold true, released false, VPN, awake and K-mutex;
  - requires an integer quiet period of at least 20;
  - requires `review_status PASS`;
  - requires four valid SHAs.
- **Open:** binds the runner/script/request SHAs to the entry.
- **Coexistence:** `generic_coexistence_evidence_v1.validate_approval_fields` handles both paths:
  - running=false requires all five fields to be null;
  - running=true requires an absolute plain decision file, the exact SHA, the schema, and three matching fields.

  Both the gate and the runner additionally verify the actual SHA of `OTHER_MAINLINE_REPLY_V1.md`.

### 6. Tests

`test_k_bracket_reader_failure_readback_v1.py` loads the real gate and runner files, so the embedded SHA self-checks pass. It uses a policy copy, keeps the real `SOURCE_RECORD` files, and replaces only `runner.subprocess.Popen`.

`FakeProcess` asserts:
- `shell is False`;
- stdin bytes equal the script bytes;
- the argv tail is the exact bash command.

Coverage:
- three full flows: running=false, running=true with the real WK decision, and an extra payload line leading to `FAILED_NO_RETRY`, still locked;
- three negatives.

`TEST_STDOUT_V2.txt` shows twelve audit lines whose SHAs are consistent with the flows:
- identical init SHA across flows;
- identical open SHA for the two running=false flows;
- a distinct open SHA for running=true.

It ends with the PASS line. Stderr is empty and the exit code is 0. The report's SHAs match the supplied files.

### 7. Standing authorization

`USER_CONTINUOUS_AUTHORIZATION_VERBATIM_V1.txt` authorizes one fixed whitelist readback of `reader.stderr`, with `report.json` limited to metadata and no content read.

It also requires:
- a fresh Opus 5.5 PASS;
- SHA bindings;
- escalation only for the exact runner command.

It excludes B, targets, DB, maps, unauthorized arrays, GPU, A4 and training, as well as contract or K-rule edits. Only the user may freeze K. The request's §6 command is the exact `-I -B` runner invocation, and §7 states that PASS does not freeze K or authorize numeric reads.

## Limits

- I did not execute any code, the shell, SSH or the tests.
- I did not see the following and did not verify them beyond what the supplied text shows:
  - the real `execution_policy.json` and the policy SHA `b46a5a09…`;
  - the existence of the WK decision/reply files;
  - the preserved `TEST_*_V1.txt` files.
- Bash and coreutils behavior (`base64 -w 0`, `stat`, `set -e` with command substitution) is assumed to follow GNU semantics.
- This PASS covers engineering readiness only. It does not cover any K interpretation, a K freeze, or later repair, upload or read actions.