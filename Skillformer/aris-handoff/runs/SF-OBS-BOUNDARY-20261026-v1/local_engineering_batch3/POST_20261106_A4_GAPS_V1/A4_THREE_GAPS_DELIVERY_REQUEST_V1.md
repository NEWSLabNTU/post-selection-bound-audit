# A4 三项缺口本地交付复审请求

合同 `SF-OBS-BOUNDARY-20261026-v1`。交付按 G1 → G3 → G2 完成，随后准备 K 写入批准包。状态 **DRAFT，待 Claude 复审和后续独立批准**。请用户转交 Claude。

- [派发原件](CODEX_DISPATCH_A4_THREE_GAPS_V1.md) 的实测 SHA-256 为 `3d251554612112b05fefd93ae273ef68e0a20dfc7dd09747a5faf681abf28f62`，与用户提供值一致。
- 上轮 Claude Opus 5.5（Anthropic，cross-family，非 fresh）对本地 readiness 的 PASS 回复 SHA-256 为 `240bbafda5907aa55e28751b3b5521e677ecbf7f600485dbee72da02aa93c406`。其结论保留三个执行缺口。
- [交付 manifest](MANIFEST_A4_THREE_GAPS_V1.json) 固定本轮代码、草案、打包元数据及测试证据。

## G1 分阶段门禁设计（请用户决定是否采纳）

详见 [G1 设计说明](G1_A4_PHASED_PLAN_V2_DESIGN.md)、[codec-1 plan 草案](ACTION_DRAFTS_V1/A4_PHASE_CODEC1_PLAN_V2_DRAFT.json) 和 [native plan 草案](ACTION_DRAFTS_V1/A4_PHASE_NATIVE_PLAN_V2_DRAFT.json)。

`formal_a4_calibration_plan_gate_v2.py` 和 `a4_remote_stage_v3.py` 将 codec-1 与 raw/output_only 分开。codec-1 plan 只列第一项，仍固定 D0/V0 四清单、FROZEN K、预注册 SHA、H 和资源，spec 仍要求五条复用证据。native plan 原样继承两阶段共同字段，同时固定阶段一 plan、producer request、已验收的 completion 和 checkpoint SHA。completion 的 producer request SHA 必须能追溯到阶段一计划，两个 native 任务分别核对实际 codec bytes 与 provenance。v3 继续调用原 calibration gate。真实规模的 codec provenance 含全部记录 ID，读取上限取已批准的 producer 产物限额与外层 32 MiB 编译上限的较小值，且三件产物共享此限额。

H 必须在 codec-1 启动前锁进阶段一 plan，后续只可继承。H 决定两条 native 曲线的长度、OneCycleLR 调度及 20 次验证点。最终 U 继续依据预注册规则另行决定。此次没有填入 H、stage-2 数字上限或任一真实任务限额。v2 的采纳属于第 3 级，当前草案不会解锁运行。

## G3 A4 专用 SSH 外层

`a4_action_gate_v1.py`、`a4_action_runner_v1.py` 与传输和远端入口支持以下独立动作。草案及各自批准模板在 [ACTION_DRAFTS_V1](ACTION_DRAFTS_V1/)。

| 动作 | 明确范围 |
|---|---|
| probe | 内联固定 SHA 的 `a4_gpu_idle_probe_v1.py` 和单独审批。恰好一张卡、0 计算进程、显存严格低于 1024 MiB。只回传只读结果。probe 的唯一根为保留的动作身份，服务器上无需创建目录。 |
| upload | 自有唯一根内写入固定代码、native 源码与静态控制，逐文件回读 SHA。 |
| task | 要求同包 upload PASS、两角色汇总 PASS，并按阶段检查已有 task 前驱。批准后仅在任务独有根写入本次 spec/policy 投影与任务产物，调用 v3。v3 在有界 worker 启动前调用原 `gpu_idle_check`，原训练 worker 的加载后复查继续有效。忙为 exit 3，无轮询。 |

SSH 只调用本线已部署的 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python`，使用已有固定 SSH 传输选项。逐动作先全锁 init，再凭准确 plan、请求文档、用户原文和 Claude PASS open。open 前独立按已登记方法运行无参数 `rasdial`，只接受 `NEWSLAB442` 证据。gate 和 runner 均重核批准、hold、唤醒、K 互斥、静默窗口、时钟与通用 coexistence evidence v1。running=false 时五字段全 null，running=true 时绑定实际任务决定。

以后执行时，只有精确的 `python.exe -I -B <绝对路径>/a4_action_runner_v1.py --policy <真实policy> --plan <获批plan> --plan-sha256 <确切SHA>` 作为该 SSH 动作申请 `require_escalated`，VPN 方法单独批准。runner 先落 `METHOD.json` 再做唯一一次 SSH Popen，保存本地和服务器起止时间。任务和额外门禁开销由双侧墙钟上限覆盖。transport 对 stdout、stderr 与回传件设上限，核对实际字节、SHA 和返回状态。超时只终止本次进程，保留现场。runner 返回后先 close，再读证据和 record-result。各分支均保留 hold 状态，失败和未知没有自动续跑。真实动作各自的墙钟与回传值待用户批准。编译上限为 guard，草案不以其作为实际限额。

## G2 D0/V0 角色根汇总

详见 [G2 汇总请求草案](G2_ROLE_AGGREGATION_REQUEST_V1_DRAFT.md)。D0 和 V0 的 finalizer request、动作 plan、批准模板、投影索引与预计清单分别在 [D0](AGGREGATE_DRAFT_V1/D0/) 和 [V0](AGGREGATE_DRAFT_V1/V0/)。

本地按原 SHA 验证 D0 rev348、V0 rev270 的整个连续链，将 Windows 元数据引用投影至服务器动作目录，固定原件与投影 SHA 对照。D0 包 530 文件、V0 包 415 文件，已逐项重算 SHA。gzip 试包触及新工具的包上限，改用有解压内存和输出上限的 XZ，保留原 5 MiB 压缩包上限。完整正式草案的 stdin 尺寸低于 1 MiB，估算新增 inode 为 892 和 695，硬链接复用数组块。

实际汇总在各自第 3 级批准后用原 finalizer v2。在源及目标同文件系统的条件下创建硬链接。每角色两个 manifest 的实际回传 bytes 必须等于预计 bytes，重算 SHA，并和 finalization receipt/summary 核对。实际 PASS 登记的最终四 SHA 才回填 G1 两阶段、A4 任务控制及正式 S6。当前所有生产绑定仍待两角色实际验收。

## K 写入预注册批准包

[批准包](PREREG_APPROVAL_V1/K_WRITE_APPROVAL_PACKAGE_V1.md)附用户批准原文记录模板和新 K 条目预览。拟在四条原 evidence 上增加用户批准记录。新的 `frozen_by` 写明 Claude Opus 5.5 按 V3 的受托冻结及用户对写入的批准路径。真实写入前先独占创建带时间戳的快照，再按固定批准记录生成候选。写后用 `prepare_prereg_k_write_v1.py verify` 核对整个候选字节，机械验证 K 项外前后完全相同。测试仅使用合成批准与原字节的副本。真实批准记录和最终候选 SHA 待用户决定。

## 实测和复跑

从交付目录运行 Python 3.9.13。所有本地证据位于 `test-evidence/`。

```powershell
python.exe -I -B ..\..\..\..\tools\test_formal_a4_calibration_plan_gate_v1.py
python.exe -I -B .\test_a4_phases_v2.py
python.exe -I -B .\test_a4_action_chain_v1.py
python.exe -I -B .\test_a4_aggregate_v1.py
python.exe -I -B .\test_prereg_k_write_package_v1.py
```

| 范围 | 结果和证据 |
|---|---|
| G1 | [原 v1 套件 7 项通过](test-evidence/G1_V1_UNCHANGED_REGRESSION.log)。[v2 套件 6 项通过](test-evidence/G1_V2_PHASED_REAL_ENTRY.log)。真实 v3 CLI 对 codec-1、raw、output_only preflight 成功。阶段一篡改、阶段一提前塞入 native、未验收或失败 completion、checkpoint 变更以及数据/K/U/预注册任一漂移均被拒绝。回归也覆盖真实规模的合成 provenance 与 v1 原有否定条件。 |
| G3 | [真实 gate/runner 边界](test-evidence/G3_ACTION_CHAIN_REAL_BOUNDARY.log)。policy 副本上验证上传回读、probe、合成任务产物验收、GPU 忙、超时、stderr 非空、回传超限、过期与共存。SSH 由唯一注入的 Popen 接收固定格式；在此边界用合成本地路径调用真实 v3 preflight 和现场 busy 分支。busy 分支的两条 nvidia-smi 子进程仅用合成 Popen。真实 Linux SSH 与实际 GPU 行为仍待分别批准验证。 |
| G2 | [本地合成 finalizer 与 SSH 边界](test-evidence/G2_FINALIZER_AND_SSH_BOUNDARY.log)中 D0、V0 各真实创建 17 个本地合成硬链接。各自经 gate/runner 副本到一次注入 SSH Popen，四份 manifest 原字节通过，篡改的 SHA 被拒绝。默认 Windows 沙箱拒绝本机硬链接，最终仅对这项合成测试使用本机提权和短临时路径。另有 [真实账本投影包的本地字节和尺寸证据](test-evidence/G2_DRAFT_PACKAGE_BYTE_CHECK_V1.json)。 |
| K 写入包 | [副本测试](test-evidence/K_WRITE_PACKAGE_COPIES.log)确认草案批准被拒、合成批准加入第五份 evidence、项外字节相同，项外单字节故障被拒。 |

真实 prereg SHA `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`，真实 policy SHA `410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e`，前后相同。工作范围仅本地，真实服务器、GPU、数组和 A4 均未访问或启动。旧 v1 保留。既有 `read2-final-20261105-hold` 未释放。

## 请 Claude 复审

请分别评估 G1 设计及回归、G3 一次性权限和实际入口覆盖、G2 投影的可追溯性与四份最终清单验收、K 写入前后的字节证明。请用 PASS/BLOCK 写清 blocking 与 non-blocking，注明审查者身份、模型家族和是否 fresh。请区分本地交付 verdict、用户采纳 G1 和后续逐项批准的真实动作。
