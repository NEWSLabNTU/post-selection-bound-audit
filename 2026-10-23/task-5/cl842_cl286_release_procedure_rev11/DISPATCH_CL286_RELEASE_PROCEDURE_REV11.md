# CL842 派发：CL286 发行程序改为修订 11 候选（草稿，不执行）[C02]
Tier 1 - 写错的代价是发行程序仍指向修订 09 的字节或漏了已定的启动前提，冻结时装进错误代码或缺证据；恢复途径是本轮只写草稿与源码快照，不构建、不审批、不冻结、不安装，草稿交审查方把关并随 WALK/EVIDENCE 送跨家族终审。
Action: none
写于 2026-12-01 13:32，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。依据：负责人 00:27 定的发行链次序与 13:29 的“可以开始写” [N01]；修订 11 已经终审确认 [C02]；B3 r5 [C03]。

**收件：** 交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md` 的 Codex 会话（“CL286修订10”）[C04]；那个会话不在了，就由负责人新开 Codex 会话，会话名“CL286发行程序修订11”。

**发送条件：** 负责人发送本文件，即批准：在本机读本节点名的文件；生成修订 11 的源码快照；写新的发行程序草稿与它的差异记录。不批准构建、审批记录、冻结、v3、安装、部署、正式预检、任何 SSH 或开发集访问 [N02]。

**子代理：** 可以用。代理的结论由你保存的脚本重新得出后才能进入交付；交付附代理工具调用的范围记录 [N03]。

## 1 这项工作支撑的论文内容

15 次开发集访问要用一份经过终审的代码一次走完 [C05]。终审确认的是修订 11 [C02]，而现行发行程序草稿 [C06] 仍指向修订 09 r1 的候选、快照与输出目录。这一步让发行程序指向修订 11，并写进终审与把关过程中已经定下的启动前提，以便后面的冻结只装进审过的字节。

## 2 要交付的东西

1. 修订 11 的源码快照：用生成修订 09 r1 快照 [C07] 的同一程序（在 `amendment04_revision09_cl540_prelaunch\` 下，由你找到并在交付里写明路径与摘要）对修订 11 候选目录生成，放在新目录 `amendment04_revision11_prelaunch\`。
2. 新的发行程序草稿 `RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md`，与修订 09 r1 草稿放在同一目录。修订 09 r1 草稿一字节不改。
3. 新草稿相对修订 09 r1 草稿的完整差异，以及每一处差异块的归类表（归到下面第 3 节的哪一条性质）。

## 3 要的性质（科学约束：登记计算、15 次的次序、访问次数、安装与恢复程序的步骤一律不变）[N04]

- **性质 1（身份全部换成修订 11）：** 草稿里凡指向候选目录、源码快照、构建器、核对器、发行输出目录、核对提取目录、安装供应根的路径与摘要，全部指向修订 11 候选（清单 [C08]）及其新快照；输出目录与提取目录是修订 11 候选下尚不存在的新目录。草稿里仍出现修订 09 路径或摘要的每一处，列表说明理由（只允许出现在“历史与来由”一类的说明里）。**必须失败的情形：** 在草稿副本里故意留一处修订 09 候选路径，你的检查必须报出来。
- **性质 2（成员表）：** 精确成员表与修订 11 清单中属于发行包的成员逐项相同。相对修订 09 r1 的成员表，只有 `cl286_truth.py` 的摘要不同 [C08][N06]。**必须失败的情形：** 改动表中任一摘要的一个字符，检查必须失败。
- **性质 3（其余条文不变）：** 除性质 1 的路径与摘要替换、性质 4 的新增条文外，修订 09 r1 草稿的其余文字逐字不变，包括安装、恢复、安装后核对、四种运行模式的命令形式、P8 启动留存、A2、A3、B2 与停止后回报。**必须失败的情形：** 归类表里有一处差异块归不到性质 1 或性质 4，检查必须失败。
- **性质 4（新增的启动前提与条文）**，每条写明出处：
  - 原第 29 行的 B3 换成 B3 r5 第 1–3 节的原文 [C03]；
  - 构建与核对用 `python -B`，不加 `-O`，`PYTHONOPTIMIZE` 未设置，执行方把实际命令行与该变量的读数记进构建记录 [C09]；
  - 构建中途失败：保留半截输出目录与原始输出，不覆盖、不复用，换新目录重来前先写明处置；不读任何标签 [C10]；
  - 每次真值启动与接续前，执行方只读记录本机 D 盘剩余空间，须不低于配置的桌面下限 [C11]；正式预检也按同一下限检查 [C12]；
  - 每次真值启动后，执行方在 241 上只读记录真值进程实际的 I/O 调度类别与级别 [C13]；
  - 真值启动前，在 241 上只读重跑 CL822 第 B 部分的表格检查（同一检查脚本 [C14]），三颗种子的结果须与已存的原始输出 [C15] 逐项相同。
- **性质 5（不执行）：** 草稿里所有一次性动作仍写成“未来获准后”的命令；不生成审批记录、tar、冻结记录或 v3。

## 4 交付与停止

在 `amendment04_revision11_prelaunch\` 下交付：快照及其生成记录（程序路径、摘要、命令行）；新草稿与差异；归类表；性质 1–3 的检查脚本、原始输出与必须失败情形的输出；工具调用范围记录；一份写明结论的英文报告，过提交检查。交付后停下。

停止的情形：生成快照的程序找不到或与修订 09 r1 快照的生成记录不符；修订 09 r1 草稿中有你读不懂的步骤；需要改安装、恢复步骤本身才能指向修订 11；需要读第 5 节列表之外的文件。不明白就停下问，不要猜。你自己写的检查工具出错、而草稿与判据都没问题时，修工具，重记摘要，重跑一次，交付时写明，不必停。

## 5 读写范围

```access
READ   | pc | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_prelaunch
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
READ   | pc | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables
READ   | pc | T5\cl817_cl286_release_b3_p6
READ   | pc | T5\cl821_cl286_gate_cl819_review
READ   | pc | T5\cl838_cl286_rebuttal_b3r5
WRITE  | pc | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch
WRITE  | pc | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl835s_cl286_rev11_confirm_judgement
```

候选目录里文件名含 truth 的 `cl286_truth.py` 是代码，可以读 [N05]。

核对纪律：附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C16] 中 `---` 以下全文。

```claims
N01 | nocode | 负责人在本会话 12-01 00:27 与 13:29 的原话
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | 本派发规定的性质与判据，不是对现有代码的断言
N06 | nocode | 审查方 10:27 与 12:46 在设备上比过：修订 10 相对修订 09 r1、修订 11 相对修订 10，发行包成员中都只有 cl286_truth.py 不同，新增的只是 tests 下的测试文件，测试不进发行包
N05 | nocode | 本派发给出的读取许可
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl838_cl286_rebuttal_b3r5\REVIEW_CL838.md | 4a12cfc821b4cd9048fc4252cb73acd03a56853e2d64a6e9378cf49d5d13a547
C03 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C04 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\REPORT_CL827_F3_REVISION11_r2.md | ff472f54734c4e1405db3d1ef11d854229c5d6cbe941a6028ec132fe357e4ca8
C05 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C06 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C07 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_cl540_prelaunch\SOURCE_REVIEW_CANDIDATE_REV09_R1.json | 8d704638b13f2a8b2e6fad85ba0535a06c55c06481ef794f8b126663f9ebd8cc
C08 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\CANDIDATE_SHA256SUMS_F3.txt | a9a80da3e2694ecd623d12e7eed050a5e5130e1f529041914580a2b6c1ef304e
C09 | line | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 80 | contains "PYTHONOPTIMIZE"
C10 | sha | T5\cl821_cl286_gate_cl819_review\GATE_CL821_CL819_REVIEW.md | 28711e9355b7d9a1b9b6062ef0d6cff0e8713b6ee909517982834fba604884bc
C11 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 118 | contains "80000000000"
C12 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 74 | contains "cfg['desktop']['free_bytes']"
C13 | line | T5\cl821_cl286_gate_cl819_review\GATE_CL821_CL819_REVIEW.md | 41 | contains "S1"
C14 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\check_tables.py | 45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64
C15 | sha | T5\cl286_noise_controls_execution\amendment04_revision10_cl822_tables\stdout.txt | 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
