# 主线总表（二）｜从论文问题重新盘点

Tier 1 - 总表写错会使论文把局部证据外推。保留原件，逐句按正式汇总与适用裁定纠正。
Action: read-only

**第一份交付就是主线总表。** 先读同目录 [原委托与本次接续要求](SCOPE_USER.txt) 第 1–30、32–41 行 [C01]。老委托的日期、会话、文件名及云端目录是历史信息。新建 `T5\cl_mainline_board_20261220\MAINLINE_BOARD_20261220.md`，交本机链接、最终 SHA-256 和五行内摘要。只用 Markdown，保留旧版。先完成总表再接续复核，不等在跑任务收齐，不给执行方加任务。

**你对论文的判断要能独立于我。** 我最近几轮花太多时间看排卡，漏掉了更重要的工作，即随新结果重写论文可以说的话。请先读下列原件，独立写出主句与反例，再看末节的旧判断。即使新会话只剩一页上下文，也应能由总表找到每条主张的证据、反例和改变结论的下一项观测。

## 一　先从原件写第一屏

T5 为 `D:\Codex\2026-10-23\task-5`。文末 C 编号给出 T5 相对路径与 SHA。先用 research-core，再用 research-analysis。首轮无需读取旧聊天。

- **备忘** [C02] 是用户提供的下载件同摘要副本。对读 110–118、670–678、725–739、845、883–919 行。注意前后修订，旧主句当作可推翻的假设。**台账**先读 [假设与推理台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit) 的对应假设和最新修订。离线从 [C03] 第 11296–11301、11356–11372 行及相关假设回溯。[C04] 第 5–8 行说明这份快照之后仍有补记。若未能读到最新版本，列出实际覆盖范围。台账解释缘由，冻结件与修订确定判据，获准导出的正式汇总确定数字，矛盾处查原行并列明取舍。
- **第一屏**按“拟写的一句论文话 → 直接比较和反证 → 已支持的模型与域 → 仍相容的解释 → 哪个结果将改写这句话”排。每行写出反方向、跨零、跨 Δ、缺证时各能说到哪里。若今天停笔，摘要能写哪一句？若第三模型结果相反，需要删去哪个词、收窄到哪些格？原设想与新发现分开。保留推翻原主句的结果。[C02] 725–728
- **全图**按五模型八格。WOMD 对应 AutoBot、Wayformer、DenseTNT、MTR、NDPNet，nuPlan 对应 AutoBot、Wayformer、MTR。把开发、留出、训练分开。AutoBot 单次和多对象分行，保留原委托六个专题并补足 Wayformer WOMD、MTR nuPlan。每格写当前可引用读数或缺口、原判及其精度、下一步唯一最能改变判断的动作及责任端。缺测、未设、不适用、未查到、统计未定与估计值为零的情形须可区分，找不到写查过哪里。[C01] 12–28 [C02] 290、300、739、845 [C16] 9–39

## 二　四个问题要分别回答

1. **同一未来既选又评会放大多少事后空间？** 原生可保留、动作菜单、支持全集与可替换子集、分母、输出变换写清楚。并列原生 H、供体安慰剂、投影与符号、等搜索量噪声、迁移等在各格实际测到的量和缺口。大 H 本身不识别历史信息能利用的机会。供体比不能直接解释成虚假比例，轨迹位移不能代替收益。原始菜单的上界不得套给连续修正策略。核 [C05] 55–76、101–106，[C24] 61–64，[C29] 121–161。补充表曾平均区间端点，相关合并带不可用。
2. **不换对象能做到什么？** 固定输入槽位与前向次数分别报。以三秒首选 ADE 降低为正，区分原生预测、评估域校准与训练域校准。正文保留 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1。核同场景、同折、同支持和原权重。S 和 N6 可以在不同窗出手，算术恒等式不给出因果分解。核 [C06] 26–33、58–65，[C08] 3，[C29] 541–589。先看原精度，用冻结定义判读，单列方向与相对各自 Δ 的位置。不能用一格显著另一格不显著推断两格有差异。
3. **增量落在哪里？** 对已获准汇总，按 [C09] 3–19、[C11] 44–59、[C10] 3–10 核对。令 X=L(C)−L(S)，Y=L(C)−L(N6)，D=X−Y。先逐窗拆，再按原规则合并。W2=E[D]，净多改善与净少损失保留符号，同时看反向代价。R=E[X−max(Y,0)] 用到事后信息。A 只标实际换对象，D_A=E[A·D]，T_off=E[(1−A)·|D|] 均按全体分母。未出手净贡献为 W2−D_A。核旧表 u、v 更正 [C30] 57–71。出手窗贡献仍可能含择时与回退。要问是否挑到了更好的对象，先查原有同窗合法替换均匀平均及其基线、可比性和支持。缺证留缺，不开旧读数。区分探索、见到别的模型后预置、本模型看过结果后补做。分析不阻塞主读。
4. **增加替换次数是否还有价值？** 分列 k 取 2、3、5 的 S_k 相对 N6 与相对单次 S。后一项才直接回答多换带来的额外价值。前者按原双带与扩模型规则。核 [C12] 5–9 的历史建议与 [C13] 6–9、[C25] 9–15 的最终处置。HP07 [C14] 是摆放变动对点值影响的无标签界，不能代替 Q6 的配对收益、区间和判读。登记、访问及真实收货逐项看 [C15] 2–11 与更新回执。

## 三　再查实验状态与下一步

- 每格给最小的下一步、能排除哪种解释、若结果相反会怎样、真实阻塞、主机卡、最早条件和工时依据。每个事实可回到文件行号与 SHA 或原只读命令与时刻。标明实测、复算、推断。结论相同的工程进展合并一行，完整原件留链接。判定补实验价值先查已有数据和实现。提交门通过、合成贯通、生产完成、科学采信、正式效应各有不同证据。
- 正式数字要核两臂主机、实载构建含 Torch 和 NumPy、精度、确定性、批长及尾批、同源性和数值底噪。数值反例区分连续坐标、首选、六路、评分时域。环境不同或实载未知就明示。复用已核且摘要未变的工作，集中看变化会否改变论文结论。
- 台北时间核 142、241、133、139、243、118 各卡，用实际回执刷新，主机钟差另列。卡时间线置后，标实占、空档原因、哪些已批主线可接。按依赖满足即接，允许范围内共卡。显存、主存与持续吞吐分开，保护同数值条件。服务器自主接续优先。日期是目标，估时附分母、观察时段、外推条件，算完、验收及论文可引用分开。辅助只列名称和状态。不要追求满卡率。
- 全程只读。只写新总表目录及必要的本机核验记录。服务器仅查状态、任务行政回执与获准日志，不触碰进程、不改文件、不装程序、不留后台。禁止接触真值、标签、逐窗实件、私表、封存件或受限内容。不得代签、代发、重跑或消耗访问次数。首轮独立完成，不联系执行会话，不对外转发。后续仅在明确授权范围内提醒科研（10）实际工程阻塞。普通工程由原端处理，不把方案当裁定，不为已签事项重复送审。[C01] 1–10、32–41 [C21] 9–24、71–76

## 四　完成自己的判断后再核对旧说法

这几条是我建议优先找反例的地方，均须随新证据更新。

- 旧表 [C23] 6–22 的主句写于 Wayformer 结果之前。核 [C07] 8–40 和 [C08] 3 的原带、[C06] 31、63 及 [C10] 8。特别检验“WOMD 换对象方向不明”“大半来自一次修正”“平均增量主要靠避错”各自的适用范围。把“收益接近”与“收益构成接近”拆开。区间向外取整与就近显示分开。
- 第三模型先看 DenseTNT 的正控实收和正式首读，分别从 [C16] 9–12 和 [C28] 2–10 向后找。并行查 Q6、MTR 和两个 nuPlan 格。MTR 07B 核收及科学缺证见 [C17] 3–7，[C18] 2 只放行相应无标签工作。139 的 WOMD 08、241 训练校正、142 的 nuPlan 08 是三件事。旧总报之后的现场反例见 [C19] 27–33、44–59 和 [C20] 72–82。它们只证明采样时状态。
- NDPNet 的十窗复放、原始并列与微弱领先、原 V 反例、无噪声主读资格分开。Wayformer nuPlan 的 241 盲拟合、142 前向和留出评分分开。原专项 [C23] 178–328、421 起保留为历史比对，追到有效冻结原文与实际代码差异，说明演练覆盖和剩余未覆盖行。不得将标签连接前故障一概写成永久作废。核 [C22] 46–66、[C16] 35–39。无需执行演练。

**我的交接标准**是合上服务器状态页之后，读者仍看得出这篇审计论文验证了什么，哪一句已经站不住，还有哪项结果值得付出一次正式读取的成本。此后每次更新先写“哪句改变，哪句不变，依据是什么”。交付一份总表即可。

## 查证范围和来源

CL635 与 v6 [C26][C27]。本件为只读接续说明。已核委托、备忘和台账有关段落，抽核正式汇总、修订、行政回执和旧稿引用位置，其余索引仅作查证入口。未重做全量台账、现场复测、受限制品读取或实验。代码与输出适用范围须由新会话独立复核。本次采用的 research-core 与 research-analysis 路径及实测摘要见 [C31] 1–2。以下为证据范围，文件用途受正文限制。

```access
READ | pc | T5\cl_mainline_restart_20261220
READ | pc | T5\cl1303_keyan10_mainlines
READ | pc | T5\cl_mainline_claude_takeover_20261219
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl1324_keyan10
READ | pc | T5\cl_mainline_next_after1328_20261218
READ | pc | T5\cl1320_keyan10
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl_mainline_next_keyan11_active_20261218
READ | pc | T5\cl1220_multiobj_readiness_and_deployment
READ | pc | T5\cl1225_owner_q6_and_boundary
READ | pc | T5\cl1330_keyan10
READ | pc | T5\cl_mainline_check_1330_20261220_1225
READ | pc | T5\cl_mainline_next_keyan10_return_20261220
READ | pc | T5\cl_mainline_review_handback_20261220
READ | pc | T5\cl_mainline_board_20261215
READ | pc | T5\cl999_heldout_protected_build_prep
READ | pc | T5\cl1302_keyan10_preparation
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl989_keyan3_dispatch_womd_open_readings
READ | pc | T5\cl_mainline_next_keyan11_k6_20261219
WRITE | pc | T5\cl_mainline_board_20261220
READ | 142 | /proc/meminfo
READ | 142 | /proc/loadavg
READ | 241 | /proc/meminfo
READ | 241 | /proc/loadavg
READ | 133 | /proc/meminfo
READ | 133 | /proc/loadavg
READ | 139 | /proc/meminfo
READ | 139 | /proc/loadavg
READ | 243 | /proc/meminfo
READ | 243 | /proc/loadavg
READ | 118 | /proc/meminfo
READ | 118 | /proc/loadavg
```

```claims
C01 | sha | T5\cl_mainline_restart_20261220\SCOPE_USER.txt | 2c06f92209fb98260cdfc9effbd7873cd5339ba5d48039fbc3d895203e183c83
C02 | sha | T5\cl1303_keyan10_mainlines\work\MEMO.md | 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C03 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_SNAPSHOT_AFTER_20261219.txt | 3d59cc4cd449d9821566af32f3b065f4b3bf18722a1490efcb89fdbdc647e685
C04 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_RECORD_F_20261219.md | 910e48a089c8c87248c8394fd252033e727291d41a0d44cd8043c99cccad776f
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C07 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C08 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C09 | sha | T5\cl1320_keyan10\OWNER_SECTION2.txt | bc4287382f3e7898c9f6e4d49e2da2e252a6a69cfc48f4c4db175ee67704b191
C10 | sha | T5\cl1329_keyan11\arm_toff\TOFF_READ_02.txt | f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6
C11 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C12 | sha | T5\cl1220_multiobj_readiness_and_deployment\CL1183_LEDGER_READBACK.txt | 6982c85666e568f57c1c735a6bc13cfac8343da3ef6de68a5b99cf53ee567504
C13 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C14 | sha | T5\cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md | 9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07
C15 | sha | T5\cl1330_keyan10\q6\OWNER.txt | 8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069
C16 | sha | T5\cl1330_keyan10\REPORT_CL1330_r3.md | 8bfefe697465b70ceb03d7c4b09f0c86affa2771a1b3bd726529097250ac10fb
C17 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C18 | sha | T5\cl1330_keyan10\mt\OWNER08P_r2.txt | aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C19 | sha | T5\cl_mainline_check_1330_20261220_1225\FOLLOW_t_139.txt | df989fc1e2b541ef8820bb082e7020f253798bcd2352fd2df954b4212774f9ca
C20 | sha | T5\cl_mainline_check_1330_20261220_1225\FOLLOW_t_241.txt | 027ef50508de88b34dbad52e8f2e27ed21a4780e004d638c98c93b7ca25bf572
C21 | sha | T5\cl_mainline_next_keyan10_return_20261220\NEXT_KEYAN10_RETURN_20261220.md | a2e5ba87b1d64e06d318c71819bf4aad2cc6199f7e196aa75bff052723be9aba
C22 | sha | T5\cl_mainline_review_handback_20261220\REVIEW_MAINLINE_20261220.md | 6ef53e7155458f7a83d5388dc36459b58cf6288b5c9b8448cdd340aeade068b1
C23 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C24 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C25 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C28 | sha | T5\cl1330_keyan10\t1\REQUEST_r3.txt | 0327c377a1d1458d013e014af8554c38807966a3015c59158561a1443e0d8587
C29 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C30 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C31 | sha | T5\cl_mainline_restart_20261220\READ_SKILLS.txt | 718088c24579283b805ec16692764410b135612dc6787097ecd0837c0ad9f507
```
