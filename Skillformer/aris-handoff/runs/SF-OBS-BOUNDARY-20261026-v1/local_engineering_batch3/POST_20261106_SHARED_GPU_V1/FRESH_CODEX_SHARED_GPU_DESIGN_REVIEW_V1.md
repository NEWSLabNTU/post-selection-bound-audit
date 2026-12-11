VERDICT: BLOCK  
SCOPE_COMPLETE: yes  
BLOCKING: 2

审查身份：fresh Codex 子会话 `/root/shared_gpu_design_fresh_review`，OpenAI GPT-6 家族；请求配置为 `gpt-6-astra/high`，实际 served model/effort 未由独立返回元数据确认。相对设计作者 Claude Opus 5.5（Anthropic）属于跨家族审查；相对父执行会话属于同家族。此次是设计与既有生产调用链的静态审查，不是新实现验收或研究结果审计。

已核实两个受审文件的完整 SHA-256：

- `CODEX_DISPATCH_SHARED_GPU_V1.md`：`b8671f44d96e1f5c5e77b31f996ad50c1681bb595b63caa85fc8afad9200af75`
- `SHARED_GPU_START_RULE_DESIGN_V1.md`：`e0f35923241b4c02d4e90391829eeb0d2e1ec2d2e293a75a46b9b835225c3f4c`

已检查合同、计划、tracker 的相关执行历史、预注册、真实 policy、安全审计及既有 A4 gate/common/runner/remote/stage/worker 路径。当前预注册 SHA 为 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`，合同 SHA 为 `7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354`。

**B1 — 阻断：版本化与测试义务没有闭合真实 worker 和 cap 的执行路径。**

设计第 47–51 行要求新增 training v5、stage v5、plan gate v3 和动作链 v3，但当前生产入口并不直接调用 training 模块导出的 worker：

- [a4_remote_stage_v4.py](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_remote_stage_v4.py:115) 从 `formal_calibration_run_v3` 导入 `training_worker`，第 168 行实际交给 `bounded_call`。
- [formal_calibration_run_v3.py](/D:/Codex/Skillformer/aris-handoff/tools/formal_calibration_run_v3.py:20) 又从 `formal_training_run_v4` 导入该 worker。
- [formal_training_boundary_v4.py](/D:/Codex/Skillformer/aris-handoff/tools/formal_training_boundary_v4.py:18) 的 `TRAINING_FILES` 固定包含 v4 worker，第 62–66 行将该文件集合与 request/authorization 严格核对。

所以，仅新增 v5 worker、更新 REVIEWED 和父进程容量检查，并不能保证生产子进程执行 v5 的显存上限与载入后复查。保留现有 import 路径会继续进入旧 worker；删去旧文件但不处理绑定，则会在校验或导入时拒绝。

cap 还会遇到真实入口已有的精确字段检查：

- [formal_a4_calibration_plan_gate_v1.py](/D:/Codex/Skillformer/aris-handoff/tools/formal_a4_calibration_plan_gate_v1.py:49) 的 `_stage_limits` 只允许 `seconds/output_bytes`；v2 plan gate 仍导入并使用其 `_validate_stage`。
- [a4_action_common_v2.py](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_action_common_v2.py:220) 将 request 和 projected authorization 的 limits 精确要求为上述两个字段。
- v2 plan gate 第 68 行同时要求 request limits 与 stage limits 完全相等。

设计没有明确这些导入、代码身份和 limits 传递点怎样同步迁移。不能靠删掉既有核对来让新字段通过。

派发要求的 SSH Popen 注入测试止于远端执行之前；真实 stage preflight 在 worker 启动前返回。因此，两者均不能证明 R3/R4 已进入生产调用链。单独对新 helper 或 worker 做假 torch 测试也不能弥补这个缺口。

最小闭环要求：在设计中明确实际调用的 worker 版本、cap 从已验证 plan 经 request/authorization 到 worker 的一致传递，以及受影响的既有精确校验；增加使用真实新入口、合成依赖的本地执行路径检查，证明它实际进入新 worker，在首次 CUDA 显存分配前设置 4096 MiB 上限，并执行 R4。应同时拒绝缺失、错误或相互不一致的 cap。无需服务器、真实 GPU 或真实训练。

**B2 — 阻断：R2 的披露要求没有贯穿拒绝/失败路径，现有终态 schema 与所需证据不相容。**

设计第 32 行要求启动查询的 used、total、utilization、进程个数原样进入 provenance；第 33 行又要求查询失败、格式异常、未知数值均按容量不满足处理。但版本化义务只写“识别新的 BUSY 状态”，未说明拒绝时保存什么、保存在哪里、如何被上层接受。

当前实际路径：

- [formal_training_run_v4.py](/D:/Codex/Skillformer/aris-handoff/tools/formal_training_run_v4.py:89) 直到训练成功结束后才构造 provenance，第 110 行写入。启动或复查拒绝时不会产生该 provenance。
- [a4_remote_stage_v4.py](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_remote_stage_v4.py:187) 的拒绝响应只有 `status/stage/retry`，没有 GPU 样本、检查阶段或失败原因。
- [a4_action_remote_v2.py](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_action_remote_v2.py:128) 与 [a4_action_runner_v2.py](/D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_action_runner_v2.py:214) 都对这个三字段响应作精确相等检查。直接增加诊断字段会被拒绝；只改状态字符串则丢失 R2 要求的披露证据。
- 父进程启动检查与 worker 复查是两个时点；当前成功 provenance 的 `gpu_startup` 只来自 worker 内检查，父进程样本另放在返回详情。设计没有说明如何保留并区分两者。

最小闭环要求：明确成功 provenance 与拒绝/失败记录的最小内容和终态语义。已有观测值应保留，查询失败的量应明确未知并记录原因，不得伪造零值；区分启动检查与载入后复查。同步 remote/runner 的接受规则，并用本地合成路径验证：容量不足、查询异常、复查失败均返回规定终态并保留相应证据；OOM 保持 `FAILED_NO_RETRY`，不生成可接受的训练完成凭证、不自动重试。

这些是对已声明 R2/R4/R5 的落实要求，不是新增实验或扩大 GPU 查询权限。

**已成立、非阻断的判断**

1. 当前用户另有明确指令“请按派发执行（只做本地）”，派发第 2 步也明确限定 fresh PASS 后修改真实 policy 的唯一字段。因此，当前轮次存在条件式本地修改授权；不能把本次 BLOCK 解释为必须重新索取同一授权。但设计第 17 行不宜仅凭历史引用 “Yes, design it” 宣称旧 A8 已被取代，应将当前明确派发授权与历史设计意向区分记录。

2. 真实 policy 仍将旧门槛标为 `APPROVED_BY_USER`，见 [execution_policy.json](/D:/Codex/Skillformer/aris-handoff/config/execution_policy.json:1678)。预注册预算项尚为 pending，并不意味着旧用户资源决定从未生效。拟议改动本身没有改变已冻结科学核心；快照、amendment 和唯一字段机械差异核对是适当要求。

3. R1 将另一主线任务/等待器与普通共享 GPU 使用区分，并要求每次动作确认，方向正确。实现时应严格要求 JSON 布尔 `false`，并沿用现有完整 quiet/authorization 时长检查；该字段是用户对整个窗口的承诺，不是显存测量可以证明的事实。

4. 单卡、`free ≥ cap + 2048 MiB`、未知即拒绝、不轮询、不抢占，以及 native 两臂 cap 留待第二阶段确认，均符合此轮范围。4096 MiB 可作为 codec-1 的待实现工程上限，但预计峰值不是实测证据。

5. “共卡只影响运行速度、只有吞吐与天数受影响”表述过强。固定墙钟预算下，共享争用也可能造成超时和未完成校准。完整完成时，拟议改动不改变既定数据、目标、seed、更新步数和选择规则；未完成时须保留失败并停止相应选择，不能把部分曲线当作完整证据。

本轮只进行了本地只读检查，没有修改文件、查询 GPU、连接服务器、运行训练或释放 hold。按派发第 1 步，应将此 BLOCK 交回 Claude 修订设计，暂不执行其后 policy 修改和实现步骤。
