# Anchor-difference decision provenance

Contract: `SF-OBS-BOUNDARY-20261026-v1`

Authoritative user decision, recorded in `aris-handoff/AMENDMENT_REQUEST.md`
under “用户决定（2026-11-05）：K 冻结前执行方案 B 的有界夹逼敏感性检查”:

> 批准按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由我明确冻结 K。

The source `AMENDMENT_REQUEST.md` had SHA-256
`fa91dd0be04b683813171e32e54d49ad745951ac4c4597455df681d8f79259e9`
when this record was prepared.  The accepted methodological consultation
review216 has SHA-256
`807c937b78db9d2817cffd6a485b170da94d928c31322aedc14174d2180ed345`.

The two existing machine labels
`USER_APPROVED_BOUNDED_BRACKET_PLAN_B` and
`USER_APPROVED_CONTINUE_WITH_REPORTED_DIFFERENCES` refer to this same decision.
They are descriptive labels only: neither is used to branch the K algorithm.
This provenance record does not modify `K_control_request_v1.json`, its SHA,
the exact authorized K policy, the registered K rules, or the freeze state.

The approved operation remains a bounded diagnostic.  A GO result still leaves
`actual_K_frozen=false` and requires a later explicit user freeze decision.

