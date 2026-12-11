# K bounded-bracket final read engineering report V1

Status: `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`

This is an engineering result, not a K freeze, scientific conclusion, A4
unlock, or training authorization.

## Selection result

- Registered selection status: `SELECTED_PENDING_USER_FREEZE`.
- Selected vector: `K_E=4`, `K_M=2`, `K_N=2`, with `n_min=30`.
- Each of E, M, and N used the registered minimum-candidate fallback:
  `NO_PASSING_CANDIDATE_MINIMUM_FALLBACK`.
- The registered-proxy and complete-input-only sensitivity paths selected the
  same vector `(4, 2, 2)` at every level.
- `all_E_M_N_selected_K_identical=true` means the two sensitivity paths agree
  at E, M, and N; it does not mean the three level values are numerically equal.
- `first_divergent_or_invalid_level=null`.
- `GO_requires_explicit_user_K_freeze=true`.
- `actual_K_frozen=false`.
- `all_parents_stable_claimed=false`; this report does not claim that every
  parent cell is stable.

## Scope and boundary evidence

- D0/A input-only scope: 78,450 records over 219 parent logs.
- `A_future_read=false`.
- `B_access=false`.
- `registered_K_rule_unchanged=true`.
- No B, targets, DB, map, unauthorized array, GPU, A4, or training action was
  performed by this final step.
- The report status is a GO for the already registered bounded-bracket
  sensitivity check. It does not authorize executor reselection or freeze K.

## Operational defect and versioned repair

The preceding failed reader never reached a numeric array. The fixed whitelist
readback returned exactly `policy freeze binding differs`. The authenticated
input-only policy stored the same role-freeze SHA under
`input_only_K.control_sha256.freeze`, while the shared extraction-era validator
expected `role_freeze.sha256`.

The versioned repair authenticates the original policy bytes, constructs only
a validation projection for the legacy role validator, and leaves the original
policy, data roles, thresholds, and K rule unchanged. The final runner is
`k_select_runner_v4.py`, SHA-256
`0745a4d96a424a93a2aff127e1ce3709ce80ee4508293c2d096827cf748f4046`.

## Fresh cross-family reviews used by this sequence

All reviewers were Anthropic `claude-opus-5-5`, Claude family, fresh
single-turn, cross-family, with no retry.

1. Failure-readback package: PASS, 0 blocking. Response SHA-256
   `eeeb8328ae5ba28995fe9e2fd6a0fd324b8c02260be5b8057dbf404737dd8f97`;
   cost US$0.436664.
2. Operational-fix package: PASS, 0 blocking. Response SHA-256
   `59d22d2c99fec8b03d5403756038d9b48b4d1abef6431fb5903a32aaddb2490c`;
   cost US$1.205168.
3. Final-read action package: PASS, 0 blocking. Response SHA-256
   `62c8206d025ff746b4fbb91eb71a36a848501bb119f12d2783d499ec33d782cd`;
   cost US$1.033580.

Cumulative cost under the user's four-call/US$7 standing authorization was
US$2.675412. Three calls were used; one authorized call remained unused.

## Upload and final read execution

The versioned upload ran once and passed: 262 files were verified, with no
missing, extra, or SHA-mismatched file. The final read then ran once.

- Local read interval (UTC):
  `2026-11-05T18:25:07.944781+00:00` to
  `2026-11-05T18:29:17.434219+00:00`.
- Server read interval (UTC):
  `2026-11-05T18:22:30.005948+00:00` to
  `2026-11-05T18:26:36.261851+00:00`.
- Reader exit: `0`.
- Reader wall time: `216.0784624850021` seconds.
- Worker elapsed time: `215.78161209999962` seconds.
- Gate sample 1: load1 `8.35`, MemAvailable `46,836,700 KiB`, I/O PSI
  some/full avg60 `0.04/0.03`.
- Gate sample 2: load1 `7.88`, MemAvailable `44,782,656 KiB`, I/O PSI
  some/full avg60 `0.02/0.01`.
- Report: 23,555,115 bytes, SHA-256
  `2a4b376213d005d11bbf47cbce0dae32c8d1aa5e893b56a8617a5e291c7695ba`.
- `stdout.bin`: 31,436,145 bytes, SHA-256
  `80cef3e80f895328a73ba78739a58ef89e8c3a401a144eccac9ea2ea3e653377`.
- `stderr.bin`: 0 bytes, SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `SUMMARY.json`: SHA-256
  `4f5260c33996fa2ee6d5497265b8b6883d85133c13a73a5325973a1d86707ba1`.
- No retry, cleanup, or automatic reconnect occurred.

## Final policy and hold state

- Gate result recorded as `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`.
- Final real execution-policy SHA-256:
  `410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e`.
- `execution_forbidden=true`; all authorization switches are false; no action
  remains open.
- `read2-final-20261105-hold` remains active and unreleased.

The only next permitted decision is the user's explicit K freeze. Until that
decision, K remains unfrozen and no A4 or training step is authorized.
