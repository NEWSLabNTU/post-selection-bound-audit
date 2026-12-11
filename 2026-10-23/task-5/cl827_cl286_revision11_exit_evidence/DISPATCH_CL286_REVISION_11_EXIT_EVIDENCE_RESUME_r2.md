# CL827 派发（r2，取代 r1；r1 作废，未执行）：CL286 修订 11——非零退出而保持 completed 的回执，接续时要能原样重建 [C02]
Tier 1 - 写错的代价是：正式运行里一次已花的访问在后续中断后无法接续、整轮停下，或者改动越出这一处；恢复途径是只在新候选目录改、在合成真值上演练，原候选字节不动，改后做跨家族确认。
Action: run [CL822 第 3 节演练驱动的现有副本 s3cl822\p14_small_native_cl562.py 的新副本，见第 3 节] [C03]
写于 2026-12-01 10:13，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。依据：把关记录 CL826 对终审确认 MUST 1 的处置 [C02]。r2 照 Codex 对 r1 的文档审查改两处：性质 1 限定在子进程退出码非零时，免得与性质 4 冲突；F3 的判据要求能证明第二代确实走了接续重建，而不是第一代等到应答后自己完成 [C11]。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\s3cl822\REPORT_CL822_S3_F2.md` 的 Codex 会话（“CL286修订10”）[C04]；那个会话不在了，就由负责人新开 Codex 会话接手，会话名“CL286修订11”。

**发送条件：** 负责人发送本文件，即批准：在新目录建修订 11 候选；在本机跑测试；在 241 上用新的远端根与短本机根跑第 3 节的合成演练。不批准构建发行包、冻结、安装、正式预检或任何开发集访问 [N01]。

**子代理：** 可以用。代理的结论由你保存的脚本重新得出、印出观察值与判据值后才能进入交付；交付附代理工具调用的范围记录 [N02]。

## 1 这项工作支撑的论文内容

正式阶段的 15 次访问要能一次走完，中间的中断（本机重启、网络中断、应答超时）可以接续 [C05]。修订 10 让“子进程交回 completed 后以非零码退出”的回执保持 completed；但它在父进程里把退出码加进了回执，而子进程写在磁盘上的 `actual.json` 没有这个字段 [N03]。接续时恢复分支从 `actual.json` 重建回执，交给日志层；日志层发现与已发布的载荷不等，抛错，整轮停下 [N03]。这里修的就是这一处。

## 2 第 A 部分：修订 11

**基线：** `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision10_candidate\amendment04\`，清单 [C06]。**新候选目录：** 同级的 `amendment04_revision11_candidate\amendment04\`，目前不存在 [C07]；已存在就停。修订 10 候选一字节不改。

**范围：** 只改 `cl286_truth.py` 中退出码证据的存放位置，以及接续时重建回执的那一处（如需要），外加为它新增的测试。退出码证据放在哪里、怎样保证重建相同，由你决定。控制端、角色、运行时、配置一字节不变；若你认为非改别处不可，停下报告，不要改 [N04]。

**要的性质（科学约束：访问记录与实际一致；登记计算、15 次的次序、访问次数一律不变）[N04]：**
- **性质 1（判定不变）：** 子进程退出码非零时，修订 10 的判定结果不变：交回 completed、身份一致、磁盘字节一致，才保持 completed；其余情形照旧判 stopped。退出码为 0 时不做这项核对，照性质 4。
- **性质 2（跨代相同）：** 一个角色第一次发布的完成载荷，与之后任一代接续时从持久证据重建的载荷必须相同，日志层接受，运行继续。
- **性质 3（证据不丢）：** 非零退出码作为持久证据留下，运行结束后可由审查方读到，且能对应到角色。
- **性质 4（不回归）：** 退出码为 0 的一切路径与修订 10 结果逐字节相同；修订 10 的单元测试、本机回归矩阵照原判据通过。

**必须失败的情形（写进验收计划，运行前记下计划摘要）：**
- 性质 2：把同一序列放到修订 10 字节上跑（本机单元层面即可），必须在接续交给日志层时失败。
- 性质 3：删掉退出码证据，你的检查必须失败。
- 性质 1：修订 10 那 24 个单元判例照原判据。

## 3 第 A 部分的演练（241，合成真值，真实次序）

另建 S3 那套演练程序的副本 [C03]，换成修订 11 候选，用一个没用过的远端根与足够短的本机根（启动前用控制端自己的路径检查算首次启动与接续两次，原始输出存档）。故障只在测试外壳里注入，不在候选代码里：

- **情形 F3：** A1 交回 completed 后以退出码 1 结束（同 F1）；之后在某个后续角色处让运行中断（用演练程序已有的扣住应答等手段，由你选，写进计划）；然后发出原生接续请求。判据 [N04]：
  - 第一代确实结束了：同一 `run_id` 的第一代终态记录存在，状态是允许接续的中断类（如应答超时），不是 completed [N05]；
  - 第二代确实启动了：同一 `run_id` 出现第二代，且 A1 在第二代走的是从持久证据重建的恢复分支，两代合计 A1 只派生一次；
  - 第二代重建的 A1 载荷摘要等于第一代已发布的 A1 载荷摘要，日志层接受；
  - 日志副本里 A1 只有一条且为 completed；15 个角色全部完成，6 次 CL168 完成，最终报告与发布记录存在；退出码证据可读并对应 A1。

  修订 10 上的必须失败情形（第 2 节）要失败在同一处：第二代把 A1 交给日志层时。
- 若你的改动碰到了判 stopped 的分支，另按 S3 的 F2 再跑一次，判据同 S3 [C08]；没碰到就不跑，并在交付里写明依据。

判据在运行前写进验收计划。远端只写本任务的新根；`nvidia-smi` 先跑；nice 19；不动他人进程。

## 4 交付与停止

交付：新候选目录与摘要清单；相对修订 10 的完整差异；验收计划及其摘要的记录时间；单元测试、本机回归与演练的原始输出（观察值与判据值并列）；工具调用范围记录；英文报告与它的提交检查回执。交付后停下。

停止的情形：差异越出范围；任一测试或演练与验收计划不符（保存首次原始输出，不改判据、不重跑）；读取范围按 CL822 补充 S2 的性质划定 [C09]，碰到其禁止类别的文件就停；不明白时停下来问，不要猜。

## 5 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C10] 中 `---` 以下全文。

```claims
N01 | nocode | 发送即批准的范围
N02 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N03 | nocode | 审查方 10:04-10:05 在设备上读了修订 10 cl286_truth.py：第 807 行在核对后加入 child_exitcode，第 774 行子进程写 actual.json 时没有该字段；第 1014-1016 行接续时读 actual.json 作回执，第 1036 行交给 FileJournal；第 471 行载荷不等即抛错。文件名含受保护词，提交检查不允许绑定
N05 | nocode | 修订 10 cl286_truth.py 第 328 行：终态为 interrupted、paused_training、ack_timeout 之外的运行不能接续；审查方 10:05 在设备上读过；文件名含受保护词，不能绑定
N04 | nocode | 本派发规定的范围、性质与判据，依据 CL826 对 MUST 1 的处置，不是对现有代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl826_cl286_gate_cl825_review\GATE_CL826_CL825_REVIEW.md | aaceeb3a3f420750503fe52a02fea29f2d7d0fcc02fc186947b90f8240e9ef6a
C03 | exec | T5\cl286_noise_controls_execution\s3cl822\p14_small_native_cl562.py | 7d172642f3780caea4e343856512076d9cdee84462200e823e2c4f6e1309129c
C04 | sha | T5\cl286_noise_controls_execution\s3cl822\REPORT_CL822_S3_F2.md | 41f7e14933bdd83670713f829a06cf38171f3c41ffea0e9a41f499ae9e5edf94
C05 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\CANDIDATE_SHA256SUMS.txt | df711d0eac84a1cb6965a6c0c8d5db5927dbfa3bef73d4b6e2c55c56f9b294b6
C07 | count | T5\cl286_noise_controls_execution\amendment04_revision11* | 0
C08 | sha | T5\cl822_cl286_revision10_child_exit\s3\SUPPLEMENT_CL822_S3_F2_RERUN_SHORT_ROOT.md | 454315f1e616484926f337f8aa3ea50d489d29c95dc52b9a824bb456177621f5
C09 | sha | T5\cl822_cl286_revision10_child_exit\s2\SUPPLEMENT_CL822_S2_READ_SCOPE_BY_PROPERTY.md | 78d5e9449698aa5dce51f653c86c9dbdc013113377f6535059c1fb2b6acfe783
C11 | sha | T5\cl827_cl286_revision11_exit_evidence\DISPATCH_CL286_REVISION_11_EXIT_EVIDENCE_RESUME.md | 5860e07fabc0f13143f5ce4848ab0bcc8b8271d667e3c876a8c9825b165255dc
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
