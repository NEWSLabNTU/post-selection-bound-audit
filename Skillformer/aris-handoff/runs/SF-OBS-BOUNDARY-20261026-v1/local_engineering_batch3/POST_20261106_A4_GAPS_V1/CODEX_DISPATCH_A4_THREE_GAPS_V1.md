# 派发：补齐 A4 的三个执行缺口 v1（仅本地，不含服务器动作）

日期：2026-11-06
用户原文：“Yes, all three”（同意由 Codex 处理 Claude 复审中列出的三个缺口）。
依据：`POST_20261106_A4_CODEC1_READINESS_V1/CLAUDE_A4_CODEC1_READINESS_REVIEW_RESPONSE_V1.md`（`240bbafd…`）。

建议顺序：G1 → G3 → G2。G3 依赖 G1 的 plan 格式。

## G1：分阶段 plan 门禁（版本化；门禁语义变化属第 3 级）

问题：`formal_a4_calibration_plan_gate_v1._validate_stage` 要求在 codec-1 开始前就填好 raw/output_only 的 `codec_reference_sha256`，因此 codec-1 无法启动。

要求：
1. 新建 `formal_a4_calibration_plan_gate_v2.py`（不改 v1）。原有校验一律保留，包括：
   - D0/V0 角色，A/B 不可达；
   - K 必须 FROZEN；
   - 五项复用证据；
   - codec 规格和 400 epochs；
   - U 规则（≥20、能被 20 整除、20 次验证、两臂一致）；
   - 时限和产物上限；
   - 不重试、不排队。
2. 分阶段的做法是：
   - 第一阶段 plan 只含 codec-1；
   - 第二阶段 plan 含 raw 和 output_only，必须绑定第一阶段 plan 的 SHA，以及 codec-1 已验收的 completion（`ACCEPTED_BY_PARENT_SUPERVISOR`、`SUCCESS`、exit 0）和 checkpoint SHA；
   - 两阶段的 D0/V0 四个 SHA、K、U 规则、预注册 SHA 必须完全相同。
3. provisional U：v2 不应放松 U 规则。U 值可以写在第一阶段 plan 里，并在第二阶段原样继承。请写明 U 必须在 codec-1 启动前就定、而不是推迟到第二阶段的理由。
4. `a4_remote_stage` 如有需要，同样另建新版本，旧版保留。
5. 测试：
   - 正例：两阶段完整走通；
   - 反例：第二阶段引用未验收或失败的 completion、checkpoint SHA 不一致、两阶段的数据/K/U/预注册任一项不同、第一阶段 plan 被篡改、在第一阶段 plan 里提前写入 native 阶段，都必须被拒绝；
   - 原有 v1 测试在 v2 上回归通过。
6. 附一页设计说明，供用户决定是否采纳 v2。

## G3：A4 专用 SSH 外层（第 2 级工具）

1. 本地动作 gate 和 runner，做法参照已验收的 K runner v3 和 gate 模式。每个动作只执行一次，放在唯一的远端目录。runner 返回后先 close 再读证据，然后 record-result。不重试、不清理、不自动重连。准确的服务器命令申请 `require_escalated`。
2. 实现三类动作：
   - GPU 只读 probe（`a4_gpu_idle_probe_v1.py`）；
   - 上传：只写本线自己的工作目录，逐文件回读 SHA；
   - 任务启动：调用 G1 的远端入口，在启动前现场按注册的 `gpu_idle_check` 复核（恰好 1 个 GPU、0 个计算进程、显存 < 1024 MiB）；不满足就不启动，exit 3，不轮询。
3. 必须校验和记录：
   - 墙钟上限，不得长于任务时限加门禁开销；
   - 回传字节上限；
   - 本地和服务器两侧的起止时间；
   - 批准模板里的 hold、VPN（无参数 `rasdial`）、唤醒、K 互斥、静默分钟、running/null 共存五项字段。
4. 只能使用本线已部署的 `sf_server_cu128` 环境。不得写入或读取另一主线的目录、环境和缓存。
5. 测试：在 policy 副本上用真实 gate、runner 和 G1 入口走到 SSH `Popen` 边界（只替换 `Popen`），真实 policy 前后不变。另外覆盖这些反例：GPU 忙、超时、远端 stderr 非空、回传超限、批准过期。

## G2：D0/V0 角色根汇总的请求准备（真实执行属第 3 级）

1. 基于已有的 `formal_extraction_finalizer_v2.py` 准备汇总请求、plan 和批准模板：
   - 同一文件系统内用硬链接，不复制数组；
   - 目标路径只在本线工作根之下；
   - 列出预计占用的 inode 和空间；
   - 汇总后验收 4 份最终 manifest 的字节，并重新计算 SHA。
2. 写明汇总后的 4 个 SHA 如何回填：G1 的两阶段 plan、A4 请求，以及后续 S6，三处必须用同一组。
3. 在 policy 副本上走到 SSH `Popen` 边界。

## 顺带：预注册 K 写入的批准包（不写入）

按复审 non-blocking 第 1 条准备：
- 批准原文记录的模板；
- 新的 frozen_by：经用户委托由 Claude Opus 5.5 按 V3 冻结，写入经用户批准；
- evidence 加上批准记录；
- 写入前保存带时间戳的快照；
- 写入后机械核对，除 K 项外字节不变。

## 交付

`A4_THREE_GAPS_DELIVERY_REQUEST_V1.md`，并附 manifest、测试命令和结果，交给 Claude 复审。G1 的设计说明单列一节，供用户决定。

## 禁止

- 不连接服务器，不查询 GPU，不读真实数组，不读 A 或 B。
- 不写 `preregistration.json`，不改合同，不改真实 policy，不 init 或 open 任何真实条目。
- 不自行决定 H、stage-2 上限或任务限额。测试值必须明显标为合成值。
- 不修改 v1 文件，不放松任何已有校验。
- 不释放 `read2-final-20261105-hold`，不启动 A4，不训练。
- 不在服务器上安装任何东西，也不使用另一主线的环境。
