# Read2 catalog upload retry2 execution request V1

Contract: `SF-OBS-BOUNDARY-20261026-v1`.

Status: `LOCAL_PREPARED / RETRY2_NOT_AUTHORIZED`.

This document does not authorize server access or policy writes. It requests one new upload action only. The read action remains separately locked and requires a later user approval after upload PASS.

## 1. Why this is a new action

The first upload entry `k_read2_fv2u` is preserved as `FAILED_NO_RETRY`. Its only SSH attempt timed out before a valid remote envelope was returned. Because absence of a partial remote side effect cannot be certified, retry2 does not reuse that entry or remote root.

- Old entry: `k_read2_fv2u`, status `FAILED_NO_RETRY`, attempts `1`.
- Old remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2`.
- New upload entry: `k_read2_fv2bu`.
- New read entry: `k_read2_fv2br` (not authorized by this request).
- New remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2_retry2`.

No cleanup, inspection, or reuse of the old remote root is authorized.

## 2. Fixed inputs and limits

- Catalog SHA: `4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154` (D0/V0/A = `174/133/45`, total 352).
- New upload plan SHA: `420585afe839d31d891f7cc8dc9bb7a9caa74a77a68c45d23ae45e90c337ef68`.
- New read plan SHA: `87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b` (prepared only; not authorized).
- New worker spec SHA: `6537e2f9fbc38e0b48541328f968ff0db42a18de9d0bba3fe48dbda8eacedcb0`.
- Payload upper/cap: `1,624,381 / 2,097,152 B`; fixed cap unchanged, no split.
- Reader budget remains `1,800 s`; it is irrelevant to this upload-only action and is not permission to read.
- Runner/gate/tool bytes are unchanged from the reviewed read2 V1 chain.
- Original exact catalog cross-family review: fresh Anthropic `claude-opus-5-5`, PASS/0 blocking, response SHA `b25833636f796878089eb7a94bc7b8540d8ab0cd85bb83170e81c80a661f07be`.
- Retry-diff verifier SHA: `daf29fad32f41df90c78bbe80e79657938a3fff50b0ad875ff808437aa6900a5`; result SHA `62eafb7fb5b7274c7245e552e39da465d388e1a44df56f6d71f30388c911f13a`, status `PASS_LOCAL_ONLY_NOT_AUTHORIZED`.

The verifier proves that the worker spec changes only the remote root and that the plans change only the entry/upload-entry, new remote root, derived worker-spec path/SHA, and receipt remote paths. It also confirms the old failure remains preserved and both new entries are absent from the real policy.

## 3. Runtime facts requiring final user confirmation

- Occupancy window: `read2-final-20261105-hold`, currently active unless the user states otherwise.
- VPN connected and local machine awake.
- Other mainline has no running server action and no new preflight/launch for at least 180 minutes.
- `running=false`; all coexistence fields are null.
- All D0 including the historical first, all V0, and all currently accepted 45 A are accepted/enumerated for this catalog.
- K-mainline mutex is released.
- Local expiry `2026-11-06T01:00:00+08:00`; server expiry `2026-11-06T00:57:21+08:00`, using clock SHA `6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`.

If any fact changes or the expiry leaves insufficient execution/acceptance time, do not open the gate.

## 4. Exact upload runner command

Only this command may request `sandbox_permissions=require_escalated`:

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_runner_v1.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_FULL_BUNDLE_RETRY2\upload_plan.json' --plan-sha256 420585afe839d31d891f7cc8dc9bb7a9caa74a77a68c45d23ae45e90c337ef68
```

Workflow: exact-SHA checks → all-locked init `k_read2_fv2bu` → host VPN check → open → one runner launch → close before reading evidence → engineering acceptance → record-result. No retry, cleanup, automatic reconnect, or threshold relaxation.

## 5. Stop conditions

Any SHA/policy mismatch, missing VPN, timeout, SSH failure, nonzero runner exit, invalid/missing remote envelope, unexpected pre-existing new root, preflight failure, or acceptance mismatch stops the action. Preserve evidence and hold; do not retry or clean up.

Even after upload PASS, do not initialize or run `k_read2_fv2br` without a separate user approval. No numeric arrays, exclusion contents, DBs, maps, B, GPU, K freeze, A4, or training are authorized here.
