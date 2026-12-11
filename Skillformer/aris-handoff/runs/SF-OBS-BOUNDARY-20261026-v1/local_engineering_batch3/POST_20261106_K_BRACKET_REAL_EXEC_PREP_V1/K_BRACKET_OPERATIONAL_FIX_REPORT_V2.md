# K bounded-bracket operational fix report v2

## Outcome

The two operational issues that had to be closed before asking for a real K
action approval are fixed locally:

1. The upload and read approval templates now contain every field consumed by
   `k_select_common_v3.validate_approval` and the fixed-SHA generic coexistence
   validator.
2. The exact 261-item upload package and complete runner stdin payload have
   been reconstructed using the runner v3 byte algorithm and both pass their
   2 MiB caps.

No server connection, policy edit, numeric-array read, K computation, K freeze,
A4 action, GPU action or training occurred.

## Preserved reviewed bytes

The following files in `FINALIZED_REAL_BUNDLE_V2` are byte-identical to the
package reviewed by Claude Opus 5.5:

- `spec.json`: `0ebffb6adae835d42f470d9587ccfd31f27e9383bacb49ae83f6c52ac534a89b`
- `dependency_lock.json`: `85099d5dccca92945026e8c77f34b06aed762fec07e56f7e3d1914ed47ff7d09`
- `upload_plan.json`: `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`
- `read_plan.json`: `11a77f889c2df2593a29f4a7a7d6227cb889b90880d2c5afa48c3cc8d9ebb7ec`

Thus the exact authorized K request, uploaded closure, roles, thresholds,
worker chain and existing authorization SHA bindings did not change.

## Approval-template correction

New templates:

- upload: `b0326cecf0e0e22cdf92b2a096d1762b16ecf2404aa0a818ff5c94f6f279222a`
- read: `caddcca758d103963c5c44bfeed63eaa198e65df71fcf1d028b7e9cd44b9685e`

Both include the occupancy guarantee/release, VPN, local-awake, K mutex,
quiet-window integer, running boolean and all five generic coexistence fields.
All runtime facts remain obvious placeholders, so neither template can be used
as an approval.  A real approval must replace them with the user's exact facts.

The test instantiated both templates with `running=false` and all five
coexistence fields null, then passed the real v3 `validate_approval`.  It also
proved rejection when one required field was absent, the quiet window was 59
minutes, or a coexistence field was non-null while `running=false`.

## Exact transport-cap calculation

`transport_payload_cap_report_v1.json` SHA-256:
`acfdbe05c9b911783e9c05bfc415ee6227b102bdba91dcc9235cdd6deda1679b`.

- files: 261
- canonical unpacked package: 8,252,760 B
- deterministic gzip: 1,358,434 B
- base64 package: 1,811,248 / 2,097,152 B (margin 285,904 B)
- complete stdin payload including config and exact `k_select_remote_v3.py`:
  1,851,447 / 2,097,152 B (margin 245,705 B)

The calculation uses a maximum-length ISO server-expiry value, so it is
conservative for the concrete approval-time cutoff.

## Anchor-decision provenance

The existing executable request is deliberately unchanged.  A separate
provenance record (SHA-256
`6b47b55faca70617a997a9ea27192a1a524287a542e3615980ce61c25b14c089`)
pins the authoritative user wording from `AMENDMENT_REQUEST.md` and records
that both historical labels refer to the same bounded Plan B decision.  The
labels are not algorithm branches.  This closes the documentation ambiguity
without changing the exact authorized K request SHA.

## Test evidence

- test script SHA-256:
  `8fbf58c68ea86fd38ea5646682bc90c7bc5a2d7863c2371bf61b9e291bd931f6`
- result SHA-256:
  `10190bf3d7e6c0169317b669b970eb573bb7708eb5f96681958686e7f209886a`
- exit code: 0
- status: PASS

## Remaining gates

The v2 operational fix requires a limited cross-family review before either
action can be submitted for user approval.  Even after that review, upload and
read remain separate user-approved server actions.  A successful read does not
freeze K; the user must explicitly freeze K before A4.  Formal training remains
downstream of K freeze, A4 and the training/GPU gates.

