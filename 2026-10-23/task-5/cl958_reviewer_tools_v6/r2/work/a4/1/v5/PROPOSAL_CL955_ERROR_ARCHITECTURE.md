# 防错架构：出错方式重新分类、结构性原因与机制提案（交负责人裁定）

级别 1 - 写错的代价是负责人按不准的诊断批下一套拦不住真实错误的机制，再耗一轮工程；恢复途径是按错误表 [C01] 与各原件重核。本文件不改任何工具或 skill，不放行任何运行、访问或派发。
Action: none
写于 2026-12-05 11:00，会话「防错架构」，依据交接 CL954 [C02]。T5 = `D:\Codex\2026-10-23\task-5`。

## 0 结论

1. 我把快照 L4362 以后（12-04 12:07 至 12-05 10:18）台账里能认出的错逐条列成表，共 86 条 [C03]，每条带快照行号、走到了哪一步、谁抓到、哪个机制能拦。进入冻结件、负责人或长期记录（台账、备忘）的 24 条 [C04] 里，陈述没回原件的 10 条 [C05]、同名异量的 4 条 [C06]；10 次停步 [C07] 里 9 次是派发没按被绑代码写 [C08]。
2. 结构性原因一句话：数、原话、状态、行号、计数、量的口径这些“原子”由人手从离手最近的副本抄写；现行提交检查不核原子本身；派发里的期望与条件是写出来的，不是对被绑代码跑出来的；作者与核对者是同一上下文；第 8 节的计数没落地，所以“第二次才改”不会触发。
3. 提案五个机制。我的决定与次序：M5（结构化错误记录）与 M4（统一入口）便宜，先做；M1（原子从原件生成、提交检查比对数值与原话）次之，是冻结类文本错误的主拦截；M2、M3（执行式绑定、无上文预演）是停步的主拦截，先用已记录的派发回放检验再定。

## 1 读了什么、没读什么

- 已读全文：交接 CL954 及其声明回执；环境说明；台账快照 L4362 至末尾 534 行；错误摘录；提交检查 v5 源码与 README；替代检查、访问块检查、交付摘要三个源码；README_CL834；TALLY 与 CALIBRATION；统筹交接 CL872 第 2、6 节；skill research-core 与 research-gatekeeping-discipline 本轮加载的原文。
- 没读：12-04 中午以前的台账（早期证据只取自 TALLY 与 CL872 第 6 节）；skill executor-dispatch-writing 第 1 节案例表；各条错所涉派发与候选稿的原件（分类依据是台账对它们的记载，属转述，未逐件回原件）；研究日志。受保护路径一律未开，未连服务器。

## 2 重新分类（按错的内容从哪里来，不按表面句式；计数由提交检查对表重数）

- A 陈述没回原件：A1 数字 3 [C09]，A2 归属（谁说、谁定）4 [C10]，A3 状态或史实 6 [C11]，A4 全称否定没穷举 3 [C12]。
- B 同名异量 9 [C13]：同一个名字指不同算法或定义（0.479 与 0.517；60.7% 的两种平均；两种“翻模态”；D 与 D′；增量列与总收益之差）。其中四次是同一种“三系统平均”分不清比的平均与平均的比 [C14][C15][C16][C17]，一次进了冻结披露。统筹的分类没有这一类，相关条目列在甲、乙里或没有列。
- C 派发或文本没按被绑代码、规格的实际输入输出写 14 [C18]。
- D 不能失败的核对 3 [C19]；TALLY 在 11-29 已两次把这一类记为“不能失败的核对”[C52][C53]，12-05 第 7 项核对是恒等式，又一次出现。
- E 手写行号、计数、定位、时间 10 [C20]；P 多副本改一处漏一处 2 [C21]。
- F 检查工具用法 15 [C22]；G 受保护名字 4 [C23]；H 次序与角色 4 [C24]；I 结论说宽 9 [C25]。

## 3 结构性原因

- R1 原子由人手抄写，且存多份。05 冻结件的两个错数取自起草方自己的把关记录而非原报告，同样的数还在另外五处 [C26]；改一处时漏了正文同义句 [C27]。
- R2 量不带口径走。B 类 9 条的共同点是数对、名字对、算法不对；文字检查看不见，因为那个数确实在原件里。
- R3 提交检查不核原子（已核源码）。它在四种句子上要求声明：行号引用 [C28]、他线状态 [C29]、期望类词 [C30]、代码断言 [C31]。句子里有小数、百分数或“负责人裁定”，这本身不触发任何要求 [C28][C29][C30][C31]；即使挂了声明，也只核原文那一行是否包含声明引号内的字串 [C32]，不比较正文里写的数，所以正文写 0.111、声明引 0.11092149 照样通过。research-core 第 6 节（12-05 卡片）写数字与归属句由提交检查核对的声明绑定，但工具里没有对应的强制项（环境说明里现行仍是 v5 [C33]），实际仍靠记得去挂。交接第 3 节说挂一条“不涉及代码”的声明就能过；按源码更准的说法是数字句与归属句本来就不需要任何声明，N 声明只对代码断言一项起作用 [C31]。
- R4 派发写的是印象。C 类 14 条，每条在交出前都有一份被绑工具、规格或管辖文本本可回答（检查器、读取器写死的常数、输入清单、core.py 版本、平均口径）。12-01 写的文字启发式冲突检查校准失败已弃用 [C34]：扫文字找不到这类矛盾，执行方第 0 步找得到，因为它真去读被绑代码。
- R5 规则靠记，计数没落地。台账 12-04/05 三次写“已有规则覆盖、计数加一”[C35][C36][C37]，TALLY 最后一行停在 12-03 [C38]，CALIBRATION 同样停在 12-03 [C39]；12-04/05 的封存概率对照（0.50、0.35 两次未中 [C40][C41]）都没进去。第 8 节所依赖的计数没人维护，它在机制上不会触发；每次“不加新规则、计数加一”实际什么也没加。
- R6 作者即核对者。外部核查轮次找出的 22 条 [C42] 中 17 条属 A、E、I、P [C43]，是抬头、沿革、披露、归属、计数这类科学定义以外的文字；统筹送审前封存的“无错”概率两次落空 [C40][C41]。
- 压缩：台账不记压缩时刻，“压缩导致出错”既无证据也无反证。M1 让事实不依赖上下文，对压缩同样起作用；我不建议另写叙述式状态文件，它会成为又一个副本（R1）。

## 4 机制（每项：做什么；拦什么；花什么；不拦什么）

**M1 原子从原件生成。** 冻结类文本（登记、补充、勘误、披露、版本页）、裁定记录、给负责人的冻结或放行建议中，数、原话、他线状态、改动计数、位置不手写。提交检查新增：value 声明（原件路径、行、提取式、舍入方向为点值、下端或上端），按方向重算后与正文里的数比对；负责人归属句须把原话放在引号里，检查比对引号内文字与裁定记录或台账快照该行逐字相同，转述式归属直接拒；改动计数与修订日志由差异脚本生成并以 output 声明绑定。value 声明带一个口径字段，从封闭词表选（逐系统、比的平均、平均的比、池化）；同一句把口径不同的两个数当同一量比较时拒。按表能拦 22 条 [C47]，进入冻结件或长期记录的 24 条里拦 10 条 [C44]。花：执行方改一次提交检查（工程，一轮，估计）；每份冻结类文本多绑若干声明。省：05 那样冻结后的勘误链（勘误、两轮核查、一次暂缓冻结）。不拦：全称否定、说宽、名字对含义错（12.8% 那条）。

**M2 期望由执行得到。** 派发里的期望值、“等于存值”、应失败情形，要么写进执行方验收计划（research-core 第 3 节本来如此），要么由审查方对存档输出跑过、以 output 声明绑定；提交检查对 Action 为 run、approve、release 的派发，期望句的声明不是 output 种类即拒（现行期望类词检查对声明种类不作要求 [C30]）。应失败情形在生产函数形成该量处注入，沿用 12-05 两次探针的做法写成模板。拦 D 类三条与 CL949 应失败情形那一条 [C56]。花：一次改检查加一个模板。不拦：非数值条件上的冲突，交 M3。

**M3 无上文预演。** 级别 2 以上的派发与准备冻结的文本，交出前由一个没有本会话上文的会话按执行方第 0 步做一遍：只给派发与被绑文件，列出相抵、缺输入、核不到的陈述。机械核对靠上文独立即可，科学判断仍走现行跨家族终审。按表它是停步的主拦截（10 次里 8 次 [C45]），但效果未经检验，且统筹会话能否自己开无上文会话我没核（本会话的工具里有）；若必须经负责人转发，它只能把停步提前，省不了转发。

**M4 统一入口。** 一个命令按文件种类依次跑访问块、替代、提交、交付摘要，前一步不过不跑后一步，拒绝时先打印该条规则原文；对冻结件不跑提交检查，改打印已知缺陷说明 CL910 第 3 节的四项；新建文件夹由脚本取下一个编号，名字含受保护词即拒；Action 为 freeze 或 push 的文件缺 WALK 与 EVIDENCE 的摘要声明即拒；冻结建议必须与封存概率并列打印（不设阈值，让负责人同时看到两者）。拦 F 类 15 条里的 14 条、H 类两条与自建文件夹名那一条 [C55]。花：执行方一轮（工程）。省：每次几分钟和作废文件；次序错。

**M5 结构化记录。** 以本表为种子，每条错一行（类、走到哪一步、谁抓到、哪个机制本应拦）；同类第二次由脚本提示，按“原子从哪里来”的类改，不按表面句式打补丁；封存概率同样一行一条。花：几乎为零。它让第 8 节真正能触发，也让 M1 至 M4 上线后的效果可量。

**拦不下的。** 按表进入冻结件或长期记录的 24 条里有 8 条没有机制能拦 [C46]，其中五条是在对话里直接对负责人说的话或写进备忘的判断 [C54]，不经任何文件检查；这一块只能靠“结论先落文件再说”的习惯，我不把它写成机制。

## 5 用已记录的错检验（建议下一步，在本会话做）

回放：取停步时那一版的派发（统筹的 CL878 r2、CL886 至 CL889 一组、CL934、CL949；「模态翻转做强」的 CL887 r2、CL894；合起来覆盖表中 10 次停步）加三份顺利跑完的派发作对照，各交一个无上文的子会话按第 0 步预演；子会话遵守交接第 1 节全部禁区，所需被绑文件不在 T5 的那份记为不可回放。回放前我把对命中数的判断封存在单独文件夹，只交摘要。决定规则（我的推导，可送 Codex 与 Fable 再核）：一次停步耗一次转发、一份补充、一次检查（估计二三十分钟加负责人注意力），一次预演若能由统筹自开约耗机器时间十来分钟、零转发；所以找出一半以上已知停因、且对照上的误报每条一句话可以答掉，就采纳 M3；低于一半则不采纳，停步继续交执行方第 0 步与 M2。

## 6 与第 8 节的关系

第 8 节管单个错误的反应，结果是 11-23 至 12-01 之间提交检查出了 v4、v5 两版 [C51][C33]，另加替代、访问块、交付摘要三个工具 [C48][C50][C49]，各自贴着上一个案例（状态句检查之后，数字与归属错照样进了冻结件；替代检查之后，SUPERSEDED-OK 行又漏两次）。我建议改第 8 节两处：计数按本表的类、由 M5 记录自动算；到第二次时改的是该类原子的来源，不是表面句式。M1 至 M5 各自改变一个实际决定：M1 决定冻结件能否交出，M2、M3 决定派发能否发出，M4 决定文件能否交接，M5 决定第 8 节何时触发。

## 7 请负责人定

- 我的决定与做法：批准方向；次序为 M5 本会话即做（错误表就是记录，追加脚本随后交）；M4 与 M1 合成一份给执行方的派发，我在您批准后写；第 5 节回放在本会话做，回放后再定 M2、M3。
- 理由：进入冻结件与长期记录的 24 条里 10 条落在 M1 的范围，是各机制里最多的 [C44]；停步十次里八次落在 M3 的范围 [C45]；M4、M5 几乎不花钱。
- 主要风险：M1 让冻结类文本写得更慢；限定在冻结类、裁定与冻结建议三种文件，不扩到日常把关记录。会改变我判断的证据：回放命中不到一半，或 M1 试用一份冻结类文本时绑定工作量超过一次核查轮。
- 一个备选：M1 只加强制触发（数字句、归属句必须挂声明），不做数值与原话比对。更便宜，但 05 的 0.111 照样能过（声明引 0.11092149，原文行包含它），所以我不选。

```claims
C01 | sha | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | c6d14d2d93936359c5b233f2ae6bd6f6298987487fb3b06e821cbfc2d8532a7a
C02 | sha | T5\cl954_keyan2_handoff_error_architecture\HANDOFF_CL954_ERROR_ARCHITECTURE.md | 1f84b8974c857ab53a36056b099038f351d5d01cc7e02b7506ba6366b92cdf7e
C03 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t | exactly 86
C04 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\t[^\t]+\t(frozen\|owner\|record)\t | exactly 24
C05 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tA[1-4]\t(frozen\|owner\|record)\t | exactly 10
C06 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tB\t(frozen\|owner\|record)\t | exactly 4
C07 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tstop\t | exactly 10
C08 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tC\tstop\t | exactly 9
C09 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tA1\t | exactly 3
C10 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tA2\t | exactly 4
C11 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tA3\t | exactly 6
C12 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tA4\t | exactly 3
C13 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tB\t | exactly 9
C14 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4531 | contains "4.604 ÷ 8.899 = 0.517"
C15 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4653 | contains "20:23 自算的三系统平均 0.97"
C16 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4855 | contains "σ′ 0.606890 对 0.607164"
C17 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4857 | contains "60.689%"
C18 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tC\t | exactly 14
C19 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tD\t | exactly 3
C20 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tE\t | exactly 10
C21 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tP\t | exactly 2
C22 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tF\t | exactly 15
C23 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tG\t | exactly 4
C24 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tH\t | exactly 4
C25 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\tI\t | exactly 9
C26 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4786 | contains "同样的写法还在我的把关记录 CL903"
C27 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4817 | contains "没有查正文里的同义句"
C28 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 189 | contains "if LINEREF.search(l) and not tags"
C29 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 191 | contains "if STATUS.search(l) and not tags"
C30 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 193 | contains "if EXPECT.search(l) and not tags"
C31 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 195 | contains "if not fence and CODE_TOKEN.search(l) and QUANT.search(l) and not tags and not ntags"
C32 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 115 | contains "res = want in got"
C33 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 24 | contains "Reviewer tools v5"
C34 | line | T5\cl834_reviewer_dispatch_conflict_check\README_CL834.md | 5 | contains "failed calibration"
C35 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4615 | contains "计数加一"
C36 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4659 | contains "计数加一"
C37 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4770 | contains "TALLY +1"
C38 | line | T5\cl630_skills_release_candidate\TALLY.md | 98 | contains "2026-12-03 14:56:09"
C39 | line | T5\cl630_skills_release_candidate\CALIBRATION.md | 20 | contains "2026-12-03 14:56:09"
C40 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4805 | contains "无错项 0.50（未中）"
C41 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4823 | contains "无错项 0.35（未中）"
C42 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^\d+\t\d+\t[^\t]+\t[^\t]+\treview\t | exactly 22
C43 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \t(A[1-4]\|E\|I\|P)\treview\t | exactly 17
C44 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \t(frozen\|owner\|record)\t[^\t]*\t[^\t]*\tM1- | exactly 10
C45 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tstop\t[^\t]*\t[^\t]*\tM3$ | exactly 8
C46 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \t(frozen\|owner\|record)\t[^\t]*\t[^\t]*\tnone | exactly 8
C47 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tM1-[a-z]+$ | exactly 22
C48 | line | T5\cl836_reviewer_superseded_check\superseded_check.py | 4 | contains "Why (2026-12-01 12:54)"
C49 | line | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 4 | contains "Why (2026-12-01 12:43)"
C50 | line | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 4 | contains "Why (2026-12-01)"
C51 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 10 | contains "Reviewer tools (from 2026-11-23 22:48)"
C52 | line | T5\cl630_skills_release_candidate\TALLY.md | 12 | contains "+1 to 'check that cannot fail'"
C53 | line | T5\cl630_skills_release_candidate\TALLY.md | 16 | contains "check that cannot fail (CL779 tie-clause reach condition)"
C54 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex ^(2\|3\|7\|12\|44)\t.*\tnone(-chat)?$ | exactly 5
C55 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tF\t[^\t]*\t[^\t]*\t[^\t]*\tM4$ | exactly 14
C56 | output | T5\cl955_error_architecture_proposal\ERRORS_CL955.tsv | regex \tM2$ | exactly 4
```
