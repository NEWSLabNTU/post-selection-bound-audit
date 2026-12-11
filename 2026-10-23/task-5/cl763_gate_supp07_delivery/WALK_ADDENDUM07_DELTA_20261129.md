# WALK_ADDENDUM07_DELTA_20261129：补充说明 07 对植入信号对照真实运行走查的改动（只列改动或新增的行）

级别 3 - 写错的代价是冻结 07 与 v1.3 r3 之后才发现新读数在真实运行的某一步走不通、或让恒等组在已用访问之后失败；恢复途径是冻结前的 GPT 一侧最终差异审阅与负责人签字，本表不批准任何运行。
Action: none
写于 2026-11-29 09:45，审查方，skills 发布 `T5\cl635_skills_release_active`。底表是 05 的走查 [C01] 与 06 的增量 [C02]；本表只列 07 草稿 v0.15 [C03] 与 v1.3 r3 [C04] 改动所及的行，其余行照底表。

| 步骤（底表行号） | 输入 | 留给下一步的状态 | 这里能失败的方式 | 失败的后果 | 演练 |
|---|---|---|---|---|---|
| 0b′ 可行性签字（06 增量 0b） | 阶段 0 真实输出 | 两项策略都“不可行”的机器可读记录 [C05] | — | 已签；第二族一切运行不做（07 第 5 节第 1 项） | 演练 r3：驱动 22 组全是第一族 |
| 7′ 恒等组（第一族、抽次 0、零档，两项策略）在已有输出写完之后算 07 第 3 节 | 内存里的派生表（与真实表逐字节相同，P02）、开发集结构、对象编号表、植入面 | 新文件 `supp07_readings.json`；已有 17 个文件不变 | (i) 计算抛错；(ii) 写这个文件时出错（在 try 之外，入口 `run_planted.py` 第 405–421 行 [C06]） | (i) 写失败记录，恒等组照常完成，07 第 3 节记“未算出”（07 第 3 节第 9 项）；(ii) 恒等组在已用访问之后失败，05 的恒等读数也拿不到，按 05 处理 | (i) P26；(ii) 未演练：演练用真实对象编号结构没有出现，NaN 由 `strip_private` 处理；交 GPT 一侧审阅是否收进 try |
| 7″ 恒等组多出的时长 | 同上 | — | 重负载下 G_direct 约 198 秒、P_del 约 25 秒，峰值内存不变 | 不影响 B 的决定以外的事；B 的决定按第 1 阶段实际墙钟（05 第 3 节），多出的时长计入 E₁ | 演练 r3 `timing.json` |
| 12′ 驱动排阶段 3 | 不读新文件 | 同底表 | 驱动或读数脚本打开新文件 | 05 第 3 节“阶段 3 结束前都不读”被破 | P22：两份源码不引用；演练进度行与驱动日志不含它 |
| 14′ 读数（一次） | 全部输出，含两个新文件 | 07 第 3 节读数；07 第 5 节第 7 项要的 U 位置与 k̄_F | 读数脚本出错 | 不花访问；修脚本重跑分析，不重跑运行 | 读数脚本未写（07 的句子按第 4 节照填） |

- 结论：07 不新增花费点与等待；新增一条残余风险（7′(ii)），不拦冻结，交最终审阅。

```claims
C01 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C02 | sha | T5\cl740_family2_construction_amendment\WALK_ADDENDUM06_DELTA_20261128.md | 26b3a3e78d1750232cdbce2727a2d5e9586e52471a96930f2bee855941ab5448
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_15.md | b35d9ee7decf14fa56dac929271632339d8ba18f392a5de42fa4b94db9b74438
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r3.tar | 637fcb96c34933c14bccadd53ac05782d99a1ea4f25ce4402d2c4cb642438fe4
C05 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\run_planted.py | 405 | contains "if a.family == 1 and a.draw == 0 and a.level == 0:"
```
