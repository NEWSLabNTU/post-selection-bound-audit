VERDICT: BLOCK

# v21 raw readback 共存绑定第十一次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用原会话，非 fresh。

## BLOCKING

### B1　与现有 CL107 共存的决定被用来填入另一项尚无依据的 60 分钟确认

`execute_delegated_action_v11.py:644–683` 用探针确定当前的两个 running 字段，并把 `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` 直接填成 `max(60, …)`。本次 readback 得到 60。v20 将这个值作为独立的开门条件，要求至少 60 分钟，并覆盖动作所需时间（`a4_action_common_v20.py:447–454,474–477`）。当前探针和 `CLEAR` 检查只描述当时的进程。CL107 决定与用户转达的回复只确认可和现有 CL107 并行，以及一次 SSH 不影响该任务。批准文本引用的 11 月 6 日保证明示适用于「我们这边在训练的时候」。本次申请恰恰在自己的训练结束后执行，送审材料中没有覆盖本次回读启动后至少 60 分钟的新增 preflight / launch 静默确认。先前时钟动作中写入的 60 也只属于该次批准，不能顺延为本次的事实。见 `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md:11–13,27–32`、`USER_CL107_COEXISTENCE_DECISION_VERBATIM_20261108_V1.md:3–6`、`BINDINGS_V10/OTHER_MAINLINE_REPLY_V1.md:3–5`、`BINDINGS_V10/RAW_READBACK_REQUEST.md:10`。

**复现。** R7 只有合成当前进程观察和已绑定的 CL107 决定作为共存输入，驱动仍自动写入 `QUIET=60`，真实 v21 gate open 成功，runner 到达注入的 SSH `Popen`。在内存按记录时刻重放同一批准，原值通过，只把该值改为 0 后由 v20 拒绝，错误为 `A4 hold/VPN/wake/mutex/quiet confirmations differ`。证据见 `test-evidence/Fdcf/oR7/a4_raw_readback_20261108_v1/R20261108T100947246_fdc2/APPROVAL_V1.json` 及同目录的 open 审计和步骤日志。

**分级。** 这项影响服务器动作授权的事实依据，超出只影响本地可选失败证据标签的范围。

**建议。** 保留 v20 的静默门槛。为本次回读记录适用的用户确认或静默截止时间，让执行驱动在 init 前根据该记录填写剩余窗口。缺少确认或窗口不足时停止。继续用新鲜探针确认当前进程，用 CL107 决定证明可和该现有任务并行。这三项证据各自负责一条条件。补一条仅有 CL107 决定、没有未来静默确认时不得到达 init 的负例。

## NON-BLOCKING

本轮无新增。

## 四项专门判断

1. **包装机制保留了 v20 其余检查。** v21 在执行前核对 v20 模块及 evidence v1 的已审字节，运行时只替换 common 的批准校验函数。GPU 字段为真时先限制为 readback，要求 running 为真，校验 decision 的五项绑定及其同目录回复的大小、文件类型和 SHA。随后只把 GPU 字段在副本中置假，原始批准仍为真，v20 的完整校验继续运行。launch 和 upload 仍拒绝 GPU 共存。gate 与 runner 都经过包装，runner 在 SSH 前复验，record-result 仍检查 v20 runner 的 SHA。保持历史计划的 v20 链指纹可接受，新增的三个包装文件由 v11 的复审清单单独绑定。见 `a4_action_coexist_v21.py:33–89`、`a4_action_gate_v21.py:10–17`、`a4_action_runner_v21.py:11–23`、`a4_action_common_v20.py:347–355`、`a4_action_runner_v20.py:153–178,194–199`、`execute_delegated_action_v11.py:591–605`。
2. **现有 CL107 的身份和回复来源足够，批准记录的未来窗口仍有 B1。** 两份共存文件与时钟动作所用决定及转达回复一致。回复文件如实标明由用户转达。针对已存真实探针，CL107 当前活动和 GPU 字段填真有依据，五项复用字段匹配决定和回复。无 CL107 的用例两个字段为假，五项为 null，并回到原校验。共存决定适用的是现有 CL107，独立的未来静默字段见 B1。见 `execute_delegated_action_v11.py:619–622,644–683`。
3. **允许名单对送审的 CL107 进程足够保守。** 本地核对源探针记录及 stdout SHA 后，按完整 comm 和 args 逐条匹配。实际计数为 `job_formal.py` 1、`train_entry.py` 1、worker 4，分别受 1、1、8 上限约束。离线解析原始输出确认只新增六条 CL107 进程，GPU 命中的 CL107 PID 占用 10,228 MiB。变更参数、超过 worker 上限、同账户其他进程出现在 GPU 列表均被拒绝。upload 与 launch 不传入这份名单。源探针仅用于证明名单出处，原记录的 `STOP_FOR_USER` 仍不满足执行器的 `CLEAR` 检查。见 `execute_delegated_action_v11.py:303–350,619–621`、`SERVER_PROBES/clock_20261108T1730/INSPECTION.json`。
4. **测试计划的期限替换合适，测试声明可定位。** 核对本次干跑实际生成的 launch 计划和控制文件，语义变化仅为授权的 `expires_at`，随之改变的只有测试副本路径及派生 SHA。生产计划、生产 readback 目标均未变化。196 项结果保留 v10 的全部 174 个用例键并新增 22 项，分别覆盖共存正负例、复审绑定、包装拒绝及 v20 文件漂移。A–H、R1–R7 都有结果。R7 是测试投影上的真实入口回归，B1 所指出的实际授权缺口仍独立存在。见 `test_launch_plan_v1.py:22–42`、`BINDINGS_V10/EXECUTOR_V11_TEST_RESULT.json.txt`、`BINDINGS_V10/DRY_WALK_EXECUTOR_V11_RESULT.json.txt`。

## ARIS Phase 2.5 与实际重跑

- 请求、清单和清单内 55 项 SHA-256 均匹配。三份生产计划在 V7–V10 间字节相同。生产 readback 仍绑定原 raw 启动、原进程读取范围、300 s 动作限额和 64 MiB 回传限额。readback 使用原有 v20 数据与终态边界，无 GPU 启动或训练动作。训练超参数、数据拆分、损失和 V0 对真实目标的评估沿用已审计划。
- Windows Python 3.9 `-B test_execute_delegated_action_v11.py` 退出 0，196 项通过，证据目录 `test-evidence/G3ac`。
- Windows Python 3.9 `-B dry_walk_executor_v11.py` 退出 0，A–H、R1–R7 通过，证据目录 `test-evidence/Fdcf`。使用 policy 副本、真实 v21 gate 和 runner，注入 SSH `Popen` 与 VPN 转录。R7 登记 `READBACK_PASS`，占用 `RELEASED`。
- 额外的本地只读检查核对了真实源探针的行与 SHA、实际测试投影差异、已登记时钟 `812391d9…` 及 R7 的静默字段。时钟检查仅读取现有记录。

本轮无服务器连接、网络命令、真实 rasdial 或提权。真实 policy、预注册和合同 SHA 前后相同。本复审不授权服务器动作。
