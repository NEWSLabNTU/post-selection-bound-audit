# CL821 把关记录：CL819 跨家族终审（修订 03 → 修订 09 r1）的逐条判断
Tier 1 - 判断错了的代价是：要么为不存在的风险改动已演练过的字节、重开一轮，要么放过一条真会白花访问的路径；恢复途径是发行批准前负责人复核本表，改动的代码再经一次差异复审。
Action: none
写于 2026-12-01 01:01，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。对象：终审报告 [C02]。我逐条打开报告所引的候选代码行与 N 演练记录，按 research-gatekeeping-discipline 第 1.2 节判断 [N01]。

## 0 结论

六条 MUST 里，**真要改代码的只有 M2**。M3、M4、M6 和 M5 的后半段由启动前检查与 B3 条文解决，不动已演练过的字节。**M1 不成立**：同一条代码路径已在全规模演练里跑过，峰值内存有实测。SHOULD 与 NOTE 里没有需要改代码的。登记计算与 15 次的次序未被改动，这一点与复审一致。补充说明 04 的定义与代码字段对得上（复审第 7 节），可以交负责人签字。

## 1 逐条判断（我的事先判断｜复审意见｜我现在的判断｜理由）

**M1 可选收益收集失败会中止登记计算。** 事先：未单列。复审：MUST。现在：**不采纳，降为 NOTE，不改代码。** 理由：
- 收集只是把已有数组的引用追加进列表 [C03]，没有复制；多占的是本角色全部逐次收益，约 105,760,269 字节（N 的 NPZ 字节数）[C04]。
- 这条路径已在 N 的全规模演练里跑完，A 角色进程峰值常驻内存实测约 438 MB [C05]。
- Linux 上真正的内存不足通常由内核直接杀进程，Python 收不到 `MemoryError`，复审建议的捕获对这种情况无效 [N02]。
- 被否的做法：在追加处包一层捕获。这改的是 N 已演练过的 `search` 字节，防的是一个几百兆进程在一台大内存服务器上的列表扩容失败，收益小于再冻结、再复审的成本。

**M2 已落盘的完成回执会被子进程退出码改判为停止。** 事先：我怀疑过“回执落盘前后的崩溃”（封存判断第 1 条）。复审：MUST。现在：**采纳，而且比复审写的更宽。** 理由（逐行核过）：
- 父进程只要看到子进程退出码非零，就把回执改成 stopped [C08][N07]。这不只在“落盘后、传回前被杀”时发生：子进程已经把完成的回执发回、在退出阶段才出错，同样会被改判。演练用的是合成身份 [C07]，真实 H5 在子进程里打开和关闭的退出路径没有走过 [N03]。
- 改判之后，这一份 stopped 回执会被写进访问日志；接续检查遇到已记录而未完成的角色就拒绝接续；代码注释自己也写了“发布的回执为准，即使子进程退出改了它的状态” [N08]。
- 后果：这一次访问已花掉，整条运行不能接续，剩下的访问只能走偏离。概率低，代价是整个阶段。
- **要的性质：** 子进程已交回、且磁盘上的 `actual.json` 也是同一身份的 completed、载荷摘要核对一致时，非零退出码只作为证据记入回执，不改变 completed；两者任一不是 completed，才判 stopped。**必须失败的情形：** `actual.json` 为 completed 而退出码为 1 时，日志里这一角色的状态必须是 completed，且回执带退出码；`actual.json` 缺失或不是 completed 而退出码为 1 时，必须是 stopped。
- 被否的做法：不改代码、在接续时人工放行。那等于事后由人推翻已公布的访问记录，比改一处判定更难向读者交代。

**M3 正式窗口表的字段到访问后才转数。** 事先：无。复审：MUST。现在：**采纳为启动前的只读检查，不改代码。** 理由：
- 名单读取已在访问前要求窗数、可替换窗数相符，且每窗 scorable 为 True [C10]；打分器对每个可评分窗都写 J_S0_mm [C11]。所以坏值只可能出在已绑定的正式表本身，概率很低。
- 但 A 角色确实在 get 之后才把 J_S0_mm 转成数 [C12]，坏一格就白花一次。
- **做法：** 启动前，执行方在 241 上只读解析三颗种子已绑定的 `windows.csv`，核每窗 J_S0_mm、H_w_mm、L_w、n_occ 可解析且有限，输出原样留证。这些是已发布的正式打分结果，规格允许在代码冻结后解析其正文 [C13]。

**M4 终态 rc=0 但缺最终报告仍返回成功。** 事先：无。复审：MUST，“可能在 15 次之后无法补救”。现在：**降为 SHOULD，用 B3 的结束条件解决，不改代码。** 理由：
- 远端报告由已落盘的标量产物汇总而成，汇总阶段不读标签 [C14]；报告缺失时产物还在 241 上，可以不读标签重新汇总并发布。所以它不会白花访问，复审“不能靠新跑 15 次取得报告”的前提不成立。
- 但它确实会让“完成”与“已发布”脱节。B3 r3 规定：`ENDED.json`（completed）只在本次控制端证据目录里有 `publication.json` 且所记报告摘要与取回的报告相同之后才写；返回 0 却没有它，按停止处理 [N09]。

**M5 信号判定与开访之间有空档。** 事先：B3 有漏洞的概率 0.30（封存判断第 5 条）。复审：MUST。现在：**部分采纳。** 理由：
- 空档的一半是我 r2 的措辞造成的。r2 写“信号存在期间这类访问不得开始”，但 B3 要保护的是日志文件，不是开发集文件：两个进程只读同一个 H5 互不影响 [N04]。真正要的是：信号存在期间不写开访前条目；条目写不成的访问不得开始；信号出现前已写好开访前条目的访问可以照常开访，其读后条目排队。改写后，“已准入、尚未打开 H5”不再是问题。
- 另一半成立：其他线的写日志动作若与 CL286 第一次碰日志重叠，会出问题。已有的 120 秒等待与相隔 60 秒的两次读数针对的正是这个 [C15]。
- 复审还指出一个我没写进理由的后果（已核）：CL286 遇到同一回执需要幂等重追加时，会核对自己那一段与原字节逐字相等 [C16]；若别的线在它之后插入不编号的文字，这一段就不再相等，控制端会报错。这说明运行期间排队是必要的，规则本身不变。

**M6 残缺的 `ENDED.json` 仍会被当作结束。** 复审：MUST。现在：**采纳，改条文。** 结束文件改为先写临时文件、fsync 后原子改名，存在即完整；读不出或字段不全的结束文件按“仍在运行”处理。terminated 的结束文件另须裁定写明：远端进程已不在，本线待追加记录目录已空 [C17]。

**S1 生产命令没有显式设 ionice。** 现在：**不改代码。** 命令已设 nice 19 [C18]；按 Linux 内核规则，未显式设 I/O 类时，I/O 优先级由 nice 推出，nice 19 对应 best-effort 级 7 [N05]。启动时由执行方只读记录实际 I/O 类与级别；不符再议。

**S2 预检 i 的超时类别认错。** 只影响无标签预检的分类，预检可以重跑；不消耗访问。NOTE。

**S3 构建中断后的半截冻结无处置；S4 核对器依赖 assert。** 工程问题，按负责人“工程问题等于 0 进度”的规则交执行方在约束内处理。S4 在发行程序里加一句：运行构建与核对时不用 `-O`，`PYTHONOPTIMIZE` 未设置。S3 由执行方在失败时换新目录重建，不读标签。

**S5 排队没有上限。** 采纳为一句责任条文：RUNNING 在场而 CL286 未在运行时，由本会话在每次把关时核对，并请负责人裁定 terminated；不按文件年龄自动释放。

**S6 NPZ 改名后目录未 fsync。** 后果是可选产物在掉电后可能缺失；补充说明 04 第 2 节已规定缺件只报有文件的种子、不使访问失效。NOTE，不改。

**孤儿改动 O1（= M4）与 module_identity。** 前者见 M4；后者复审自己判 NOTE，同意。

**第 7 节补充说明 04。** 字段、次序、q 的含义与 D3 的列都对得上；D5 要用全部 2,915 窗里的原始窗号 w 重建角度，不能用 NPZ 里正 L 窗的行序——这一条有价值，交分析实现时照办，不改登记文字。

## 2 与封存判断的对照（设备上 `1189e599…` 那份）

| 事先概率 | 结果 |
|---|---|
| 至少一条会白花访问的 MUST：0.35 | 发生（M2；M3 也会，但概率很低） |
| 发行路径不一致：0.45 | 没有发生（复审核了构建、核对、安装路径，彼此吻合） |
| 至少一处孤儿改动：0.25 | 发生（O1） |
| 补充说明 04 与代码对不上：0.15 | 没有发生 |
| B3 时序被指出漏洞：0.30 | 发生（M5、M6） |
| 要求改登记计算：0.05 | 没有发生 |

[C19]

## 3 下一步

1. **M2 的代码修改**要改字节，属于访问记录的处置语义。我的决定是改：按上面的性质与必须失败的情形，派给 CL286 执行方做修订 10，范围是 `child_role` 的这一判定及其测试，改后再针对这处差异做一次跨家族复审 [N06]。负责人同意后我写派发 [N06]。
2. B3 补充出 r3：M4 的结束条件、M5 的改写、M6 的原子发布与 terminated 条件、S4、S5。
3. M3 与 S1 的启动前只读检查，写进发行批准前的 WALK/EVIDENCE 增量。
4. 补充说明 04 冻结候选稿 [C20] 可以交负责人签字。

```claims
N01 | nocode | 工作方式说明
N02 | nocode | 审查方对 Linux 内存不足行为的一般判断，未在 241 上实测
N03 | nocode | 由 WALK 与演练记录推出：N 的子进程装的是合成身份，真实 H5 未在子进程中打开
N04 | nocode | 审查方的判断：B3 的保护对象是日志文件
N05 | nocode | 审查方对 Linux I/O 优先级推导规则的引述，未在 241 上实测，交执行方启动时只读记录
N06 | nocode | 审查方的决定，待负责人同意
N09 | nocode | B3 r3 的条文要求，不是对现有代码的断言
N07 | nocode | 审查方本轮读了候选 cl286_truth.py 第 779–796 行（child_role），路径含受保护词，提交检查不允许绑定
N08 | nocode | 审查方本轮读了候选 cl286_truth.py 第 318–339 行与第 359 行，同上不能绑定
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl819_cl286_rev09_final_review\REVIEW_CL819_REV09_FINAL_DIFF.md | 17dd020b1c79957c283d1d73e9f9e3cb868cfce00a47f182b781a43e85f1a6b7
C03 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_roles.py | 231 | contains "raw['chunks'].append(gains)"
C04 | line | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\REPORT_CL286_N_FINAL_r1.md | 21 | contains "NPZ 105760269 bytes"
C05 | output | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\NATIVE_RESULT.json | regex "process_ru_maxrss_bytes": 437760000 | exactly 1
C07 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 162 | contains "synthetic_identity"
C08 | output | T5\cl819_cl286_rev09_final_review\records\decision_evidence.txt | regex receipt\.update\(status='stopped', child_exitcode= | exactly 1
C10 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_roles.py | 58 | contains "if any(r['scorable'] != 'True' for r in windows.values()):"
C11 | line | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 126 | contains "'J_S0_mm': J0"
C12 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_roles.py | 227 | contains "float(w['J_S0_mm'])"
C13 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 13 | contains "冻结记录签署后才验这些文件并解析评分 CSV 正文"
C14 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "跨种子包装和最终重抽只读已保存的结果"
C15 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r2.md | b857738091e92c4d55177e32fb5922778530ca19b4a3bd6c2e55bd2d947a954c
C16 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 75 | contains "section != receipt_entry(previous[:begin], int(match[1]), receipt, times[0])"
C17 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 128 | contains "allowed = Path(__file__).resolve().parent.parent / 'access_log_pending'"
C18 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 31 | contains "nice 19"
C19 | sha | T5\cl819s_rev09_review_judgement\JUDGEMENT_CL819_REV09_FINAL_REVIEW.md | 1189e5994499dfc6b13b3414f0a0d958c9a0706eb0d7a74fe288be80908235ba
C20 | sha | T5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
```
