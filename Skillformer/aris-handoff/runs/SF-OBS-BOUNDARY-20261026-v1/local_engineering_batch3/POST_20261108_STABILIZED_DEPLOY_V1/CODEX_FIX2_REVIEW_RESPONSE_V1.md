VERDICT: BLOCK

## BLOCKING

### B1 — 失败回读可以读取并回传批准范围未列出的 provenance

**位置** [stabilization_artifacts_v3.py:46](stabilization_artifacts_v3.py#L46)、[a4_action_common_v18.py:485](a4_action_common_v18.py#L485)、[a4_detached_remote_v12.py:45](a4_detached_remote_v12.py#L45)、[a4_detached_remote_v12.py:330](a4_detached_remote_v12.py#L330)、[formal_training_run_v12.py:257](formal_training_run_v12.py#L257)。

v18 的回读门禁要求进程扫描、unknown 字段和现有 `LOG_SCOPE` 原文。现有 `LOG_SCOPE` 列了重缩放日志、前缀曲线和失败记录三项。认证为 `FAILED`、`CHILD_HARD_KILLED` 或 `WATCHDOG_KILLED` 后，remote v12 还会尝试读取并回传 `training/provenance.json`，单文件最多 44 MiB。该文件含按加载顺序记录的 D0、V0 record ID，以及数据和控制文件的元数据。服务器端文件白名单、字节上限及先前的 launch 存储批准都不能替代本次回读的范围授权。

**可复现路径** 全链测试中的 `Case.open_local()` 以现有范围文本开门，后续 `prov_ok` 用例在没有额外 provenance 范围原文的情况下仍期望接受该文件。WSL 已重跑的 `FailureEvidence.test_provenance_collected_and_dropped_after_log` 则直接验证 remote 的失败分支确实收集该文件。两条路径合起来确认从 gate 到回传的授权缺口。修复可选择让 gate 明确要求此项回读范围并测试旧范围被拒，或撤回此次新增的失败回读项。 [test_stabilized_chain_v3.py:56](test_stabilized_chain_v3.py#L56)、[test_stabilized_chain_v3.py:530](test_stabilized_chain_v3.py#L530)、[test_remote_failure_evidence_wsl_v3.py:94](test_remote_failure_evidence_wsl_v3.py#L94)

### B2 — 完整训练 provenance 的验收只检查历史的步号和长度

**位置** [stabilization_artifacts_v3.py:326](stabilization_artifacts_v3.py#L326)、[a4_detached_accept_v11.py:206](a4_detached_accept_v11.py#L206)。

`validate_failure_provenance()` 通过身份、步号序列、重缩放计数和 accounting 检查后，直接采用 `best_update`。它没有验证 loss 字段、V0 ADE 的有限性、最佳步与曲线的对应关系，以及重缩放事件是否落在运行范围内。它在与失败记录和曲线同时返回时也独立打标，无法发现两份历史互相矛盾。认证终态独立处理，受影响的是可用失败证据的标签。

**可复现路径** 以 `ParentAcceptance.test_failure_provenance_validates` 的完整 40 步输入结构为基础，逐个改变以下字段并用 `canonical()` 编码，然后调用真实 `a4_detached_accept_v11.failure_prefix()`。本次在内存中验证，基线和四种负例均得到 `FAILURE_PROVENANCE_EVIDENCE`。

| 单独注入的改动 | 实际结果 |
|---|---|
| 删除 `result.losses[0].loss` | 有效 |
| 将 `result.validations[0].V0_ADE` 设为字符串 `"NaN"` | 有效 |
| 将 `result.best_update` 设为 999 | 有效，回执写入 999 |
| 将唯一的重缩放事件步号设为 999 | 有效 |

可复用现有 loss、曲线和事件验证，核对同时返回的重叠历史，并保持无效可选证据与终态判定分离。 [test_fix2_worker_wsl_v1.py:433](test_fix2_worker_wsl_v1.py#L433)、[stabilization_artifacts_v3.py:69](stabilization_artifacts_v3.py#L69)、[stabilization_artifacts_v3.py:108](stabilization_artifacts_v3.py#L108)、[stabilization_artifacts_v3.py:215](stabilization_artifacts_v3.py#L215)

### B3 — 重缩放日志写入前触发截止会连带拒绝此前已提交的曲线

**位置** [formal_s6_train_v5.py:113](../POST_20261107_STABILIZATION_V1/formal_s6_train_v5.py#L113)、[formal_s6_train_v5.py:145](../POST_20261107_STABILIZATION_V1/formal_s6_train_v5.py#L145)、[formal_training_run_v12.py:183](formal_training_run_v12.py#L183)、[formal_training_run_v12.py:214](formal_training_run_v12.py#L214)、[stabilization_artifacts_v3.py:236](stabilization_artifacts_v3.py#L236)、[a4_detached_accept_v11.py:194](a4_detached_accept_v11.py#L194)。

trainer 先把本步重缩放事件加入内存历史，再调用 `record_rescaled()`，随后才调用 optimizer。若日志回调的 `check()` 在写入前抛出截止异常，失败记录包含本步的重缩放事件计数，而持久化日志仍停在前一步。真实写入路径在此情形下产生 `events_match_log=false`。验收器将整组证据标记为 `FAILURE_PREFIX_EVIDENCE_INVALID`，包括与中断事件无关的已提交 V0 曲线。原始字节仍保留，终态也维持原判定。

**可复现路径** 在有已提交验证点的 worker fixture 中，让下一步发生 FP32 总范数溢出，并只在 `record_rescaled()` 写入前的 `check()` 注入截止异常。验收侧已用真实入口重现该记录形状。第 2 步曲线已提交，第 3 步发生首次重缩放且尚未写日志时，失败记录为 `last_completed_update=2`、`rescaled_count=1`、日志 `count=0`、`events_match_log=false`。同时送入曲线和记录，回执为 `FAILURE_PREFIX_EVIDENCE_INVALID`，错误为 `failure record rescale log reference differs`。同一曲线配上无中断的失败记录得到 `FAILURE_PREFIX_EVIDENCE`。应区分最后一次已尝试的事件和已经持久化的日志，或将已提交曲线与日志写入失败分别验证，保留对已完成前缀的计数和事件顺序检查。

## NON-BLOCKING

- 上一轮 B2 的普通路径已闭合。worker 和父进程使用同一个回执序列化函数，父进程的回执写入、截止和预算故障测试均留下 `parent_acceptance` 记录。`PrefixWriter.attach()` 延用既有上限，44 MiB 的输出限额对应 110,100,480 字节的前缀存储上限。上一轮 B3 所列的曲线计数、事件时间、阶段 accounting 和非有限验证值负例均已覆盖。 [formal_training_run_v12.py:276](formal_training_run_v12.py#L276)、[formal_training_run_v12.py:307](formal_training_run_v12.py#L307)、[formal_prefix_artifacts_v3.py:116](formal_prefix_artifacts_v3.py#L116)、[stabilization_artifacts_v3.py:184](stabilization_artifacts_v3.py#L184)
- 静态核对了登记的训练路径、seed、调度和验证边界。D0 和 V0 分角色加载各自的真值，更新用 D0，V0 ADE 按样本对 V0 真值求平均。此次部署修复保留这条路径和预注册参数。远端入口经固定参数构造命令并从 stdin 传配置，文件采集以目录 FD 和 `O_NOFOLLOW` 限制路径。B1 是采集权限缺口。 [formal_training_run_v12.py:127](formal_training_run_v12.py#L127)、[formal_s6_train_v5.py:134](../POST_20261107_STABILIZATION_V1/formal_s6_train_v5.py#L134)、[formal_s6_train_v2.py:37](DEPLOY_DRAFTS_V3/bundle/formal_s6_train_v2.py#L37)、[a4_action_runner_v18.py:65](a4_action_runner_v18.py#L65)、[a4_detached_remote_v12.py:52](a4_detached_remote_v12.py#L52)
- 证据范围仍是 CPU 合成数据和本地故障注入。真实 GPU 表现及 U 冻结工具均不在本轮验证范围。

## 实际重跑的测试及结果

三组 WSL 测试使用 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B`，逐个设置 120 s 外部时限，`TMPDIR=/dev/shm`、`CUDA_VISIBLE_DEVICES=`，未传报告路径。

| 测试 | 结果 |
|---|---|
| `test_fix2_worker_wsl_v1.py` | 11/11 PASS，exit 0 |
| `test_worker_to_acceptance_wsl_v3.py` | 3/3 PASS，exit 0 |
| `test_remote_failure_evidence_wsl_v3.py` | 8/8 PASS，exit 0 |

另用 Windows `python.exe -I -B` 经 stdin 执行只读内存探针，复现 B2 的四种漏拒和 B3 的验收拒绝。B3 的 worker 注入路径按代码核对。Windows 全链脚本仅静态核对，未重跑。

## 复审者身份

Codex（OpenAI，GPT-6 家族），相对实现者 Claude Opus 5.5（Anthropic）为**已知跨家族**。本次在现有 Codex 会话中执行，**非 fresh**。以 ARIS Phase 2.5 和本轮请求为准。复审期间未连接服务器，policy、预注册、合同的 SHA-256 均与审查前相同。唯一持久写入为本回执。该结论不解锁 upload、launch、readback 或其他服务器动作。
