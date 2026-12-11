# 交接：新会话「防错架构」

级别 1 - 写错的代价是新会话按不全的错误清单或错的现状去设计，方案对不上真实的出错方式；恢复途径是按本文件所列原件（台账快照、现行工具与 skill 原文）重核。本文件不放行任何运行、访问、派发或对现行工具与 skill 的改动。
Action: none
写于 2026-12-05 10:25，统筹会话「科研（2）」。T5 = `D:\Codex\2026-10-23\task-5`。现行 skills 发布与工具的位置见环境说明 [C03]。[N01]

## 0 你是谁，做什么

- 会话名：防错架构。负责人按这个名字称呼你。[N01]
- 由来：负责人 12-05 00:34 的原话（发在统筹会话里）：“这一次的改法我已经更新卡片。但是我觉得这样子依旧拦不住错误和疏漏，我们要从最底层的逻辑和架构去限定死，这样才能在多文件、长上下文、多次压缩、数据繁多的任务情境下尽量避免出错。我建议待会等这轮工作做完后，单独开一个会话来做这件事情。”台账里是统筹的转述，在快照 L4794 [C01]；01:37 他对此答“好的，请记得”，在快照 L4848 [C02]。[N01]
- 任务：找出统筹与审查会话反复出错的结构性原因，设计能在机制上拦住它们的做法，交给负责人裁定。对象是“写给别人或写进冻结件的文字出错”和“派发让执行方停下”这两大类，不是某一次的个别疏忽。[N01]
- 你不做的事：不连服务器，不执行实验，不把关各线的交付，不改已冻结或已发出的文件。现行工具与 skill 在负责人裁定之前不动；skill 的改动由负责人在卡片上保存，磁盘上的 skill 副本是只读缓存。[N01]
- 回复负责人用中文；skill 与论文用英文。每个判断标明已核、凭记忆或推断。[N01]

## 1 第一步之前：一定不能打开的东西

下面的规则从你的第一条命令起就适用，列目录、grep、cat、读取都算“打开”。这一段从统筹的交接 [C04] 逐字抄来。[N01]

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*）。
   即使只是把这样的路径和别的路径放进同一条 ls 命令，整条命令也会被系统拦下
   （12-04 上午旧会话把 cl809_cl286_truth_access_handoff 放进一条 ls，被拦）。

B. 两个访问日志，不打开：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md

C. T5 顶层命中 A 的文件夹（2026-12-04 按名字列出，不含其内容）：
   cl147_fix_confirmation
   cl240_placebo_truth_and_round2
   cl376_check_cl286_truth_transport
   cl411_gate_heldout_confirmation_cl286_resolution02
   cl623s_sealed  cl625s_sealed  cl628s_sealed  cl633s_sealed  cl634s_sealed  cl638s_sealed
   cl644_third_model_judgement
   cl655_mtr_determinism_sealed
   cl661_mtr_determinism_sealed_packet_writer
   cl666_mtr_determinism_sealed_r4_writer
   cl688_direction_reading_sealed
   cl701_planted_signal_sealed
   cl712_batch_position_own_judgement
   cl719_planted_zero_seeds_own_judgement
   cl728_planted_signal_sealed_probabilities
   cl752_supp07_judgement_s
   cl758_seal_transfer_s
   cl768_cl417_eval_sealed_s
   cl779s_reviewer_judgement
   cl785s_cl739_final_review_judgement
   cl791s_cl739_diff_confirm_judgement
   cl793s_cl739_confirm2_judgement
   cl799s_cl417_pc_s
   cl802s_permutation_control_judgement
   cl805s_amendment04_review_judgement
   cl809_cl286_truth_access_handoff
   cl813s_cl417_pc_criterion_judgement
   cl814s_cl417_pc_r3_confirm_judgement
   cl816s_cl417_pc_r5_confirm_judgement
   cl819s_rev09_review_judgement
   cl825s_cl286_rev10_confirm_judgement
   cl832_s1_line_own_judgement
   cl834s_cl417_pc_fail_s
   cl835s_cl286_rev11_confirm_judgement
   cl846s_cl286_rev11_release_judgement
   cl851s_cl286_fable_rev12_judgement
   cl866s_cl286_process_prior
   cl866s_s11_private

D. 名字没命中 A、但内容是封存判断的文件夹，同样不打开：
   T5\cl840_cl417_coordinator_view
   T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01

E. 服务器侧：你不连服务器；服务器现状一律写“执行方读数”。
   不对正在运行的训练发信号或改动；不用 sudo；不碰别人的进程和 nvidia-cuda-mps-server。
   WOMD 评估分片在 WOMD 访问讨论之前不得离开 241，也不放 lab drive。

F. 搜索方式：
   不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R（会超时，也会碰到上面的目录）。
   只在点名的子文件夹里列，并加 timeout；或用 T5 索引 find_t5.py（快照停在 11-28，之后的文件查不到）。

G. 文件夹权限只申请 D:\Codex\2026-10-23\task-5，不申请更大范围。设备端不能删除文件。
   已交付或已发出的文件不改，改正一律出新文件名。
```

本任务不需要打开任何受保护路径。统筹自己的封存判断文件夹（名字形如 clNNNs 开头）同样不开。设备端不能删除文件；文件夹权限只申请 T5。[N01]

## 2 材料在哪

- 台账快照（12-05 10:23 取自台账的全文，纯文本）[C05]。台账是一份 Google 文档，规则见 skill `delivery-gate-procedure` 第 0 节；快照里 12-04 中午以后的条目从 L4362 起。[N01]
- 错误摘录 [C06]：脚本从快照 L4362 以后按关键词（的错、停报成立、作废、被拒绝、REFUSE）抽出的行，每行带快照行号和所属条目的标题。它是索引，不是清单的全部：没有用这些词记下的错不在里面。[N02]
- 更早的错：统筹交接 [C04] 第 6 节列了 12-01 至 12-04 上午的五条；skill `research-core` 第 6 节记了 12-01“一天十个错、五次执行方停步”的根因和 12-04/05 的案例；`executor-dispatch-writing` 第 1 节是一张按案例排的表。这些 skill 的原文在你的 skill 列表里，按名字调用即可。[N01]
- 现行的机械检查共四个，摘要见声明块：提交检查 [C07]、替代检查 [C08]、访问块检查 [C09]、交付摘要 [C10]。提交检查的说明在同目录的 README。[N01]
- 计数与校准文件的位置写在环境说明 [C03] 里（TALLY、CALIBRATION）；CASES 文件按环境说明的记载还没有建。[N01]

## 3 12-04 中午至 12-05 上午的错，按出错方式分类（统筹的分类，属推断，请你自己重分）

行号都是快照行号 [C05]。标“（做强）”的条目是审查会话「模态翻转做强」记的，其余是统筹记的。[N01]

**甲 没有回到原件就写成陈述句（数、负责人的话、状态、别人的结论）。** L4405、L4426、L4461、L4501、L4769、L4782、L4786（做强）、L4792、L4828、L4654 与 L4659（做强）。后果最重的一次：已冻结并推送的 WOMD 补充说明 05 里四处不准，负责人因此暂不批准下一次冻结（L4769）。现有检查的情况：提交检查核对写了声明的句子，但一个句子可以挂“不涉及代码”的声明而不绑任何原件，数字与归属句因此能通过。[N02]

**乙 派发里的一句话与被绑的工具、代码或自己的另一句话相抵，或输入没有列全，执行方在第 0 步停下。** L4453、L4540（做强）、L4560、L4602、L4615（做强）、L4816、L4855。每次停步耗掉一轮。现有检查的情况：访问块检查与替代检查管路径与版本；句子之间、句子与被绑工具之间的矛盾没有机械检查，靠执行方第 0 步发现。[N02]

**丙 数数与行号凭印象。** L4470、L4495、L4525（做强）、L4811。现有检查的情况：写了行声明的行号会被核对；“改了几处”这类计数没有检查，统筹后来改为用脚本逐行比较。[N02]

**丁 检查工具用错或用漏。** L4411、L4485、L4517（做强）、L4549、L4707、L4867（同类第二次）。这些都被工具当场拦下，代价是多出作废的文件和几分钟；其中两次是被拒绝后没有先读拒绝理由就重试。[N02]

**戊 碰到受保护路径的名字。** L4470、L4806、L4816。没有读到受保护内容；拦截靠系统对命令的拒绝和事后自查。[N02]

**己 次序与角色。** 冻结前的两份文件在裁定之后才写（L4835）；给负责人的建议比自己封存的概率更有把握（L4806）；有歧义的裁定没有先问就写成记录（L4448）；把本该自己做的审查推给别的会话（L4489）。[N02]

**庚 把一个发现说宽了。** L4675、L4891。[N02]

另一个事实：留出登记 v1.1 的候选稿经 Codex 多轮核查，每轮都找出统筹没有看出的错，直到最后一轮才无错项（L4806 至 L4835 各条目；轮数请自己从快照里数）。统筹在送审前封存的“无错”概率是 0.50 与 0.35，两次都没中（L4806、L4823）。[N02]

## 4 统筹对结构性原因的看法（假设，供你反驳）

1. 文字的作者与核对者是同一个上下文。统筹写一句话时脑子里已有一个“对的版本”，回读时读到的是那个版本，不是纸上的字。甲、庚两类大多如此。[N02]
2. 事实在多处各存一份：原始报告、把关记录、台账、备忘、候选稿。统筹从离手最近的一份抄，那一份往往已经取整或转述过。压缩之后上下文里只剩摘要，更容易从摘要写。[N02]
3. 规则是文字，执行靠记得。同一类错在 skill 里已有规则仍然重犯（L4615、L4659 自己归类为“已有规则覆盖”）。负责人的判断是加文字规则拦不住。[N02]
4. 派发是从统筹对管线的印象写的，不是从被绑代码的实际输入输出生成的；验收条件里的期望值尤其如此（L4855）。[N02]
5. 机械检查只在“交出文件”这一刻运行，而且只检查写了声明的句子；对话里直接对负责人说的话（L4426、L4806）不经过任何检查。[N02]

可以考虑的方向，都未经验证：事实只存一处、文字从那一处取数而不手写；对冻结类文本取消“不涉及代码”这一类声明对数字句与归属句的豁免；派发发出前由一个没有上文的会话按第 0 步预演一遍；压缩后的状态恢复用结构化的状态文件而不是叙述摘要；给负责人的建议强度与封存概率挂钩。负责人要的是机制，不是再加一段提醒。[N02]

## 5 约束

- 负责人的两条目标（原话在 skill `research-core` 第 0 节）：在保证论文结论质量的前提下尽量快；工程问题在科研里等于零进度。防错机制本身是工程，方案要说明它每次省下什么、每次花掉什么。[N01]
- 同一 skill 第 8 节的改动规则：新的错先对已有规则归类；第二次出现才改，改最小的一处；脚本或测试要能改变一个实际决定才加；不把推测的风险写成新要求。你的方案要过这一条，或者明说为什么这一条本身要改。[N01]
- 负责人对审查的长期要求在统筹交接 [C04] 第 2 节与你的记忆里：逐条核对、当轮核完、不为讨好而同意、有歧义先问。[N01]
- 方案可以用已记录的错来检验：对第 3 节的每一条，说明新机制会在哪一步、由什么拦下它，拦不下的照实列出。这是统筹的建议，不是负责人的要求。[N02]

## 6 你的第一步

1. 调用 skill `research-core`，读它的全文与环境说明 [C03]。[N01]
2. 读错误摘录 [C06] 全文，再到快照 [C05] 里读每条所属的完整条目；自己重新分类，不沿用第 3 节。[N01]
3. 读四个检查脚本与提交检查的 README，弄清每个检查实际拦什么、放过什么。[N01]
4. 把你的分类、每类的结构性原因、候选机制与各自的代价写成一页，交负责人；有阈值或取舍拿不准的，先问 Codex 与 Fable（派发分开写）。在负责人裁定之前不改任何工具或 skill。[N01]

## 7 统筹写本件时读了什么、没读什么

读了：台账全文取成快照后，用脚本抽出 L4362 以后带“的错”的行并逐行看过；统筹交接第 0、1、6 节；环境说明里工具与计数文件的几行。[N01]

没读：TALLY 与 CALIBRATION 两个文件；四个检查脚本的源码（统筹只按 README 与使用经验描述它们）；12-04 中午以前的台账条目；研究日志。第 3 节里“现有检查的情况”各句因此是凭使用经验的描述，未对源码核过。[N01]

```claims
C01 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4794 | contains "要从最底层的逻辑和架构限定"
C02 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4848 | contains "好的，请记得"
C03 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C04 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C05 | sha | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2854fa90d1f0866c827724ae662ec830b5d8eb472e5da472e5d94bc89eaca5f8
C06 | sha | T5\cl954_keyan2_handoff_error_architecture\ERROR_LINES_CL954.txt | ebbe37a26485a8d0e13557cb1a7d2e6f6beb396fd0e4d07b6a4993ece607227e
C07 | sha | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C08 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
C09 | sha | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 1f462762edd5f415b6c3a7467d92210c6da63c08ef5acf6f0aa733f39bd992eb
C10 | sha | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 9fe66067028f862ef74b251e08f81895d5232be570889c91fec8f784235f6100
N01 | nocode | 交接的范围、材料位置、约束与第一步；不是对代码行为的断言
N02 | nocode | 统筹对已记录错误的分类、对原因的假设与建议，属推断，由新会话重核
```
