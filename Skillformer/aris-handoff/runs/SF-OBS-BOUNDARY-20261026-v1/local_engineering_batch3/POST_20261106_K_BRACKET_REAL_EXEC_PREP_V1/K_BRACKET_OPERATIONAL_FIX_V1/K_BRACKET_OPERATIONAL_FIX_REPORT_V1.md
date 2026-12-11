# K bounded-bracket reader operational fix report v1

## Outcome

The failed real reader did not reach any numeric array.  The fixed whitelist
readback returned exactly `policy freeze binding differs` and showed an empty
`report.json`.  The failure is a schema-adaptation defect:

- the authenticated input-only K policy binds the role-freeze SHA at
  `input_only_K.control_sha256.freeze`;
- the shared extraction-era validator accepts only `role_freeze.sha256`;
- `formal_k_boundary_v6.py`, and later `k_select_input_stream_v1.py`, passed the
  K policy directly to that legacy validator.

The authenticated value is the same SHA in both places.  This is not a data,
role, threshold, or K-rule mismatch.

## Versioned fix

- `formal_k_boundary_v7.py` authenticates the original K policy bytes, extracts
  only `input_only_K.control_sha256.freeze`, constructs a validation-only
  projection with `role_freeze.sha256`, and runs the unchanged shared role
  validator on that projection.  The original policy is still used for all K
  authorization checks.
- `k_select_input_stream_v2.py` reuses the v7 role result instead of making a
  second call to the extraction-era validator.
- `k_select_worker_v4.py` imports the v7 gate and input-stream v2 and reuses the
  already authenticated frozen roles.
- `k_select_common_v4.py`, `k_select_gate_v4.py`, `k_select_runner_v4.py`, and
  `k_select_remote_v4.py` pin the versioned files and otherwise retain the v3
  action protocol.

Changed-file SHA-256 values:

- `formal_k_boundary_v7.py`: `479bef0ec54e4bdb51e5d2385c4b4c95ce373d53bc71184bc875aa1e26e9ea24`
- `k_select_input_stream_v2.py`: `271f09d3fb7b22027086cf39ade6fe1cb1594a9eb14ba78279f9e265ed02dc35`
- `k_select_worker_v4.py`: `b620c436f9a637ac665a92376d6ec3603b5e6d240228a070b8af8b1602549d28`
- `k_select_common_v4.py`: `ccb006fe786efc2bfc1debb0dfdd96d6cc61a880fef955175f85103bcaf8ca9d`
- `k_select_gate_v4.py`: `8d81f7ecd8978952ca0827b6ec441e289a3bd1f5860c2a3cadfb6bd97536bad1`
- `k_select_runner_v4.py`: `0745a4d96a424a93a2aff127e1ce3709ce80ee4508293c2d096827cf748f4046`
- `k_select_remote_v4.py`: `04e86548a174cbe8db8091a2213f8ac9bf14858d302110a74eba7b253d39374d`

## Tests

The boundary test used the exact real upload/read plans and a real policy copy.
It authenticated all 443 frozen parents, rejected a wrong freeze binding,
initialized/opened/closed the gate, and reached one shell-free SSH `Popen`
boundary without connecting to a server.  Result:
`test-evidence/BOUNDARY_V4_6e33cbb5/TEST_RESULT.json`.

The worker test used the real store, loader, input stream and worker v4 on
synthetic data.  The policy deliberately omitted the legacy top-level
`role_freeze` field.  It produced 32 complete A rows and 31 proxy rows, was
byte-equivalent to worker v2 on the registered result, preserved GO/STOP
sensitivity, rejected a tampered module, and preserved the structured STOP for
an invalid minimum candidate.  Result:
`test-evidence/WORKER_V4_3cd6cf50/TEST_RESULT.json`.

Historical failed test evidence is preserved.  One failure exposed the second
legacy-validator call in input stream v1; that is why input stream v2 exists.

## Finalized execution package

Only the new remote root may be written:
`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v2_20261106`.
It must not already exist.

- upload entry: `k_bracket_real_v2_upload`
- read entry: `k_bracket_real_v2_read`
- upload plan: `766dd3f02fefae95113616f4ba445c1657b9a07b847865efdc4d6e52bb45635a`
- read plan: `c77dd129ca5742ed5bc7db5594643e6417eb9e19db508d842deaa35110f8b956`
- spec: `8dd3c3e2f3eb1f75ce10cd012041bfea8d549046d4b71744c58afcf6fb742821`
- control request v2: `7ec21c6997ed4ae2af3696a26864da201c9104b367c449fa804a77522d041590`
- control policy v2: `ae4a58b57f1149828193ed441785c3a3a189a70b206dcef8960da02890c489c9`
- request document: `0a5f2086a11c4a7f2025d4abf717e771ef5c56728bcc69bc6455aa17b9ef5bc6`
- upload closure: 262 files, 6,183,598 bytes

The control policy retains D0/A input-only scope, the registered K parameters,
the original contract/preregistration/parents/freeze bindings, and
`actual_K_frozen=false`.  It adds only the current standing operational-fix
authorization SHA and pins the versioned request/tools.

## Boundaries

No B, targets, DB, map, exclusions, unauthorized arrays, GPU, A4, training,
contract change, preregistration change, K-rule change, K computation, or K
freeze occurred.  No server connection or real-policy modification occurred
during the fix or tests.  Upload and final read remain separate one-shot actions
and require the fresh review response to be bound into their approval records.
Even a successful GO/STOP result does not freeze K; explicit user freeze is the
next and only permitted decision after engineering acceptance.
