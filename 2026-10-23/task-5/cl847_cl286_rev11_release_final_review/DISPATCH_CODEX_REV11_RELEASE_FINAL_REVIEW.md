# CL847 派发：CL286 修订 11 发行前的跨家族终审（WALK、EVIDENCE、发行草稿修订 11 及其最终差异）
Tier 3 - 如果终审漏看，代价是有缺陷的发行程序或代码进入冻结，正式访问中花掉 15 次授权访问里的若干次而结果不能用；恢复途径是终审之后审查方逐条把关，发行批准、冻结、安装、预检与访问还要负责人逐项另行决定。本派发只读，不改任何文件，不连服务器。
Action: read-only
写于 2026-12-01 14:56，审查会话“CL286读真值审查”（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 负责人新开 Codex 会话，会话名“CL286修订11发行终审”。你是 GPT 一侧 [N01]。别的会话收到本文件：不执行，回复负责人即可。

**发送条件：** 负责人发送本文件，即批准下面的只读复审；不批准任何构建、冻结、安装、预检或访问 [N02]。

**子代理：** 可以用。代理的结论由你保存的脚本或你自己打印的原文行重新得出后才能进入复审意见；交付附代理工具调用的范围记录 [N03]。

## 1 这项工作支撑的论文内容

登记的 15 次开发集访问要一次走完，中断后能接续，每次访问的记录与实际一致 [C02]。发行链的次序是：终审 → 负责人批准发行 → 构建、核对、冻结 → 安装到本机与 241 → 不读标签的正式预检 → 启动前各项读数 → 负责人另行决定正式访问。本轮终审是发行批准之前的最后一次跨家族审查。

前几轮你已经审过修订 09、10、11 的代码差异与 B3 r5 [C03][C04]；本轮不重审那些差异本身，审的是：真实流程从发行批准走到第 15 次访问之后，有没有我漏掉的一步。

## 2 复审对象（第 0 步用脚本核对摘要，不符就停）

**A. 审查方的走查与证据清单（本轮主要对象）。**
- `D:\Codex\2026-10-23\task-5\cl845_cl286_rev11_release_prelaunch\WALK_CL286_REV11_RELEASE_20261201.md` [C05]
- `D:\Codex\2026-10-23\task-5\cl845_cl286_rev11_release_prelaunch\EVIDENCE_CL286_REV11_RELEASE_20261201.md` [C06]
- 它们补充的旧文件：真值阶段走查与证据 v2 [C07][C08]；N 演练走查、证据与 r2c 增补 [C09][C10][C11]。

**B. 发行草稿修订 11 及其最终差异。**
- 草稿 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md` [C12]；它取代的修订 09 r1 草稿 [C13]；两者全文差异 [C14]；执行方的草稿报告 [C15]。
- 源码快照 [C16]；发行成员清单 20 项 [C17]；修订 11 相对修订 10 的代码差异 [C18]。
- B3 r5 [C19]。

**C. 草稿绑定的脚本（全文读）。**
- 构建器与独立核对器 [C20][C21]；
- P8 启动留存驱动与查询 [C22][C23]；
- CL822 第 B 部分表格检查的函数文件、当时实际发送的可执行文件、计划与存档输出 [C24][C25][C26][C27]。

**D. 生产代码（修订 11 候选，全文可读）。** `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\` 下：`cl286_controller.py` [C28]、`cl286_preflight.py` [C29]、`cl286_runtime.py` [C30]、`config.json` [C31]、`cl286_truth.py`（摘要见 N04）、`cl286_roles.py`、`cl286_analysis.py`、`vendor\`。外部计分模块的本机副本 `scoring.py` [C32]。**你可以打开文件名含 truth 的这个代码文件** [N04]。

## 3 管辖文本

前几轮派发列出的管辖文本照旧适用 [C03][C04]；本轮新增：B3 r5 [C19]、上一轮的把关记录与你的确认 [C33][C34]、讨论材料 [C35]。读不到就停下问，不要检索。

## 4 要回答的问题（逐条作答；每条意见给文件:行）

1. **漏步。** 按 WALK 第 2 节的真实顺序，从写发行批准文件到 B3 的 ENDED，逐步核对：进程、留给下一步的状态、失败点、失败后果、演练归属。找出漏掉的步、写错的步、把演练归错的步。特别请看：R5 远端安装需要哪些步骤才能与本机安装同样可恢复；L6 生产分支与 L9 生产根的写入；子进程以 `cl286_truth.py` 为主模块 spawn 时的导入与认证。
2. **证据。** 草稿第 1–184、555–600 行与 B3 r5 第 1–5a 节里的每个“核对、记录、相同、确认”，EVIDENCE 是否都有一行、写者是否写对。
3. **F1（状态机）。** 是否成立：开访之前因容量线被拒，或读后续跑文件因容量线写不成，整个运行以 failed 结束且不能接续。我的决定是出修订 12，只写两条性质（见 WALK 第 3 节）。请判断：两条性质是否足够、是否过度；若你认为不改代码、只加启动余量即可，请给出余量的推导与依据（这是阈值，按负责人的要求要问你）。
4. **F2（日志外来字节）。** 是否成立：任一 CL286 条目之后出现别人的字节，此后每次轮询与 attach 都在同一处失败。B3 r5 的条文是否足以挡住；“终止之后实际上不能再接续”的推论是否成立。
5. **F3、F4、F5 的决定**（构建中断后的重建路径、正式预检期间的日志、B3 适用范围的措辞）是否站得住；不同意的，给出替代做法。
6. **草稿与代码是否一致。** 草稿里的构建、核对、安装后核对、四种模式的命令，路径、参数、成员集合、钉住的摘要，是否与构建器、核对器、控制端、快照与成员清单一致；全文差异里除路径与身份外有没有别的改动。
7. **审查方补充（WALK 定稿之后发现）。** 草稿第 100 行要求启动前复跑 CL822 第 B 部分表格检查，只绑了函数文件 [C24]；该文件只有函数定义，没有调用入口；当时实际发送的是同目录下带参数调用的可执行文件 [C25]。我的决定：启动派发绑可执行文件与计划，比较对象仍是存档输出 [C27]。请判断是否还缺什么。
8. **缺的事实。** 列出你作答时缺、但本派发没给的事实或文件。

最后给一个总判断：CONFIRM（没有新的 MUST），或 REVISE（列出 MUST）。

## 5 范围与禁止（科学约束与只读）

- 只读第 2 节点名的路径与前几轮派发点名的路径。不连接任何服务器。不运行候选代码的生产入口、构建器、核对器或 P8 驱动；为核对可以在临时目录里用你自己保存的脚本做语法树比较、摘要计算、文本检索。
- 受保护路径一律不打开：开发集访问日志 `cl149_seed2_usability_gate\` 下的日志文件；路径含 sealed、封存、真值、DEV_TRUTH、confirmation 的；以 `_s` 结尾或含 judgement 的顶层目录。第 2 节 D 点名的代码文件除外 [N04]。
- 不改任何文件；不写派发、补丁或修正版。意见只写在交付文件里。
- 停下来问的情形：管辖文本互相矛盾；一处代码的含义读不懂；需要点名之外的文件。不要猜，不要检索。

## 6 交付

在 `D:\Codex\2026-10-23\task-5\cl847_cl286_rev11_release_final_review\` 下新建：

1. `REVIEW_CL847_REV11_RELEASE.md`：逐条意见，每条写严重程度（MUST：不改就可能白花访问、改动登记计算或使访问记录不全；SHOULD；NOTE）、文件:行、触发的具体情形、是否消耗访问；第 4 节八个问题逐一作答；总判断。
2. 第 0 步的摘要核对输出、你保存的脚本与它们的原始输出、工具调用范围记录。

交付后停下。

## 7 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C36] 中 `---` 以下全文，按其适用。

```access
READ   | pc | T5\cl845_cl286_rev11_release_prelaunch
READ   | pc | T5\cl531_cl286_full_read
READ   | pc | T5\cl577_cl286_n_prelaunch
READ   | pc | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md
READ   | pc | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables
READ   | pc | T5\cl817_cl286_release_b3_p6
READ   | pc | T5\cl837_cl286_gate_cl835_review
READ   | pc | T5\cl838_cl286_rebuttal_b3r5
READ   | pc | T5\cl811_cl286_access_discussion
READ   | pc | T5\cl162_policy_pipeline_code\code\inputs\cl131
READ   | pc | T5\cl635_skills_release_active
WRITE  | pc | T5\cl847_cl286_rev11_release_final_review
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl846s_cl286_rev11_release_judgement
FORBID | pc | T5\cl835s_cl286_rev11_confirm_judgement
FORBID | pc | T5\cl825s_cl286_rev10_confirm_judgement
```

```claims
N01 | nocode | 跨家族复审的分工，依负责人 11-06 与 11-21 的要求
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 修订 11 候选 cl286_truth.py 的摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed，审查方 14:30 在设备上重算；文件名含受保护词，提交检查不允许绑定；它是代码，不是数据
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C03 | sha | T5\cl835_cl286_rev11_final_confirm\DISPATCH_CODEX_CONFIRM_REVIEW_REV11.md | 57708ec25fcd208710027a692f50fcff90bb964828a4a5ac20efe431ac98a33f
C04 | sha | T5\cl838_cl286_rebuttal_b3r5\DISPATCH_CODEX_REBUTTAL_AND_B3R5_CL835_r2.md | 5bb8313584db9d190237c5fdfc186df681357dfef141e084e6b7e556f9df8472
C05 | sha | T5\cl845_cl286_rev11_release_prelaunch\WALK_CL286_REV11_RELEASE_20261201.md | d5d9adc0549a917853299e9e00eebd936dbb5744f916258109095e1dcdc85b8b
C06 | sha | T5\cl845_cl286_rev11_release_prelaunch\EVIDENCE_CL286_REV11_RELEASE_20261201.md | f7d03d35c968f8195ab529912ae31379cbff76e7c09a89504082c71012442ec1
C07 | sha | T5\cl531_cl286_full_read\WALK_CL286_20261122_v2.md | 3dc22b5d3271ae818b3c0d1ccafaf60f4a68704229401dcba440ec347f165acb
C08 | sha | T5\cl531_cl286_full_read\EVIDENCE_CL286_20261122_v2.md | 8d37c392a3944b0b8868d3c8611a0b5168137b20e61dd7b1cb807dd04f4a1444
C09 | sha | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839
C10 | sha | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0
C11 | sha | T5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md | 60831ee12ee1feac583cda9a4164bec8c5e00f3e53a6cd115342430fee10620b
C12 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7a8902c83176f74eee95d62dd883c6be8f1a4cc6e47e3c81fe91894fb8f4ac1d
C13 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C14 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\DRAFT_R11_FULL.diff | 4f1cac2ae5d984cb0d2b0a93848e86f82a04a1f834f2eab55bee83f018688d45
C15 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\REPORT_CL842_REV11_DRAFT.md | 3237f4508a3bb8dc71903f89036ea1e16ccec3826fcc87de0f43fda9a5abf2eb
C16 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json | e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3
C17 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_RELEASE.txt | 4760d371545b8abac2b1e0a190d57a483a755d6956d2758d5ddf778e7794978e
C18 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_F3.diff | 92f906e2adf97ffe9a6dc9f9b5e3550426ddb1dc1ec85c149d761bf607bd667d
C19 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C20 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4
C21 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4
C22 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_driver.py | 235b396e2d62ad6e8676fc79205e1d656cac52ef7c48bbcb4af863e96353e854
C23 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_query.py | 33e29ac7d28c22c251c0819f3d9653462831ca80633c937cd42a924fc74de49f
C24 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\check_tables.py | 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64
C25 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\request.py | d04bde26f669113b99db0f30aa906198552885dd70a160cc88cb9c127ba2ba39
C26 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\plan.json | 6a2c9ef9b392de6df8f15b602cb357f3deafc65b00233111b97de1b981e259ca
C27 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\stdout.txt | 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57
C28 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af
C29 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85
C30 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f
C31 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03
C32 | sha | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C33 | sha | T5\cl837_cl286_gate_cl835_review\GATE_CL837_CL835_REVIEW.md | e24c1a4265bfd12e51e5cc669a8bf3f3b875964ce958861531bdb8e01dea3de0
C34 | sha | T5\cl838_cl286_rebuttal_b3r5\REVIEW_CL838.md | 4a12cfc821b4cd9048fc4252cb73acd03a56853e2d64a6e9378cf49d5d13a547
C35 | sha | T5\cl811_cl286_access_discussion\DISCUSSION_CL286_FORMAL_ACCESS_20261130_r2.md | 026f670bb6dce0045c58b01c50b29a8c81aa21526ea4f4e8e5d00eb9d6686529
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
