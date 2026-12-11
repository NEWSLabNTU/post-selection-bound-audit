VERDICT: PASS  
SCOPE_COMPLETE: yes  
BLOCKING: 0  
B1: CLOSED_AT_DESIGN_LEVEL  
B2: CLOSED_AT_DESIGN_LEVEL  
IMPLEMENTATION_ACCEPTANCE: NOT_PERFORMED

审查身份：fresh Codex 子会话 `/root/shared_gpu_design_v2_fresh_review`。请求路由为 OpenAI `gpt-6-astra`、reasoning effort `high`；实际 served model/effort 未由独立返回元数据确认。设计作者在受审文件中署名 Claude Opus 5.5（Anthropic，非 fresh）。本次相对该作者属于跨家族设计审查；相对 Codex 父执行会话属于同家族，不能将本报告称为已完成的跨家族实现验收。

本次只读核对 V2 设计、V1 阻断意见、原派发、现有生产调用链及相关测试源码。没有运行测试、查询 GPU、连接服务器、启动任务、修改文件或释放 hold。PASS 表示 V2 已充分规定修复与验证义务，可以进入用户已授权的本地实现步骤；不表示未来实现已经通过测试。

三份指定输入的 SHA-256 全部匹配：

- `CODEX_DISPATCH_SHARED_GPU_V1.md`：`b8671f44d96e1f5c5e77b31f996ad50c1681bb595b63caa85fc8afad9200af75`
- `FRESH_CODEX_SHARED_GPU_DESIGN_REVIEW_V1.md`：`5c8e472cf8013ced47097a237b2791f82ecf54a87795007c62d94f3c1fedcf57`
- `SHARED_GPU_START_RULE_DESIGN_V2.md`：`af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5`

已核对合同、实验计划、tracker 相关历史、预注册、真实 policy 和 ARIS 安全审计。审查期间核得：

- policy：`6e76924061d728232ff036e06ebd4cccee6a15d6ffab9b6e10bbe67a6899d9e1`
- 预注册：`d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`
- 合同：`7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354`

**B1 判断：设计层面关闭。**

V2 已明确将真实链路迁移为 stage v5 → calibration v4 → training run v5，并同步 training boundary v5 的代码身份集合。它没有把新增一个未被调用的 helper 当作修复完成。

这对应现有生产路径中的实际问题：stage v4 从 calibration v3 获取 `training_worker`，而 calibration v3 从 training run v4 导入 worker；training boundary v4 的 `TRAINING_FILES` 又固定绑定旧版。V2 同时明确 plan、request、投影授权、startup check 和 worker 的 cap 一致性，并要求缺失、类型错误及不一致均拒绝，覆盖了现有 plan gate、common 和 boundary 的字段核验边界。

V2 还将验证提升到真实新 stage 入口和真实 `bounded_call` 的 spawn 子进程，要求合成依赖在子进程中实际生效、证明调用 v5 worker、首次 CUDA 分配前设置 cap、执行 post-load 检查，并生成规定 provenance。这补足了仅走 preflight 或注入 SSH Popen 无法证明 worker 行为的 V1 缺口。

当前 codec 路径先建立类型并载入 CPU 数据，随后进入 `train_codec`，模型的 `.to(device)` 位于该函数内。V2 选择在 post-load 检查通过后、进入训练之前设置 cap，与此路径相容。这里确认的是插入位置与调用链可实现，不是实测显存结论。

**B2 判断：设计层面关闭。**

V2 已给出固定观测 schema、两个不同 phase、独占落盘位置及成功、容量不足、未知、训练失败四类终态。未知量保留为 null 并记录原因；startup 和 post-load 不再混为一份“启动”证据。观测文件放在 `training/` 外，也避免了容量拒绝时提前创建训练提交目录。

V2 明确要求 remote v3 和 runner v3 对终态字段集合及回传观测 SHA 同步校验，并要求 OOM/其它训练失败保留已经存在的观测、保持 `FAILED_NO_RETRY`、不得生成可接受 completion。它还指定 stage 读取 post-load 观测文件，不依赖异常文本传递结构化证据。该安排可以在现有 supervisor 不传递异常对象的条件下实现。

因此，V1 中“只改 BUSY 字符串但丢失证据”及“追加字段被现有精确 schema 拒绝”两个问题，现在都有明确的修复和本地测试义务。

**非阻断实现核对事项。以下是 V2 已承诺要求在现有代码中的具体落点，不是新增设计条件。**

1. **新 `_stage_limits` 必须实际进入调用路径。** 现有 plan gate v2 导入 v1 的 `_validate_stage`；该函数内部查找的是 v1 模块的 `_stage_limits`。仅在 v3 定义同名函数不会改变导入函数的全局绑定。实现“使用自己的 `_stage_limits`”时，须同步处理这一调用关系，同时保留其余 stage 校验。真实新入口的合法 cap 用例应通过，不能只单测新 helper。

2. **版本迁移须覆盖内部 import 和启动命令。** training run v4 自身导入 boundary v4；remote v2 的 `run_task` 还直接拼出 `a4_remote_stage_v4.py`。这些必须随 V2 规定的新调用链迁移，不能只更换 REVIEWED 中的文件名。逐文件 diff 应明确显示这些必要改动。

3. **spawn 后原异常类型不会保留。** 现有 `formal_data_supervisor_v3._child` 将异常转换为标记和字符串；父进程重新抛出 `BoundaryError` 或 `RuntimeError`。stage 不能只用 `except GpuCapacityError` 接住 post-load 拒绝。按 V2 设计读取并校验专用观测文件即可解决；没有有效拒绝观测的训练异常仍应保持普通失败，不能因存在一份 PASS 观测就改判容量不足。V2 的真实 spawned-child 拒绝和 OOM 测试应验证此处。

4. **成功与失败两条返回路径都须迁移。** 现有 runner 的 `validate_training` 仍要求进程数为零且显存使用量小于 1024 MiB；remote 的异常分支会清空 artifacts，runner 的失败分支也要求 artifacts 为空。V2 的新成功 provenance、失败观测回传及精确 schema 校验必须落实到这些位置。测试应把生成的终态证据送入真实 remote/runner 验证路径；手工构造一个已标 PASS 的 envelope 不能单独证明该要求完成。

5. **保留原派发的测试义务。** V2 新增的真实 worker 测试不能替代原派发中的恰好等于容量门槛、多 GPU、异常格式、查询超时、最终 spec 的真实 v5 preflight 和旧套件回归。R1 还应实现 V2 明确规定的 null 拒绝。旧测试主要覆盖旧版本、preflight 和合成返回，不构成新 worker 已验证的证据。

以上落点均可通过 V2 已授权的版本化实现与测试完成，无需增加实验、修改科学参数或扩大服务器权限。旧文件保留；必要 import、schema、状态及证据处理改动应在 diff 中如实呈现，不应借“其余逐字节相同”遗漏新调用链必须迁移的位置。

**授权与研究范围判断。**

V2 已正确区分历史 “Yes, design it” 的设计意向与本轮“请按派发执行（只做本地）”的执行授权。结合本轮用户明确指示，本 PASS 后可以继续原派发第 2–5 步：先保存快照与原文，登记 amendment/tracker，仅修改真实 policy 的 `lab_resources.startup_idle_gate`，机械确认项外内容未变，再实施本地版本化、合成测试及交付复审准备。无需重复索取已经给出的这项条件式本地授权。

真实 policy 当前仍保存旧 idle 门槛；已完成的 codec-1 task 条目为 `GPU_BUSY_DO_NOT_START`，`execution_forbidden=true`，相关服务器/GPU/数组读取授权开关为 false。设计 PASS 和 startup 规则登记均不会重开该条目，也不会产生新的服务器动作批准。`read2-final-20261105-hold` 不得释放。

本次变更只涉及 GPU 启动容量规则及其证据链。V2 保留单卡、单任务并发、不抢占、不轮询、不自动重试、完整 quiet/授权时长检查和逐动作批准。native 两臂 cap 留待第二阶段用户确认。数据角色、K、seed、batch、训练步数/epochs、损失、选择规则、墙钟及产物/回传预算均不因本次修改而改变；预注册和合同不得编辑。

V2 对科学影响的修正也成立：完整完成时沿用既定计算定义；共卡争用造成超时或未完成时，保存失败并停止相应选择，不能把部分结果视为完整校准。4096 MiB 是待验证的工程上限，不是显存峰值实测，也不是任务可完成的保证。

本报告允许进入已授权的本地实现与验证；服务器查询、上传、训练、正式测试解锁和 hold 变更仍不在本次授权范围。
