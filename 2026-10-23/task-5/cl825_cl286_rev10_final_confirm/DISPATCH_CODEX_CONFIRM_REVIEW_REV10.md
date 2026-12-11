# CL825 派发：CL286 修订 10 的跨家族终审确认（修订 10 差异与其证据、B3 补充 r3、开访前表格检查、CL821 对上一轮意见的处置）[C02]
Tier 1 - 如果确认复审漏看，代价是有缺陷的访问记录处置进入发行冻结，在正式访问里白花访问次数；恢复途径是发行批准前审查方逐条把关，冻结与访问前还有正式预检。本派发只读，不改任何文件，不连服务器。
Action: read-only
写于 2026-12-01 09:47，审查会话“CL286读真值审查”（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl819_cl286_rev09_final_review\REVIEW_CL819_REV09_FINAL_DIFF.md` 的 Codex 会话（会话名“CL286修订09终审”）[C03]；那个会话不在了，就由负责人新开 Codex 会话，会话名“CL286修订10终审确认”。你是 GPT 一侧，用来查 Claude 一侧看不到的问题 [N01]。别的会话收到本文件：不执行，回复负责人即可。

**发送条件：** 负责人发送本文件，即批准下面的只读复审；不批准任何构建、冻结、安装、预检或访问 [N02]。

**子代理：** 可以用。代理的结论不直接用；每条进入复审意见的论断，要由你保存的脚本或你自己打印的原文行重新得出；交付附代理工具调用的范围记录 [N03]。

## 1 这项工作支撑的论文内容

与上一轮相同：噪声对照登记第 5 节的判读句，要靠 15 次开发集访问一次走完 [C04]，并且每次访问的记录与实际一致。上一轮（CL819）你提出六条 MUST；审查方的逐条处置见 CL821 [C02]。负责人同意了全部处置，并要求改好后再送一次终审 [N04]。这一轮不重审修订 09 已审过的差异，只审下面四样。

## 2 复审对象（第 0 步用脚本核对摘要，不符就停）

**A. 修订 10 的代码差异与证据。**
- 候选目录 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision10_candidate\amendment04\`，清单 [C05]；基线是修订 09 r1 的 `amendment04_revision09_candidate_r1\amendment04\`。请自己逐文件比摘要，确认只有 `cl286_truth.py` 不同，另外新增测试 `tests\test_child_exit_revision10.py` [C06] [N05]。
- 改动的派发与补充：CL822 [C07]，S1 [C08]，S2 [C09]，S3 [C10]。性质 1–3 与必须失败的情形在 CL822 第 2 节。
- 证据：
  - 父进程单元测试的计划回执与输出 [C11][C12]；
  - 本机回归汇总 [C13]；
  - 241 情形一的结果 [C14]；
  - 首次停止的处置记录 [C15] 与报告 r2 [C16]；
  - S3 短根重跑的报告 [C17] 和 F2a/F2b、F2c 两份核对结果 [C18][C19]。
- **你可以打开文件名含 truth 的两份代码文件**：修订 09 r1 与修订 10 两棵树里的 `cl286_truth.py`。也可以打开上面证据所在的四个目录（`amendment04_revision10_candidate\`、`amendment04_revision10_cl822_checks\`、`amendment04_revision10_cl822_small\`、`s3cl822\`）及其子目录，其中名为 `truth_run_01` 等的子目录是合成演练的输出，不是开发集数据 [N05]。

**B. B3 补充 r3** `D:\Codex\2026-10-23\task-5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r3.md` [C20]，全文；它挂在发行程序草稿 [C21] 之下。

**C. 开访前的只读表格检查（CL822 第 B 部分）**：计划回执 [C22]、检查脚本 [C23]、逐项原始输出 [C24]。

**D. CL821 对上一轮意见的处置** [C02]，与你上一轮的报告 [C03] 对照。

## 3 管辖文本

上一轮派发第 3 节列出的全部管辖文本照旧适用 [C25]；本轮新增 CL821 [C02]、CL822 及其 S1–S3 [C07][C08][C09][C10]。补充说明 04 冻结候选稿 [C26] 只作参照，本轮不审。读不到就停下问，不要检索。

## 4 要回答的问题（逐条作答；每条意见给文件:行）

1. **修订 10 的判定。** `child_role` 的新判定是否恰好实现 CL822 的性质 1–3 [C07]。具体两点：
   - 有没有一种情形，会把一份不该保留的回执保持为 completed；或者把一份子进程确已完成、内容一致的回执判为 stopped，从而白花一次访问。
   - 判定里用到的身份字段与摘要比较，是否与子进程写 `actual.json`、父进程写日志所用的序列化一致。
2. **证据能否证明性质。** 对每条性质，现有检查在性质不成立时能否失败、在性质成立时能否通过。特别请看 F2b：远端拒绝接续时走的是哪一个分支，这个分支是否足以说明“已记为 stopped 的访问不会被重开”；其他分支在同一情形下是否也会拒绝。
3. **修订 10 有没有让旧演练的证据失效。** 修订 09 的全规模演练（N）用的是修订 09 字节；修订 10 只改了 `child_role` 这一处 [N05]，N 的哪些结论可以照旧沿用，哪些不能。
4. **B3 r3。** 是否解决了你上一轮的 M4、M5、M6 与 S4、S5；还有没有会让 CL286 运行期间别的程序写开发集访问日志、或让其他线无限期排队而无出口的情形。
5. **表格检查。** 第 C 项的检查是否足以消除你上一轮 M3 所说的风险（A 角色在 get 之后才把字段转成数）；有没有被转换却没被检查的字段。
6. **CL821 的处置。** 对你上一轮每条 MUST、SHOULD、NOTE，审查方的处置与理由是否站得住。特别是两条：
   - M1 被驳回：理由是 N 演练同一路径的峰值内存实测，以及内核内存不足时直接杀进程、Python 收不到异常；
   - M4 被降为 SHOULD：理由是报告缺失时可以不读标签重新汇总。
   不同意的，写出哪一步不成立、依据哪一行。
7. **缺的事实。** 列出你作答时缺、但本派发没给的事实或文件。

最后给一个总判断：CONFIRM（没有新的 MUST），或 REVISE（列出 MUST）。

## 5 范围与禁止（科学约束与只读）

- 只读第 2 节点名的路径与上一轮派发点名的路径。不连接任何服务器。不运行候选代码的生产入口；为核对可以在临时目录里用你自己保存的脚本做语法树比较、摘要计算、文本检索，也可以在临时目录里跑候选自带的单元测试。
- 受保护路径一律不打开：开发集访问日志 `cl149_seed2_usability_gate\` 下的日志文件；路径含 sealed、封存、真值、DEV_TRUTH、confirmation 的；以 `_s` 结尾或含 judgement 的顶层目录。第 2 节 A 点名的代码文件与合成演练目录除外 [N05]。
- 不改任何文件；不写派发、补丁或修正版。意见只写在交付文件里。
- 停下来问的情形：管辖文本互相矛盾；一处代码的含义读不懂；需要点名之外的文件。不要猜，不要检索。

## 6 交付

在 `D:\Codex\2026-10-23\task-5\cl825_cl286_rev10_final_confirm\` 下新建：

1. `REVIEW_CL825_REV10_CONFIRM.md`：逐条意见，每条写严重程度（MUST：不改就可能白花访问、改动登记计算或使访问记录不全；SHOULD；NOTE）、文件:行、触发的具体情形、是否消耗访问；第 4 节七个问题逐一作答；总判断。
2. 第 0 步的摘要核对输出、你保存的脚本与它们的原始输出、工具调用范围记录。

交付后停下。

## 7 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C27] 中 `---` 以下全文，按其适用。

```claims
N01 | nocode | 跨家族复审的分工，依负责人 11-06 与 11-21 的要求
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 负责人 12-01 01:04 的原话在对话里：同意 CL821 全部处置，并建议修改好后再送一次终审
N05 | nocode | 本派发对复审方的读取范围规定；两棵树的 cl286_truth.py 与含 truth_run_01 的合成目录因路径含受保护词，提交检查不允许绑定。审查方 01:48 在设备上逐文件比过摘要：只有 cl286_truth.py 不同（修订 10 的摘要 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb），另新增一个测试文件
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl821_cl286_gate_cl819_review\GATE_CL821_CL819_REVIEW.md | 28711e9355b7d9a1b9b6062ef0d6cff0e8713b6ee909517982834fba604884bc
C03 | sha | T5\cl819_cl286_rev09_final_review\REVIEW_CL819_REV09_FINAL_DIFF.md | 17dd020b1c79957c283d1d73e9f9e3cb868cfce00a47f182b781a43e85f1a6b7
C04 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\CANDIDATE_SHA256SUMS.txt | df711d0eac84a1cb6965a6c0c8d5db5927dbfa3bef73d4b6e2c55c56f9b294b6
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\amendment04\tests\test_child_exit_revision10.py | 000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794
C07 | sha | T5\cl822_cl286_revision10_child_exit\DISPATCH_CL286_REVISION_10_CHILD_EXIT.md | 48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b
C08 | sha | T5\cl822_cl286_revision10_child_exit\s1\SUPPLEMENT_CL822_S1_TEST_DEPENDENCIES.md | 8a59e6cc4263daa64586112f5088d8940317df7615e877f4b221e546a291ad27
C09 | sha | T5\cl822_cl286_revision10_child_exit\s2\SUPPLEMENT_CL822_S2_READ_SCOPE_BY_PROPERTY.md | 78d5e9449698aa5dce51f653c86c9dbdc013113377f6535059c1fb2b6acfe783
C10 | sha | T5\cl822_cl286_revision10_child_exit\s3\SUPPLEMENT_CL822_S3_F2_RERUN_SHORT_ROOT.md | 454315f1e616484926f337f8aa3ea50d489d29c95dc52b9a824bb456177621f5
C11 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\UNIT_PLAN_RECEIPT.txt | f4778221bb08340b63af52d164a2233bf558c0a55646d2e208e0d9513be35f31
C12 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\unit_stdout.txt | 0536ba39dbc11a5dd29f1d152318b3f798887d6551ea53484430f52ad255b889
C13 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_checks\records\REGRESSION_SUMMARY.json | d0f1540ba5e836e7272fb03e28512b495ef8cf2721d0f845ffec265ceeacde30
C14 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_small\local_F1\records\NATIVE_RESULT.json | e16468afb7dd2354999193aaa257fc7da82e1e744d2d5da6529f7899ea789ba7
C15 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_small\records\FIRST_DISPOSITION.json | 4a5c3fc255b79f6417f2df0fe9fc4e6f5a54065839ed40b72ae5b4c5e30b178e
C16 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_candidate\REPORT_CL822_REVISION10_FIRST_STOP_r2.md | 0d63fc8f945c853f9d6c3575740cbf2e7f010f479d5d78076d58fe60bcb7ba67
C17 | sha | T5\cl286_noise_controls_execution\s3cl822\REPORT_CL822_S3_F2.md | 41f7e14933bdd83670713f829a06cf38171f3c41ffea0e9a41f499ae9e5edf94
C18 | sha | T5\cl286_noise_controls_execution\s3cl822\run_records\F2ab_verified.json | f2cc5e4dd1b81d9d69b4b162f7a743a0922af4c0f8dc02c13a9b28295d14c82c
C19 | sha | T5\cl286_noise_controls_execution\s3cl822\run_records\F2c_verified.json | d71b436401205270812054c5e1ce2325d768edddc7b3b0f8489952b19caaf26f
C20 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r3.md | 8a41345363333a9af3adf72b848b8b3cbdeb8155941f392f60636ac60e386ee8
C21 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C22 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\plan_receipt.txt | f549a8ebfaa87a7642309fed6d4b523ec87d4f7dc891efcb1e699db43710d216
C23 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\check_tables.py | 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64
C24 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\stdout.txt | 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57
C25 | sha | T5\cl819_cl286_rev09_final_review\DISPATCH_CODEX_FINAL_DIFF_REVIEW_REV09_r2.md | 57fbfecbfc33ca82ae60968a8f53a19451786209e1f4007913162ca2df4ea3a7
C26 | sha | T5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
C27 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
