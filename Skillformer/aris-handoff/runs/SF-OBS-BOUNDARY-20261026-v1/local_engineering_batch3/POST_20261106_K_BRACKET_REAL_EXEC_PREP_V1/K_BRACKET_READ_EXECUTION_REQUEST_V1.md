# K bounded-bracket action 2 — numeric read execution request v1

Status: **PREPARED; NOT AUTHORIZED**

This request covers only the one-shot `read` action for entry
`k_bracket_real_v1_read`. It uses the already verified same-root upload at
`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`
to read the fixed D0 and A input-only arrays and run the registered K selection
plus the user-approved bounded-bracket sensitivity check. It does not read B,
targets, DBs or A future data; it does not freeze K, start A4, use a GPU or
train a model.

## Fixed bindings

- contract: `SF-OBS-BOUNDARY-20261026-v1`
- read plan SHA-256: `11a77f889c2df2593a29f4a7a7d6227cb889b90880d2c5afa48c3cc8d9ebb7ec`
- same-root upload plan SHA-256: `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`
- upload policy entry/result: `k_bracket_real_v1_upload` / `PASS`
- upload result summary SHA-256: `02931ef302f5ea3627cfe8c00a10ebc6aca171964379c80b693202233a4ceb82`
- spec SHA-256: `0ebffb6adae835d42f470d9587ccfd31f27e9383bacb49ae83f6c52ac534a89b`
- dependency-lock SHA-256: `85099d5dccca92945026e8c77f34b06aed762fec07e56f7e3d1914ed47ff7d09`
- exact K authorization SHA-256: `086459b7b9f185d9b5edaabb0aeec786a38e04e67c58c0c18bee6c97cab33e80`
- clock SHA-256: `f3ba4c033f9c8aae3b229f1c2ec3b3effb5e67858d684a0569b77494e7119835`
- gate v3 SHA-256: `7b572e55e5346400f540967681632d18bfbe99e88507b45112bc22e15c4ca259`
- runner v3 SHA-256: `569690e5f5e8bdb9e6fbe3856264ba36cd701c41c3a8df61200c7b9cc00ba544`
- finalized-package review response SHA-256: `54d31722afdeb639b51c5c261230f8022ea9a531812b3673ba896d7010d41737`
- operational-fix review response SHA-256: `9bb5d77bd5288da0f3f84e55d12f131709362132e9fb35a062a9d551eb5d2b7a`
- validator-shaped read approval template SHA-256: `caddcca758d103963c5c44bfeed63eaa198e65df71fcf1d028b7e9cd44b9685e`
- fixed population: D0 `60,830`, A full input-only `17,620`, total `78,450` records across 219 parents.

The worker maximum is 21,600 seconds. Including the unchanged 1,800-second
resource-gate wait, wrapper allowance and the runner safety margin, approval
must cover more than 23,760 seconds; therefore the confirmed quiet window must
be at least **396 minutes**. The exact K authorization expires at
`2026-11-06T23:59:59+08:00`, and the pinned clock remains subject to its
24-hour freshness check.

## Required live user facts

Before init/open, the user must explicitly bind this request and confirm:

- one occupancy-window ID, guaranteed active and not released;
- VPN connected and local machine awake for the bounded action;
- K mainline mutex released;
- no other-mainline preflight/launch for at least 396 minutes;
- whether another-mainline work is currently running. If false, all five
  coexistence fields must be JSON null; if true, fixed generic coexistence
  evidence must be supplied;
- one attempt only, no retry, cleanup, automatic reconnect or threshold change;
- authorization to read only the fixed D0/A input arrays in this spec;
- only the exact runner command may receive `require_escalated`.

The approval and server expiry must be derived at action time from the pinned
clock and leave the complete gate, worker and transport margin.

## Action order and acceptance

1. Recheck every SHA, current policy state, upload predecessor PASS, record
   directory absence, clock freshness and exact authorization validity.
2. Initialize the read entry fully locked, then open it with the exact approval.
3. Run the fixed runner once with `shell=False` and raw stdin transport.
4. On return or escalation refusal, close before reading evidence.
5. Accept only a reviewed result envelope with status
   `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER` or
   `K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER`, matching report SHA, empty
   transport stderr and all fixed fail-closed assertions. Record that terminal
   status locally.
6. Any failure, timeout, disconnect, cap mismatch, unknown state or unmet gate
   stops without retry, cleanup, threshold relaxation or automatic reconnect.

Even a GO result has `actual_K_frozen=false`. The user must inspect the result
and separately decide whether to freeze K. This request does not authorize that
decision or any downstream A4/training action.
