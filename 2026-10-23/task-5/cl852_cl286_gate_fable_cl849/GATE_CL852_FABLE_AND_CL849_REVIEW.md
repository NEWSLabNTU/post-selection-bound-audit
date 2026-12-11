# CL852 把关记录：Fable 对修订 12 容量处置的问询、Codex 对 CL849 r2 的派发审查，逐条核对与处置
Tier 1 - 判断错了的代价是：修订 12 留着让运行接不上或让已花访问作废的路径，或者为不影响访问的事加改动；恢复途径是补充 S1 只在新候选目录改、在 241 上合成演练，改后做跨家族确认。
Action: none
写于 2026-12-01 16:03，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。对象：Fable 回答 [C02] 与发送报告 [C03]；Codex 派发审查 [C04]。`cl286_truth.py` 的行号我都在设备上打印过，文件名含受保护词，用 [N01] 标注。

## 0 结论

**Codex 的 CONFIRM 成立；它的两条实施要点有一条要传给执行方。Fable 的回答有分量：它指出修订 12 只给“容量拒绝”开了口，而“没有角色在途时的其他故障”同样会让运行接不上；这一条我核过成立，而且修好它顺带解决了发行终审 M4 里“汇总失败后重出报告”的问题。** 处置：给 CL849 发补充 S1，加性质 4–7，改 B 的定法，加 F4d、F4e 两个演练 [C05]。不采纳的意见都写了理由。

## 1 Codex（CL849 r2 派发审查）

| 意见 | 我的核对 | 处置 |
|---|---|---|
| 两条已关闭 | r2 第 24、34、37 行 [C06] | 同意 |
| SHOULD：钩子要在驱动第一次碰正式日志前装好，原第 51 行的摘要读取在钩子之前 | 驱动第 51 行先算正式日志摘要，第 58 行才装钩子 [C07][C08] | **采纳**，写进 S1 第 3 节 |
| SHOULD：B 的计量细节 | — | 被 S1 改为固定 B 取代 |
| NOTE：真写不进时回执也可能写不下，按实际落盘状态判定 | actual 的写入在捕获之外（truth 769–774）[N01] | 同意，属失败即关闭，不改 |

## 2 Fable（逐条核对）

| # | 意见 | 核对 | 判断 | 处置 |
|---|---|---|---|---|
| 乙5–9 | 没有角色在途时的故障（准备阶段读 133 GB 时读盘出错、CL168 写盘失败、心跳写失败、核验读盘出错、15 次全部完成后汇总失败）都落 failed，failed 不能接续 | truth 439、327–329；988–992 的“无角色证据则重做准备”分支在 failed 之后到不了；230 行把运行号固定为 truth_run_01 [N01] | **成立，价值高。** 真正守住 15 次的是证据检查（321–326、993、1023–1024），不是终态名 [N01] | **采纳为性质 4**；附带解决“汇总失败无法重出报告” |
| 问 3.1 | B 取合成实测的两倍可能偏小，超 B 就白花访问 | 续跑载荷是缩进 JSON、每窗一条记录 [C09]；合成 ID 与浮点位数可能更短【推】 | **成立** | **改为固定 64 MiB**，实测值须小于 B 的五分之一 |
| 问 3.2 | 开访前为本角色写入留余量，比读后破例更干净；NPZ 写不成不可逆 | 688 行对 NPZ 已是“可用减待写”的判法，104 行不减 [N01] | **成立**；NPZ 写不成不使访问失效，负责人 11-23 已裁定 [C10] | **采纳为性质 5**，预留量取实测最大值的 5 倍 |
| 问 2 | 实现上的陷阱：容量拒绝放进子进程、靠错误文本判别、删除证据 | — | **有价值**，属实现约束 | **采纳**，写进性质 1 的补充 |
| 12 | 读后写失败时，773 行用新错误覆盖 751 行的原错误 | 两行都核过 [N01] | 成立，代价小 | **采纳为性质 6** |
| 15 | 服务器断电时，草稿与打开标记的目录项可能丢，已开访的角色会显得没碰过，可能被重开 | `cl286_runtime.py` 36–46 只 fsync 文件 [C11]；原子写入会 fsync 目录 [N01] | 成立；概率很低，但后果是漏记一次访问，修法只是一处 fsync | **采纳为性质 7**，范围放宽到这一个函数 |
| 问 4 缺的情形 | CL168 中途失败后接续（936–952 从未演练）；接续时仍不足；边界值；两目录分别不足；B/C 读后不过线 | 936–952 的归档分支只在接续时走 [N01] | 成立 | **采纳**：F4d、F4e 与单元判例 |
| 问 4 前半 | “演练经预检模式，真值分支走不到” | 演练驱动以真值模式调用控制端，没有 `--preflight` [C12]；F2 的拒绝信息正来自真值分支 [C13] | **不符合我们的实际**：Fable 没见到演练外壳 | 不采纳 |
| 甲1、甲2 | 子进程在写草稿之前死掉或抛错，角色没开访，运行却接不上 | truth 845–847 仍写中断回执；242–247 与 322–326 会拒绝 [N01] | 成立，但没花访问，概率低（认证失败、读名册失败这类多是确定性错误，重跑也会再错） | 暂不改：要动“禁止自动重开”的逻辑，风险大于收益。若发生，负责人裁定 |
| 甲3、甲4 | 草稿写一半；草稿到开访之间被杀，按裁定记为不确定访问 | 合裁定字面；缩短窗口要改 `cl286_roles.py` | 低概率，属裁定本身的代价 | 不改，记为残余 |
| 11 | NPZ 写在 actual 之前，延长了被杀的窗口 | 769–774 [N01] | 窗口只有几秒 | 不改 |
| 13 | 用户配额与 inode 耗尽，可用字节看不出 | — | 属服务器事实 | 放进启动前只读检查（发行程序更新的 M4 清单） |
| 14 | 构造函数开了文件却没设 `self.f` | 外部 `H5Truth` 打开文件后立即设 `self.f`（scoring 61）[C14] | **钻牛角尖**：不会发生 | 不采纳 |
| 5.1 | 附录说预检文件不在正式路径上，不对：桌面检查在它里面 | 控制端 554–559 调用 `desktop_checks` [C15] | 成立，是我附录说明的错；80 GB 线的后果早在 WALK 里 | 改正说明，不另处理 |
| 5.5 | 收益出现 NaN 时，读后序列化失败 | `reduce_draws` 的均值会传播 NaN（analysis 68）[C16]；历史 J_S0 已核为有限（CL822 表格检查无效计数 0）[C17]；全规模演练的载荷都序列化成功 | 概率很低 | 记为 NOTE；另记一条：A 角色基线比对用“差的绝对值大于容差”，遇 NaN 不会报错 |

## 3 封存判断与结果对照（封存摘要 `c0b8bd05…` [C18]）

| 问题 | 封存的数 | 实际 |
|---|---|---|
| 至少一条要处理的新路径 | 0.35 | 发生（没有角色在途时的故障，B 的定法，目录落盘） |
| 可接续停止被用来重开 | 0.15 | 没有（只指出实现陷阱） |
| 有上限的写入合理 | 0.70 | 是，另加修正 |
| 提出预留 | 0.40 | 发生 |
| 补缺的演练情形 | 0.55 | 发生 |

我封存时最看重的是“真写不进时判 failed”；Fable 指出更大的一类是“没有角色在途时的一切故障”，这是我没看到的。

```claims
N01 | nocode | cl286_truth.py（修订 11 候选，摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）所引各行，审查方 15:58-16:05 在设备上打印过；文件名含受保护词，提交检查不允许绑定
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl851_cl286_fable_rev12\fable\r4\RESPONSE_CL851_r4.md | 9b23194373007f5b5733430ce5f4e21d30389454b354897639a96bcc5df3f824
C03 | sha | T5\cl851_cl286_fable_rev12\fable\r4\REPORT_CL851_r4_FABLE.md | 0b7cf27ad0dbe196571f3e1af2faea9aa959697cbda016fbbccba56c9b786631
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\REVIEW_CL849_DISPATCH_r2_checked.md | 6c97e1f01ad1e08f1477257b94d210ea0470f56a1fa11f112370756f034c77c6
C05 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C06 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C07 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 51 | contains "before=sha(formal)"
C08 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 58 | contains "sys.addaudithook(guard)"
C09 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_roles.py | 234 | contains "results[method, ai].append(dict(reduced"
C10 | line | T5\cl536_rulings_0025\RULINGS_2026-11-23_0025_cl286_raw_gains.md | 16 | contains "逐次收益写不成，不使该次访问失效"
C11 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | 42 | contains "os.fsync(stream.fileno())"
C12 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 77 | contains "args=['--freeze-sha'"
C13 | line | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 117 | contains "every attempted role must be completed and reconciled before continuation"
C14 | line | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 61 | contains "self.f = h5py.File(guard_path(h5_path), 'r')"
C15 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 555 | contains "from cl286_preflight import desktop_checks"
C16 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_analysis.py | 68 | contains "math.fsum(g.tolist()) / len(g)"
C17 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\stdout.txt | 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57
C18 | sha | T5\cl851s_cl286_fable_rev12_judgement\JUDGEMENT_CL851_FABLE_REV12.md | c0b8bd05963029269b4eaeef7510391625bf1812a823bde7c77a53dfcd243b67
```
