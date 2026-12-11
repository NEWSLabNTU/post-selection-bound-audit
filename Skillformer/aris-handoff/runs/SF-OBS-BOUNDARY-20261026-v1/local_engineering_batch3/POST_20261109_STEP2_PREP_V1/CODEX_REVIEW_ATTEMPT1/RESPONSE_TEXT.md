<!-- Relayed by the user in the Claude Code session on 2026-11-09 (~20:00 local), pasted verbatim below. Reviewer as stated by the reply: gpt-6.1-sol, effort xhigh, Codex / OpenAI GPT family, cross-family relative to the author (Claude Opus 5.5). Request: CODEX_REVIEW_DISPATCH_V1.md (f4829e77...). -->

**复审模型 `gpt-6.1-sol`，推理强度 `xhigh`。** Codex / OpenAI GPT 家族，对 Claude Opus 5.5 / Anthropic 的跨家族复审。

9 份送审文件和两份带 SHA 的参考文件均匹配。`e1900` 的预算测试 2/2 通过，两次 `compute_u` 测试均为 15 项通过、1 项因未镜像预注册而跳过。我另行静态比对了 `U_RULE_VERBATIM`，与预注册逐字相同。本轮只读，未重跑测试、连接服务器、运行训练、修改文件或读取排除的咨询材料。

## 阻断项

1. **U 工具会拒绝 readback 合法接受的曲线。** `compute_u_v1.py:87–96` 要求所有 20 点 ADE 都严格大于零，`stabilization_artifacts_v6.py:96–97,143–176` 允许有限的零。例如，一条满足两道门的曲线在 19,200 步降至零，前面的候选仍可计算，但工具会拒绝整条曲线。修正为接受合法的零值。若某个比较的分母为零，单独报告该候选的比值未定义，明确待裁定的口径，继续报告其他可计算候选。现有 `test_zero_ade` 固化了整曲线拒绝，需要拆开覆盖这两种情况。除此之外，五个候选、`0.75 t_k`、严格 `< 0.01`、两臂同时满足、不插值、负改善披露、`U_UNDETERMINED` 和 `final_U=null` 均符合本次 A4 复用路径。`SUMMARY.json`、返回路径、曲线 SHA、逐点 validations、`COMPLETE`、门槛和 head/seed 1001 均与 accept v14 对接正确。全 H 成功是本批选择 A4 的前提，不能推广成一般 U 规则，也不能省略其他 run 的后续失败披露。 [U 工具](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/compute_u_v1.py:74)

2. **预算工具目前只能给粗略工时，不能把输出的墙钟天数直接交用户确认。** `estimate_grid_budget_v1.py:57–89,101–124` 有三处口径不一致。第一，v6 在 FLOPs 和 step-0 V0 之后才启动 `training_seconds`，而估算只补到 post-load，漏掉这段固定开销。完整 run 的 20 次定期验证也被按 `U/H` 一起缩短。关记录器时则根本没有 step-0。第二，失败 run 的速率与完整 run 混算，还会读验收已标为失败证据无效的记录。第三，准入秒数包含训练前拒绝和等待，首末准入之间的跨度漏掉批次开头等待。用该比值除所有工时，还会把独立 codec-2 训练按 S6 并发折算。修正时应分列已验收的成功速率和失败样本，计入固定评估及准备成本，区分训练并发与准入等待，并按实际批次依赖计入 codec-2。`run_id[1:4]` 对当前固定 18 个 ID 正确，适用范围应写明。joint 借用 output_only 速率及“所有 run 跑完”可作为明示假设。完整规模的 **54 + 9 + 9** 正确，另加一次 codec-2 训练。应对合格的 `t_k` 报预算情景，再请用户确认，避免清单要求先有最终 U 才估预算。 [预算工具](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v1.py:57)

3. **修订草案把尚无证据的 D2 判断写成了可由本批解决。** 草案第 60–80、90–94 行正确引用了原网格、joint 单点、回退顺序、A4 描述和两个白名单。QK RMS 的定义也与 native v4 一致。但 `bout` 只覆盖 `3e-4`，即使三条都已验收失败，也不能判断删除 `1e-3` 是否触发第四节的 D2 约束。草案应逐个列明被删点、已有证据和仍待用户裁定的点。L-b 保留原网格，与第四节“两臂共同下移”的约束有冲突，应明列为拟议偏离。L-b/L-c 也应分别写出 joint、回退第 2 步和 A4 的最终拟议值。A4 采用所选诊断候选的 LR，与是否改正式网格是两个决定。“回退暂不启用”也应和“改写回退值”分开。披露应按第五节完整保留 R1–R3 及成本、修订前已见结果、完整训练配方、逐 head/q 的失败与裁剪统计、冻结 codec 证据和原版数据语义，并按实际选项填写被删范围。 [修订草案](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V1.md:58) · [修订申请第四、五节](D:/Codex/Skillformer/aris-handoff/AMENDMENT_REQUEST.md:881)

4. **正式执行链有遗漏，现有 v23 和 worker 不能按设计直接复用。** C1–C4、C6–C9 列出的工作确实存在，但 `a4_action_common_v23.py:101–127,342–380,448–469` 固定了诊断 entry、阶段、18 条 `full` run、H、请求标记和产物范围。`a4_remote_stage_v17.py:190–215` 仍走诊断 gate，accept v14 第 238 行要求 `calibration_pilot`，第 276–285 行强制诊断文件和 variant。仅改 LR 白名单时，trainer v6 第 97–101 行仍会让没有诊断 variant 的正式 Q 回落为标准注意力。现有 codec 训练器还硬编码了 seed 1 和 `codec-1` 产物身份。修订设计应把正式计划与策略投影、worker 的显式 attention、两种 recorder 决定对应的产物验收、joint 的 codec 检查，以及 codec-2 的生产和验收列入端到端测试。C9 的 10 项 `FROZEN` 清单正确，但 v15 并未逐项校验十个 `value`，冻结包需列清并核验各项实际内容。 [执行链设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V1.md:19)

5. **分批可与登记兼容，但设计把可选调度写成了已有能力。** 按 q 分三批、每批 21 条，并让该 q 的 codec-2 使用 codec-1 的 V0 选定 LR，符合登记依赖。按现有诊断写入配额，21 条加批次元数据约 **10,101 MiB**，22 条约 **10,580 MiB**，所以当前 10 GiB 配额下的存储算术成立。但正式批次的 6 h、72 h、并发和 recorder 配额仍要落实为正式批准。按 6 h 硬时限串行计算，21 条就需要 126 h，不能把 72 h 当成全跑完保证。现有 executor v13 第 667–673 行也拒绝其他活跃占用，不能直接执行“codec-2 与 q 批并行”。C7 的 512 MiB 应按实际回传白名单、失败文件及编码封套核算。还应保留 D2 所需的各个 LR 的已验收 checkpoint 引用，供 G1 后评分。 [分批与回传设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V1.md:64)

6. **有种子失败时，已有规则约束了哪些数据可进入 LR 均值。** 预注册第 362–363、404 行要求三个种子的均值，且禁止失败前缀进入正式选择。因此，缺一条就没有该 LR 的登记均值，用幸存种子的均值属于协议修订。真正待决定的是没有任何 LR 集齐三条、并列，或必要对比与 D2 证据缺失时的处置。失败试验仍计入预算。必要作业失败还须按第 555 行进入 `indeterminate` 的判断，不能把缺失当作通过 D2。 [预注册选择规则](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:362)

7. **回读前的停止命令及放行条件需要修正。** 清单第 16–24 行调用的两个 `stop` 脚本只凭 `warm.pid` 和宽泛的命令行模式，无法证明 PID 仍属于原预热进程。现有 shell 转义还会把 `|` 作为普通 grep 字符传入，正常预热命令可能根本匹配不上，而最终退出 0 仍不能证明已停。应在发信号前核对原预热路径、PID 与进程起始身份，无法核验就停止，再以独立探测确认两个预热进程均已退出。VPN 连通、动作授权和新鲜 `ps` 应覆盖**第一条 SSH 前**及每个独立远端动作。重测时钟通过、已登记且窗口覆盖 readback 后，再取 readback 专用的新鲜探测与 VPN 证据。最后，runner v23 会把 `RUNNING_BY_READBACK` 或 `UNRESOLVED` 也包装为 `READBACK_PASS`。清单第 56 行须改为按 `verified.outcome` 和 reconcile 审计确认是否释放占用，只有已验收的 `COMPLETE` 才进入 U 计算。 [回读清单](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V1.md:10)

## 非阻断意见

- 草案第 9 行的 `AMENDMENT_REQUEST.md` SHA 是起草快照，与本轮提供的参考 SHA 不同。保留历史值，并明确标出本轮复审依据的版本和后续用户决定。
- “加不加 recorder 轨迹逐位一致”应限定为已测的 CPU 路径。关闭 recorder 会移除 step-0 和诊断 I/O，影响工时、产物与验收。是否保留由用户决定。
- `compute_u_v1` 应明确输入须来自已登记的目标 readback。真实 accept v14 已把所选候选与两条 seed 1001 run 绑定，工具本身则信任 `verified.selection`。现有服务器测试使用手工 fixture，未覆盖验收器到工具的实际交接。

VERDICT: BLOCK
