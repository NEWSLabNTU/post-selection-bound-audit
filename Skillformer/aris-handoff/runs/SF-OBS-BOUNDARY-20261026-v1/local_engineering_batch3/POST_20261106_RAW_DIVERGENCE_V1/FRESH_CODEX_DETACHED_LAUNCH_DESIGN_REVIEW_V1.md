# C · 脱离式 launch 和 readback 设计审查

**VERDICT: BLOCK。** 设计交 Claude 修订。C 停在只读审查，尚未实现 launch、readback 或旧任务收养。

审查者为 fresh Codex 子智能体 `/root/raw_detached_design_review`，OpenAI，派发参数为 GPT-6-Astra / high，使用无继承会话的派发。审查者未获可独立核验的实际 served-model 标识。相对设计者 Claude Opus 5.5（Anthropic）是 cross-family，相对 Codex 执行者是 same-family provisional。结论由执行会话整理归档。

- 设计 `POST_20261106_DETACHED_LAUNCH_V1/DETACHED_LAUNCH_AND_READBACK_DESIGN_V1.md` · SHA-256 `53ea523f1fe6d6f3fe7195a06e01e7bea71d98781d367b369acf0be7b76b35b7`。
- 本次派发 · SHA-256 `6847a60dd4c94de7ea9f4ded612cb205500b4af4dab0e73ba056b75c5ead7058`。
- 本地 raw 条目仍是 `FAILED_NO_RETRY`、ATTEMPT1、全锁。用户手动看到的 stderr、缺失的 `training/` 和退出时刻只用于诊断，尚未经 readback 验收。

## Blocking

1. **旧同步任务缺少可重建终态的证据。** 设计第 37–40 行列出的文件并不保证保存 child exit、父子进程起止时间和当次 bundle 核验记录，这些值原由 `a4_action_remote_v6.py:132,148–154,298–305` 在监督期间取得，由 runner 在第 205–233、261–273 行校验。产物完整不证明 child exit 0，错误正文加缺失产物也无法排除任务仍在运行。设计须规定归属与终止的可认证证据，缺失值留作 unknown，证据满足后才可登记 `FAILED_CONFIRMED_BY_READBACK`。旧 `FAILED_NO_RETRY` 记录永久保留。
2. **startup GPU 检查重复。** 设计第 21–23 行先建 `gpu_checks/startup.json`，再调用原 stage v6。该 stage 第 180–185 行会以 `exist_ok=False` 自行创建目录并执行 startup，按原设计会直接失败。须明确唯一执行者，保留 startup/post_load、cap、exit 3 以及观测位于 child 时间区间的验收条件。
3. **短 launch 关闭后缺少在途互斥。** 现有 gate close 把 `execution_forbidden` 置为 true，common 的 conflict 只查仍 open 的条目。直接复用后，脱离进程可能继续占卡，但门禁会认为可开新任务。设计须将传输关闭与远端占用分开，`LAUNCHED`、`RUNNING` 及 launch 结果未知都要保留冲突锁，readback 有独立的只读例外。参考 `a4_action_gate_v6.py:83–95`、`a4_action_common_v6.py:448–452`。
4. **readback 与原任务的身份和失败证据格式冲突。** 现有 validator 绑定原 action、entry、plan SHA、root 和 SSH return code。readback 成功取回失败证据可以 exit 0，而原 task 失败用 exit 2。现有 gate 还禁止其他条目占用同一 root，旧 record-result 校验原 runner 和 summary；失败封套清空 `task_stderr`，现有 runner 只允许成功任务带该字段。因此设计须分离 readback 传输身份、原任务终态和失败证据存档，避免修改原记录或扩大成功 stderr 白名单。参考 gate 第 56–58 行、remote 第 334–335 行、runner 第 205–223、316–333 行。
5. **脱离 watchdog 与 launch 握手缺失。** GNU timeout 由原 SSH command 建立，setsid 脱离后不会自动继承原进程组监督。设计须规定独立 watchdog 的归属、同一批准计时原点、killpg 和 reap、握手上限，以及启动失败、快速终态、显存拒绝、回包丢失的处理。等待 `RUNNING` 不能无期限，也不能把缺失或陈旧 state 解释为确定运行。参考 runner 第 81–91 行、remote 第 146–152、307–311 行、wire 第 148–165、175–185、234–245 行。

## Non-blocking

- 固定 `gpu_checks` 的确切文件名。为 legacy 失败材料列出三份任务控制文件和逐文件上限。
- 区分三件产物的原始 output 上限和包含 base64、state/result、日志、GPU 观测的 readback 封套上限。
- 原子发布 state，终态引用已提交 result。运行中部分日志只作临时观察。
- readback 耗时应按获批传输量计算。E2 v7 的告警措辞扩展继续只适用于成功任务。

此审查未对今晚 raw 的远端最终状态作认证。服务器读取、真实 policy 更新、任务启动、hold 释放和 U 冻结均未发生。
