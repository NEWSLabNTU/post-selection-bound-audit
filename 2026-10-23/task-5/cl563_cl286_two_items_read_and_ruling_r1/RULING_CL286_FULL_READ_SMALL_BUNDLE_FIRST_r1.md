# CL563 裁定：CL286，全部读完后的验收；打包更正；F1、F2 小夹具先行；N 不启动

写前读钟：2026-11-23 11:16（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL560_P7_SOURCE_COMPARISON_AND_P14_DRAFT_STOP.md`（`870a782029b0cb1ca6bdae4b3caa45cef2a88d07b1908e2aa701ccb82aff8aad`）的会话。
接续：`D:\Codex\2026-10-23\task-5\cl560_cl286_p7_retry_p14_scope\RULING_CL286_P7_RETRY_AND_P14_SCOPE.md`（`ab6081b8794cefb296f15060612df4044ac0f5c88ad9b2d6abfaa2bd5fc67fcf`）。那份文件不改。
取代：`D:\Codex\2026-10-23\task-5\cl562_cl286_full_read_small_bundle\RULING_CL286_FULL_READ_SMALL_BUNDLE_FIRST.md`（`5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f`）。与它相比只改三处：第 0 节加第 3 条，第 4 节去掉第二个查询，第 5 节关于训练监视的一条。你若已经收到并开始执行 CL562：第 2、3 节一字未改，照做不受影响；第 4 节第二个查询不必做，做了也无妨。
作废：`D:\Codex\2026-10-23\task-5\cl561_cl286_p14_packaging_small_fixture\RULING_CL286_P14_PACKAGING_AND_SMALL_FIXTURE.md` 从未发出，不使用。

发送本文件即批准第 2、3、4 节。本文件不批准全规模序列 N、发行、冻结、正式预检或真值阶段；任何真实 H5 的打开都不在批准之内。
子代理与工作流可以用：代理的结论不直接采用，进入交付的每一点由存档脚本重新得出并印出观察值与预期值；交付里附代理工具调用的范围记录；代理同样受核对纪律第 13 条和服务器安全约束。
这项工作支撑的论文内容：开发集上三种噪声对照（N1、N1b、N2）的结果，以及为扰动一侧“候选数—收益”曲线留存的逐次收益。

## 0 审查方错误

1. 未发出的 CL561 第 1 节写“候选根取 `amendment04_revision09_candidate_r1`”。这是错的。我当时只读了 `package_p14_draft.py` 第 18–19 行。读完全文后：第 20 行把候选根下的文件复制成载荷的 `candidate\`，第 21 行取 `candidate\config.json`，`p14_prepare_remote.py` 第 5、108–112 行把 `candidate` 当作代码包目录。所以候选根就应当是 `…\amendment04_revision09_candidate_r1\amendment04`，错的是个数：该目录下是 16 个文件，18 是整个候选（16 个加 `amendment04_authority\` 下 2 个）的个数。
2. CL560 发出时我没有读你上一轮的原始输出就写了“保留待验收”。现在读完了，见第 1 节。
3. CL562 第 4 节让你去 241 查训练进程 588710 是否还在，第 5 节说训练 30 分钟规则在真值阶段怎么办要另行裁定。两处都是我没有先读自己的派发与记录就写的。读完之后：这条规则从修订 02 起就只是预检 h 项彩排的保护（`D:\Codex\2026-10-23\task-5\cl351_cl286_amendment02\PROMPT_CL286_AMENDMENT_02_DISPATCH.md`，`7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43`，第 104 行；修订 04 派发 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04_authority\PROMPT_CL286_AMENDMENT_04_DISPATCH.md`，`25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798`，第 45、88 行），对象是第三颗种子的那一次训练，代码照此实现，没有缺口；那次训练已于 2026-11-20 10:45:36 结束，进程 588710 在 11:48 的只读轮询里已不在（`D:\Codex\2026-10-23\task-5\cl401_gate_v0_5_drafts_and_cl286_resolution\PROMPT_CL286_AMENDMENT_04_REVISION_02.md`，`2902a0d5a53221b152ac141a37547820012aaf76e6d0f0a40b1e1febb5e50c68`，第 43 行）。所以不需要你查，也没有待裁定的事。

## 1 验收：我读了什么，结论是什么

| 项 | 我读的文件 | 我自己的核对 | 结论 |
|---|---|---|---|
| P2 | `amendment04_revision09_cl558_retry\records\P2_R1_RESULT.json`、`p2_r1_collect_raw.stdout.txt`、本机 `p2c558_01` 的日志副本与报告 | 15 个角色全部 completed、开关各 1；启动顺序与 15 个角色一致；父进程 15 次启动前的 sys.path 摘要只有一个值；6 次事务；日志副本 = 正式日志原字节 + 第 47–61 条；发布标记 1 处；远端 6 份核心文件摘要 = 本机修订 08 候选 | 接受 |
| P3 | `P3_RESULT.json`、`p3_collect_raw.stdout.txt`、本机 `p3c540_01` | 89 条断言全为真；两代进程分别启动 5 个与 10 个角色；终态 generation=2；日志 47–61 | 接受 |
| P5 | `p5_raw.stdout.txt`、`p5_raw.stderr.txt` | 异常前后 sys.path 13 项相同；5 份回执、无 B2；终态 failed 是预定结果 | 接受 |
| P6 | `p6_raw.stdout.txt` | 27 行计数与报告的表逐行相同 | 接受 |
| P7 | `amendment04_revision09_cl560\records\P7_RESULT.json`、`P7_TIMING.json`、`p7_remote_case.diff`、`p7_guard_overlay.py`、`p7_remote_case_cl560.py`、`run_p7_cl560.py`、`prepare_p7.py` | 64 项全为真，两次 rc=0。P7 导入的是 `cl558_p2_01\amendment04` 下的修订 08 `cl286_truth.py`（结果里的 `production_truth_sha256` 是 `c3f83f21…`）。我把 `p7_production_tail.py` 的 13 条语句与两版源码按语法树比较：修订 08 第 967–1002 行、09 r1 第 1046–1081 行都与之相同 | 接受；适用于 09 r1 的汇总尾段。回执里带 `raw_gains` 字段时的报告渲染 P7 没有走到，由第 3 节的小序列覆盖 |
| P9、P12 | `amendment04_revision09_cl540_prelaunch\records\p12_p9_r1_query.stdout.txt`、`p12_p9_vpn_resume_query.stdout.txt`、`P12_P9_RESUMED_RESULT.json`、`p12_p9_remote_body.py` | 六组各 2,915 窗、1,688,922 动作行，两侧投影摘要相同；12 项摘要相等 | 接受 |
| P13 | `P13_RESULT.json` 与第二批报告第 75–90 行 | 与报告一致；它不保证将来启动小于 60 秒，你已写明 | 接受为读数 |
| 源码对照 | `records\PRODUCTION_COMPARISON.json`、三份 `source_*.diff` | 我另行比较了两版候选目录：各 16 个文件，只有 `cl286_controller.py`、`cl286_roles.py`、`cl286_truth.py` 不同；三份 diff 逐行读了 | 你的表成立 |
| 第一批清单 | `SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt` | 其中候选 r1 共 18 行，逐个重算全部相符，16 行在 `amendment04\` 下 | — |
| 工具调用 | CL560 报告第 217–1135 行，35 条 | 逐条解析，没有执行过删除、移动、终止进程的命令 | — |

以上证据的范围不变：P2、P3、P5 是修订 08 的源码；09 r1 新增的行（控制端第 208 行、角色文件三处、真值文件第 634–710 行与第 770–771 行）没有任何已有运行走到。上一轮“工具出错后没有及时停下”一事，记录保留，证据不因此作废。

## 2 打包：另存一版，再做一次

- 候选根保持 `…\amendment04_revision09_candidate_r1\amendment04`。
- 不再只断言个数：把该目录下每个文件的相对路径与摘要，同 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt` 里位于 `amendment04_revision09_candidate_r1\amendment04\` 下的 16 行逐项比较，印观察值与预期值。
- 失败的 `package_p14_draft.py`、空的 `p14_payload` 目录原样保留；新版用新的文件名与新的目录名。只做一次，随后做静态编译。

## 3 F1、F2 小夹具：打包与编译通过后即可运行

**为什么现在跑：** 你的设计第 79 行自己列出了一串没有执行过的整合风险。F1、F2 是合成的、可重做的、几分钟到半小时的量级，不读真值。先用它们把夹具、驱动、比较脚本走通，N 开始时才不会在几个小时之后停在夹具自己的问题上。它们同时给出 09 r1 新增行的第一份运行证据：F2 的 A2、A3 是“写成”分支，四种注入是“未写成”分支。

**为什么不另加一条“正常小序列”：** 我读了 `p14_native_driver.py` 第 93–96 行与 `p14_compare.py` 第 11–17 行，F1、F2 本身就核对 15 个角色、6 次事务、第 47–61 条、发布标记。应答超时后接续只在 N 里做（C1），09 r1 的新增行不参与接续，小规模上不重复。

**要做的改动（你的工具，由你决定写法）：**
1. 只含 F1、F2 的一个包：远端新根、本机两个新根，名字都与 `cl560_p14_01`、`p14n560_01`、`p14f1560_01`、`p14f2560_01` 不同。这个包不做 N 的任何准备（不生成合成原账本，不读真实预测根）。保护钩子对这个包多加一条，与你上一轮的 `amendment04_revision09_cl540_prelaunch\p2_fixture_bootstrap.py` 第 15 行相同：打开真实预测根 `/home/thsxw/cl131/cl286_noise_controls_data/` 下的任何文件也算拒绝。
2. 批准文件由你在打包与编译通过后另存，写入本文件的摘要与当时的载荷清单、上传器、驱动、锁持有器摘要。它不得写 CL308 已结束：`cl308_window_released` 这个键不要置真，改用一个只表示“CL308 进行期间允许的小夹具”的键，三处检查（`p14_common.py:13`、`p14_native_driver.py:13`、上传器）相应改。有效时间窗按实际填写并报告。
3. `training_watch` 整段取候选 `config.json` 的原值。**事实（我读的）：** 小序列不会调用训练监视。`training_epoch_check` 只在 `cl286_preflight.py:623、638`（预检 h 步）被调用，`cl286_truth.py` 的真值阶段没有调用；你的草稿里只有 `p14_prepare_remote.py:61` 在 N 的原账本准备时调用。所以这里只是满足 `p14_common.py:40` 的结构检查。
4. 每个改过的草稿另存新文件，交付它与我读过的版本（设计第 100–112 行所列摘要）之间的 diff。

**运行前写定的预期（照你的设计第 3 节与 `p14_compare.py`，不改）：**
- F1：A1 在写入部分字节并落盘之后收到 ENOSPC；A2 在合并数组处收到 MemoryError；A3 在改名处收到 OSError。三者都是 completed、`not_written`，目标文件与该角色的临时文件无残留；其后 12 个角色全部完成。
- F2：A1 因容量判定 `not_written`，实际写入 0；A2、A3 为 `written`，原始文件的每个正 L 窗切片用原 `AN.reduce_draws` 重算，与约简载荷逐项相等。
- 两条序列的约简载荷与 `/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01` 的逐字节相同；报告的科学字段与它精确相等；15 个角色的计数逐项相等。
- 第 208 行的文字：从两条序列的日志副本里摘出三个 A 角色条目的“产物：”一行。F2 的 A2、A3 应含“逐次收益文件：”及路径、字节数、SHA-256；F1 的三个 A 与 F2 的 A1 应含“未写成；原因：”。
- 第 208 行的第三种文字：任何一条完成的序列都走不到它（它只在 A 角色回执没有 `raw_gains` 字段时出现）。在本机直接调用一次 09 r1 的 `cl286_controller.receipt_text`（`cl286_controller.py:189`），输入取 F2 的 A1 回执去掉 `raw_gains` 字段，预期该行含“未尝试（角色未完成或约简结果未落盘）”。这是纯函数调用，不连服务器。
- 真实 H5 打开数 0；报告两条序列 stderr 里 `P14_DENIED` 的行数，预期 0。

**不变的约束：** 只在本次新根里写；正式日志只读，只复制；线程 1、nice 19、ionice BE7；首条 SSH 命令是 `nvidia-smi`；不动任何别的进程；候选的 16 个文件一个字节不改。

**可预见的两种停下：**
- `/proc/self/clear_refs` 在 241 上不可写：照你草稿现在的行为失败停下，报告原始错误。CL561 里写的“改记未重置峰值”不采用，由我在 N 之前裁定。
- 241 上该文件系统的可用空间低于 1 TB：`p14_common.py:41` 会拒绝，或 F2 的 A2、A3 会被判 `not_written`。停下，报告原始字节数，不降低门槛。

**你可以自己解决再继续的：** 失败出在 `p14_*` 夹具、驱动、准备、比较脚本自身（不在候选 16 个文件里，不改任何预期、不缩小比较范围）时，按 `D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）的四个条件处理：印原始值的诊断定位原因，另存新文件并先写原因，在新的根里重跑一次，全部输出保留并在交付里列出。同一项第二次失败、原因不明、或需要动预期：停下。
**必须停下的：** 任何预期不符、`P14_DENIED` 非 0、候选文件摘要变化、正式日志摘要变化。存首次输出，不改预期，不重跑。

## 4 一个只读查询（随小夹具一起做，N 的裁定要用）

**N 的原始收益有多大。** 从绑定的三颗种子 `windows.csv` 只取 `window_id`、`L_w`、`n_occ` 三列，报告每颗种子正 L 窗的 Σ(`n_occ`×`L_w`)，据此给出每份的逐次收益个数与每个 A 角色原始文件的预期字节数。已有的估计是每个 A 角色约 105 MB（`D:\Codex\2026-10-23\task-5\cl535_cl286_revision09\RECOMMENDATION_RAW_GAINS_v4.md`，`89084ce279cf167953ce5258ef94b9de52a0f03c1df8af5d89e6153db9a5e060`，第 66 行）；P12 核过每颗种子每份 1,688,922 动作行（含删除动作），与此相容。请给准确值。不读分数列。

## 5 N：不启动，裁定前还差这些

- 第 3、4 节的结果。
- N 的包与 F 包分开，N 的脚本定稿后我按摘要逐行读，再裁定。
- 设计第 5、7 节写 N“训练监视沿用原 5 秒/30 分钟规则”。事实是：这条规则保护的那次训练已经结束（第 0 节第 3 条），`training_epoch_check` 在训练已结束时只记录、不停（修订 04 派发 T7）；而且 N 的 15 个角色主序列期间没有代码调用它，只有原账本准备阶段调用。下一版设计把这句改成与事实一致的写法，不要让读的人以为 N 受这条规则保护。CL308 第二波与 CL417 的训练靠的是另一条：它们优先，N 等 CL308 结束后由我定时段，线程 1、nice 19、ionice BE7。
- 合成 U32 的随机数来源：接受（它只是演练的合成输入；N 要核的是原始收益与约简结果逐项相等和 P32 非空，不依赖它与历史 CL155 的随机流一致）。产物照你写的标明是合成的。

## 6 交付

新的打包与编译记录；F1、F2 的原始输出、`P14_COMPARISON`、`NATIVE_RESULT`、每个 A 角色的 `raw_resources.json`；第 208 行三种文字各自的原文与出处；`P14_DENIED` 计数；第 4 节查询的原始输出；改动文件的 diff；自己解决过的工具问题清单。一次交付，然后停。

## 7 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、上面第 3 节引的 NOTE 02 r2、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。服务器安全约束照旧：先 `nvidia-smi`；不终止、不修改任何其他进程；不用 sudo；不删除服务器已有文件；不确定就停下问。本文件引用的我方文件只有上面这些；需要别的请停下问，不要检索。
