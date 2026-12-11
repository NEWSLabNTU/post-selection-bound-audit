# 241 站点配置：实施计划 v1

中文摘要：把已审的重跑链派生出一份 241 版（`RERUN_V1_241/`），只按断言替换站点常量，代码逻辑不变。用等价测试证明 243 版逐字节不变。目标是原批次回读完成后，立即在 241 上启动重跑。

## Facts behind the decision (2026-11-10)

- 241 GPU0 benchmark (s2steps): 0.2–0.4 s per update, about 1.1 min per validation, about 9 min of cold load from `/home`. A formal run takes about 2–3 h.
- 243 today: lraw1002 at 4–10.6 s per update, so a 16 h rerun would be cut again.
- No root on 241 (user), so `/mnt/disk1` cannot exist there. The work root on 241 is `/home/thsxw/skillformer_obs_boundary_v1`.

## Site constants (243 → 241)

| Place | 243 | 241 |
|---|---|---|
| `a4_action_wire_v3.WORK` (bundle file, local chain) | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1` | `/home/thsxw/skillformer_obs_boundary_v1` |
| transport `HOST` (`first_d0_server_request_runner_v3`) | `thsxw@10.4.42.243` | `thsxw@10.4.42.241` |
| GPU | the only GPU | GPU0 by UUID: `CUDA_VISIBLE_DEVICES=<uuid>`, PATH shim `nvidia-smi -i <uuid>` (`WORK/site_bin/nvidia-smi`, SHA-checked by the probe) |
| probe REMOTE | `nvidia-smi` | `nvidia-smi -i <uuid>`, preceded by the shim SHA check |
| other-mainline root (executor P1, coexistence) | `/mnt/disk1/thsxw/unitraj_av2_v1` | `/mnt/evo/thsxw/unitraj_av2_v1` (env) |
| job key pattern | `/unitraj_av2_v1/(code\|configs)/task_*` | `/unitraj_formal/(code\|configs)/task_*` |
| job reply record | CL107 decision V3 | CL125: user reply `CL125_COEXISTENCE_USER_REPLY_V1.md` |
| clock measurement | `server_clock_measure_v2` via the 243 transport | the same code with the 241 transport (derived, SHA-pinned) |
| server tests | `run_server_tests_v4` to 243 | derived uploader to 241 (`/home/...` selftests, 241 env) |

## Code changes beyond constants (the only logic change)

- `site_rebase`: every path under the original WORK maps to the same relative path under this site's WORK. It is applied to the original batch's request, policy, spec, role stores and codec-1 producer before the exact comparisons in `task_config` and `dependencies`. The 243 profile maps everything to itself, which the equivalence test proves.
- Bundle: `a4_action_wire_v3.py` becomes a reviewed replacement (241 bytes) next to supervisor v15 and stage v17r.

## Data on 241 (already copied, 08:46Z)

- D0, V0 and codec-1 copied byte for byte by rsync from 243.
- The training gate re-verifies manifests and array SHAs at load.
- A recorded SHA comparison 243 ↔ 241 of every copied file will be added before the first launch.

## Order of work

1. Derive `RERUN_V1_241/`.
2. Equivalence tests: 243 profile unchanged; 241 profile differs only in the listed constants.
3. One-time site setup on 241 (shim file; data SHA comparison).
4. 241 server unit suites.
5. Integrated walk on 241: launch replay with the guard stop; readbacks.
6. One combined review: round-2 fixes plus the 241 profile.
