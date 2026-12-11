# WALK/EVIDENCE 增补：N 改用 r2c 包后，相对 r1 走查的变化

写前读钟：2026-11-23 14:43（UTC+08:00）。

本文件补充同目录下的两份文件，那两份不改：
- `WALK_CL286_N_20261123.md`（`aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839`）
- `EVIDENCE_CL286_N_20261123.md`（`697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0`）

适用的包：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl579a_n_r2c\`。

## 0 r2c 包的核对（都是本轮在文件上核的）

- 候选目录：`diff -r` 与 r1 相同。
- `n_payload`：与 r2b 相比，只有 `PLAN.json` 的远端根和本机根两行不同；`PAYLOAD_MANIFEST.json` 34 项中只有 `PLAN.json` 一项不同。
- 身份清单：`REVIEW_IDENTITIES.json` 45 项、`LOCAL_HELPERS.json` 5 项，重算 0 不符。
- 上传器：35 个成员解码后与 `n_payload` 逐文件相同。
- 驱动：只有第 37 行的记录目录名与 r2b 不同；r2b 相对 r2 在第 124–128 行新增了控制端返回后的状态核对，所以下文第 128 行以后的行号比 r2 多 5。`p14_resume_transport.py`、`p14_retry.py` 与 r2b 相同。
- `p14_resume_state.py`：第 9–31 行逐行读过。
- 测试：`test_resume_cl579a.py` 相对 r2b 的测试只有新增的断言，没有改动原有预期。我把这五个文件原样复制到容器里重跑，rc 为 0，打印 `RESUME_TESTS_PASSED`。容器是 Linux，目标是 Windows 桌面；被测的是纯 Python 逻辑。

## 1 走查要改的行（其余各行照原文件不变）

| 原文件行 | r2c 的真实步骤（文件:行） | 变化与新的失败方式 | 演练 |
|---|---|---|---|
| A0 | `approve_n_r2.py`，与 r1 的逐行相同，另加 `local_helpers_manifest_sha256` 与 `local_helpers`（第 20 行） | 正式日志 `017709bb…` 与最后编号 46 的检查不变（16–18） | 未运行，逐行读过 |
| A1–A2 | 驱动进程先取一个 Windows 命名互斥量，第二个驱动无法同时运行（`p14_native_driver.py:23–33`）；记录目录改为包内的 `n_resume_records_cl579a`（37）；首条 SSH 是 `nvidia-smi`，经 255 重试（246） | 新开时如果记录目录已存在，必须用 `--resume`（38） | 互斥量未演练 |
| 每一轮 | 先 `gate`（时间窗只在 upload、prepare_launch、first_launch 三处检查，212）；再经 stdin 运行只读清单 `p14_inventory_remote.py`，核对批准摘要与全部 payload 摘要，返回是否已上传、准备与比较的状态、代数与终态（第 1–25 行）；每轮把远端清单与本地阶段写成 `decision_*.json`（254） | 远端有半截上传（没有 `APPROVAL.json`）或摘要不符：清单报错，驱动停下 | 清单脚本未在 241 上运行过 |
| A3 | 先记 `upload_intent`，再上传（213–214） | 记下意图后、上传前断电：下次见到“意图在、远端没有”，停下，不重传（`p14_resume_state.py:51`），要新裁定 | 替身测试覆盖 |
| A4–A5 | 先记 `prepare_intent`，再 launch（215）；轮询每 30 秒一次（216–219）；取回时核对完成文件里的摘要（`p14_resume_transport.py:23–34`） | 同上：意图在、远端没有准备记录就停 | 替身测试 a、b；探针（cl568） |
| A6 | `materialize`：先在一个新的暂存目录里解开归档、复制正式日志，再用不替换的 `MoveFileExW` 改名为本机根（`p14_native_driver.py:80–102`） | 断电时只会留下一个半截的暂存目录，保留不删；本机根要么完整，要么不存在 | 未演练（Windows API） |
| B1–B6 | 先记 `first_intent`，再 `controller('launch', hold=True)`；扣下 C1 应答的补丁不变（112–117）；**每次控制端返回后，重新取远端清单，核对代与终态**（124–128） | 意图在而远端没有：attach 之后核对不符，停下，不会循环 | 替身测试 c、d、l、m |
| B7–B9 | `timeout_snapshot` 经只读 poll 取第 1 代终态，核对恰为 A1–C1、C1 无应答（139–143）；采集 raw 之后，再确认远端仍是第 1 代才记 `raw_before`（224–227）；先记 `continue_intent`，再 `--continue`（228） | 有 `continue_intent` 而 5 分钟内见不到第 2 代：停下，不重发（229–234） | 替身测试 e、f、g |
| B10–B11 | `validate`：按 `controller_session.json` 与终态选出唯一的发布会话；必要时补一次 attach；raw 采集前后相等；`through47` 从日志副本按字节截取并核对第 47 条（146–180, 62–79） | 发布出现在多个会话里，或不在第 2 代完成的会话里：停下 | 替身测试 h（内部动作由替身代替） |
| B12 | 反例各记一次意图；把 RPC 换成一律报错的函数，确保零应答（181–210） | 意图在而结果不在：停下，不重做 | 替身测试 h |
| B13 | 比较改在 241 上脱离终端运行：控制与工作脚本是 r1 的原字节；`comparison/p14_common.py` 在批准检查之外，还要求第 2 代已完成；`comparison/p14_prepare_remote.py` 运行原 `p14_compare.py`（`n_payload\comparison\`） | 桌面断开不影响比较；比较进程不在而没有完成文件：停下 | 替身测试 i、j；机制本身由 cl568 探针覆盖 |
| B14 | 结束时核对正式日志摘要，写 `NATIVE_RESULT.json`（239–243） | r1 在 `finally` 里断言；r2c 只在最后这一步核对。运行中途有人追加，结果相同：跑完、证据都在，最后一步停下 | — |

## 2 新增的等待与失效方式

- **桌面重启后要在 24 小时内接续。** 远端每个角色之后最多等 24 小时应答。在第 1 代 C1 之前、或第 2 代中途，桌面停摆超过 24 小时，远端会以 `ack_timeout` 结束在别的角色上。接续时会停下：第 1 代要求恰好停在 C1（`p14_native_driver.py:142`），第 2 代要求完成（`p14_resume_state.py` 的 `next_action`）。这时要新裁定。
- **重启后的操作：** 用户重新开机、连上 VPN、打开 Codex 会话，执行方用同一份批准文件运行 `--resume`。第一次启动之后，接续不再受时间窗限制。

## 3 证据清单的增补

| 需要者 | 证据 | 写出者 | 状态 |
|---|---|---|---|
| CL578 2.1 第 8 条 | 每一步的不可变阶段记录（序号与链） | `n_resume_records_cl579a\stages\`（`p14_resume_state.py:36–39`） | 由运行保留 |
| CL578 2.1 | 每一轮的远端清单与决策 | `decision_*.json`（`p14_native_driver.py:254`） | 由运行保留 |
| CL579 1.2 | 每次控制端调用后的期望与观察状态 | `controller_post_*.json`（`p14_native_driver.py:127`） | 由运行保留 |
| 原 EVIDENCE 第 5 行 | 接续前的 raw 身份 | 阶段记录 `raw_before`（227）；采集原始输出 | 运行时抓取 |
| 原 EVIDENCE 第 12–13 行 | `through47` 的重建依据 | `P14_THROUGH47` 输出与阶段记录（72–79） | 由运行保留 |
| CL579a 第 2 节 | 阶段记录异常时的诊断 | `incomplete_records_*.json`（`p14_resume_state.py:17–20`） | 只在异常时出现 |

## 4 结论

从代码看，r2c 可以作为 N 的启动包；没有阻断启动的行。新增的未演练项是：互斥量、`MoveFileExW` 改名、241 上的只读清单脚本。三者失败时都会停下，不会重复任何一次性动作，代价只是时间。启动裁定仍按用户的要求，等 CL308 验收结束后再写。
