# K bounded-bracket action 1 — upload execution request v1

Status: **PREPARED; NOT AUTHORIZED**

This request covers only the one-shot `upload` action for entry
`k_bracket_real_v1_upload`.  It writes the reviewed 261-item text/control
closure to the unique remote root
`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`.
It does not read numeric arrays, compute K, freeze K, start A4, use a GPU or
train a model.

## Fixed bindings

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- upload plan SHA-256:
  `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`
- spec SHA-256:
  `0ebffb6adae835d42f470d9587ccfd31f27e9383bacb49ae83f6c52ac534a89b`
- dependency-lock SHA-256:
  `85099d5dccca92945026e8c77f34b06aed762fec07e56f7e3d1914ed47ff7d09`
- exact K authorization SHA-256:
  `086459b7b9f185d9b5edaabb0aeec786a38e04e67c58c0c18bee6c97cab33e80`
- clock SHA-256:
  `f3ba4c033f9c8aae3b229f1c2ec3b3effb5e67858d684a0569b77494e7119835`
- gate v3 SHA-256:
  `7b572e55e5346400f540967681632d18bfbe99e88507b45112bc22e15c4ca259`
- runner v3 SHA-256:
  `569690e5f5e8bdb9e6fbe3856264ba36cd701c41c3a8df61200c7b9cc00ba544`
- finalized-package review response SHA-256:
  `54d31722afdeb639b51c5c261230f8022ea9a531812b3673ba896d7010d41737`
- operational-fix review response SHA-256:
  `9bb5d77bd5288da0f3f84e55d12f131709362132e9fb35a062a9d551eb5d2b7a`
- validator-shaped upload approval template SHA-256:
  `b0326cecf0e0e22cdf92b2a096d1762b16ecf2404aa0a818ff5c94f6f279222a`
- exact transport-cap report SHA-256:
  `acfdbe05c9b911783e9c05bfc415ee6227b102bdba91dcc9235cdd6deda1679b`

The payload is 1,851,447 / 2,097,152 B, leaving 245,705 B of stdin
transport margin.  The encoded package leaves 285,904 B of remote cap margin.

## Required live user facts

Before init/open, the user must explicitly bind this request and confirm:

- one occupancy-window ID, guaranteed active and not released;
- VPN connected and local machine awake;
- K mainline mutex released;
- no other-mainline preflight/launch for at least 60 minutes;
- whether another-mainline work is currently running.  If false, all five
  coexistence fields must be JSON null; if true, the fixed generic coexistence
  evidence must be supplied;
- one attempt only, no retry, cleanup or automatic reconnect;
- only the exact runner command may receive `require_escalated`.

The exact authorization expiry is still 2026-11-06T23:59:59+08:00.  The
approval expiry and server expiry must be derived at action time from the fixed
clock and retain the runner's complete waiting/transport margin.

## Action order and acceptance

1. Recheck all SHAs, the live policy before-SHA and that the record directory
   and remote root do not already exist.
2. Initialize the entry fully locked, then open it with the exact approval.
3. Run the fixed runner once with `shell=False` and raw stdin transport.
4. On return or escalation refusal, close before reading evidence.
5. Accept only if runner/remote exit successfully, stderr is empty, all 261
   files match path/SHA/mode/nlink requirements and the returned summary passes
   the reviewed validator.  Then record-result locally.
6. Any failure, timeout, disconnect, cap mismatch or unknown state stops without
   retry, cleanup, threshold relaxation or automatic reconnect.

The subsequent numeric-array `read` action is outside this request and requires
a separate user approval after the same-root upload is recorded PASS.

