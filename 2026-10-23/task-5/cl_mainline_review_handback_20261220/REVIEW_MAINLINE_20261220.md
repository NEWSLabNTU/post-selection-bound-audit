# 交接独立复核｜第三模型出数、139 锁停与留出结论

Tier 1 - 误判可能造成重复计算或遗漏同次结果。以各原始记录、冻结条款和离线复算纠正。
Action: none
Kind: disclosure

**第三模型仍优先 DenseTNT。当前最优先的工作是在 107 组正控运行期间接好正式首读。** MTR WOMD 07 已在 139 锁停，需要并行处置。HP07 的无标签问题已得到足够窄的点值上界。NDPNet 的补充研究不应占用前两项的时间。[C04] 3–19 [C05] 14–31 [C21] 21–30 [C03] 5–17 [N01]

## 1　DenseTNT 的出数时间要算两段

- **241 真实进度。** 12 月 20 日 10:06:46 发令，10:23:07 缓存就绪，10:43:33 自主决定 full107。首组 G 为 1225.92 秒 [C81]。11:04:42 进程在跑，组标记 2 个，未见退出、交还或故障标记。标记数不代表正控通过。[C04] 3–19 [C05] 14–31
- **排程推断。** 剩余 106 组若和首组同速，12 月 21 日 22:49 左右算完。按原预算估算式，合计 171,842 秒，从发令算到 12 月 22 日 09:50:48。这是两种情景，不能当作保证区间。实际还看故障检出、信号恢复、打乱对照、独算、组别和过门覆盖以及终态。[C02][C03] 18–19 [C16] 35–41、49–93、163–165 [C07] 76
- **正式首读另有训练成本。** K6 的精简对照保留 H_cv 等，正式 T1 在全预算下还跑 G_direct、P_del、G_rank。a02 分段模型给出的训练分量约 43,340 至 44,246 秒，118 的合成训练步外推三种合计 47,731 至 58,139 秒，其中约八成来自 G_rank。这些是时间代理，尚无正式 T1 全程实测。术语 E9 在正控实现中指合成植入，合同的真值安慰剂仍需 T1。[C15] 100–146 [C09] 202–218、278–279、335–342 [C17] 143–160、289–307 [C19] 20–24 [C20] 6–9 [C07] 39、101
- **工作目标为 12 月 22 日至 23 日取得第三模型正式汇总。** 前提是正控符合原判、T1 许可及真实来源到位、及时开读且其余读写和验收没有长时间等待。只把 a02 训练分量加到两种情景，已到 22 日 10:51 至 22:08 附近，还没计其余阶段。不能把正控结束时报成出数时间。结果无论正负、缺格或未定都如实报告。[C03] 36–39 [N01]

### 现在并行消除两个具体缺口

**候选分成了两支。** a03 专版 T1 与 K6 的 main 仅差三行，但运行正控的是 capture19 的专门路径。专版 T1 第 379–380 行仍调 tables21。另一份 76 件清单已接 tables29 和 executed29，第 10 行却明确仍绑旧核心。单看任一份的 PASS 都不能推出当前专版已接入 D_A 和 T_off。[C03] 20–23 [C08] 1–14 [C09] 359–380 [C10] 1–11 [C15] 92–108 [C16] 43–52

**最小处理。** 以 a03 实际使用的计算代码为底，只并入 tables29 的同次调用、原收表链与必要摘要，核实最终表能收到两项有符号量。用合成数据核原主表、补表缺失分支和一次提交。缺补充量时按已定口径留缺，不能为它重开。若合并会拖住合格主读，主读先行。不能直接搬回旧 76 件，也不应为了提速擅删 G_rank、缩训练预算、改变线程或换库。[C11] 17–26、40–66 [C12] 1–27 [C76] 65–86 [C18] 334–357 [C07] 39、76、101 [N01]

**正控不能替真实输入布局背书。** 构建方自评仅覆盖 K6。T1 的 provider.read 直接交给 score_prepared。数组形状、有限性和类型检查不能保证内存连续；批量归约已有混合布局反例。先检查实际供给函数的构造与步幅，用同构的合成数组核原逐行式与批量式，覆盖首选、六路及并列。若供给不能保证所需布局，在首读前确定非适用输入走原计算的最小差异并复核，避免读后才失败。还需核 E8、计次、私表使用与运行时限。只对影响数值或授权的差异合并送审，不要求重跑已合格部分。[C06] 6–9 [C13] 7–19 [C74] 1–9 [C09] 170–180、335–364 [C14] 91–94、124–145 [C07] 62、76、101 [N01]

## 2　139 的 MTR WOMD 07 可能保住整批计算

**事实。** 139 主机钟 12 月 20 日 07:11 锁停。F 生产和原回读均退出 0，C 生产退出 1。C 有 5,858 个窗口文件和 5,858 个诊断文件。末端环境、原回读、比较总表和正式关闭件缺失。窗口文件计数不能替代内容验收。未见 08 启动目录。[C21] 21–30 [C22] 14–27 [C23] 11–33

父端的 pair mismatch 来自退出码检查。C 在逐窗循环后进入第 176 行，末端核验共享库映射时，第 23 行遇到 (deleted) 而失败。程序没有打印触发的路径。这次终止本身不能证明 F/C 数值不一致。[C22] 31–62 [C27] 15–47 [C28] 136–183

**独立取证。** F 开始、F 结束和 C 开始的环境对象完全一致。C 启动为最高矩阵精度、确定性开启、TF32 和 benchmark 关闭。逐件重算 C 启动时 336 个映射路径现存文件的 SHA，335 个相符。唯一变化为 `libnss_sss.so.2` [N02]，与 12 月 17 日 06:27:21 系统包升级记录和文件时间对应。它提供系统名称服务。系统换库是目前最有依据的解释；现存文件无法还原已退出进程的末端映射，也无法排除后加载的库。[C24] 31–38 [C25] 27–41 [C26] 23–27 [C73] 16–21

**建议。** 保留 HOLD 和失败退出。优先审一次限本号的补验，分清缺失的末端证据、三份既有环境记录、已落盘分片的完整性及独立对比复算。应始终保留末端未知。只有获准且证据足够才认收，否则评估仅重做 C 的可行性。换库后新进程可能无法再与原 F 逐库吻合，先核这一点，不能自动重发、隐去差异或提前接 08。独立推进 06 同编号漂移与 NMS 归因、逐颗 S0_replaceable_outside 读前检查和原训练校正准备。[C29] 2–3 [C30] 11–25 [C28] 131–139、176–183 [C33] 19–25 [C34] 19–25 [C35] 49–54 [C77] 53–57 [N01]

241 实测 GPU0 空闲时，训练侧尚未见三颗预测和配对目录。先确认原执行端是否恢复，复用 407 项映射等准备。K6 不受影响且原许可、资源和互斥均满足时才安排 GPU 段。不能据主线会话已恢复，推定其他执行端已恢复。[C05] 26–31 [C31] 40–49 [C32] 14–16 [C78] 11–18 [N01]

## 3　AutoBot 留出可结束摆放核查，Q6 保留原比较

a05 已 CLOSED_OK。受理、执行和对账由同一会话代办，未形成独立角色见证。本次只用一次取回的本机分数记录，不再打开联合汇总。六组共 144 格、其中 36 格等权均值，按整数分子分母独立核对，向上取整全部吻合。含 O 的两组齐全。访问账、取回 stdout 和共同核查代码相互支持，但无法独立复做未获准的逐窗输入核查。[C75] 1–15 [C39] 12–14 [C37] 2–13 [C38] 2–146 [C42] 48–67 [C02][C03] 1–12

**读数限于同一真值下的点值变化上界，单位毫米。** 历史 H 到统一摆放并重选 U，三颗均值对 N6 的最大上界是 0.01414，出现在 k=5 [C82]。对 S 最大为 0.01418 [C83]。前者按未舍入值折算约占 Δ 的 0.44% [C84]。H 到 O、H 到 Fo 六个对比的三颗及均值上界全为 0，O 到 U 与 H 到 U 逐格相同。k=5 的 Fu 到 U 上界比 Fo 到 Fu 大，只能比较上界宽窄，不能算重选贡献率。六组详见原表。[C36] 5–40 [C03] 5–17 [C41] 22–52 [C80] 55–67

零上界对应同一窗口和权重下的数学对比。代码也允许两个版本各自的两臂重合时直接记 0，所以不能倒推所有预测逐位相同。非零上界不能当实际收益差、置信带或判读保证。三颗平均上界约束固定权重点值，重抽时的权重会变。[C41] 35–51 [C40] 3–7 [C48] 12–14 [N01]

**原评分入口用 H 所对应的旧封存预测。** 原入口对 N6 与 S 用原单动作封存输出，对各 k 用 prelabel 已封预测。a05 父端与 H 重建按相同字段校验。正式运行前只需核当前候选仍绑定这些版本、全体名单、相同权重并复现原 24 项。未查到允许以 U 换源的依据。a05 的一次代办和计次不外推给 Q6。评分未启动。[C43] 45–58 [C44] 70–77 [C45] 112–139、292–311 [C39] 12–14 [C40] 3–7 [C50] 12–17

**主句不能偷换。** 同颗同窗同权时，S_k 相对 N6 的收益等于 S 相对 N6 加 S_k 相对 S。原留出 S 相对 N6 为 +3.794 mm [C85]。若主比较点值恰好为 Δ，S_k 相对 S 约为 -0.609 mm [C86]。这个反事实例子说明主比较点值越过 Δ 仍可能输给单次替换。判读照原双带，S_k 相对 S 继续描述，既不单独触发也不否决扩模型。[C49] 63 [C47] 7–15 [C46] 6–9 [C48] 12–21 [C03] 14 [N01]

## 4　NDPNet 必须更正的三个推断

**一、并列与近并列分报。** 复算已公布的异常行统计，N1 08 的 12 行对照同一窗的原生 S0，原账精确并列。N2 06 的 10 行中只有 2 行原账精确并列，另 8 行原首选严格领先。首选规则与原表一致。仅改平分规则无法解释这 8 行。全账精确并列三颗分别为 14、20、55 行，放宽到两个固定单位内才是 59、92、102 行。固定单位是 2 的负 24 次方，不能按所有分数的浮点末位解释。[C01] 37–51 [C51] 11–20、89 [C52][C53] 29–44 [C54] 76–99 [C70][C71][C72] [C03] 24–35

N2 06 每行六个分数最大变化的第 99 百分位为 25 单位，观测最大为 575 单位。两个分数反向变化时，间距变化可达单个上限的两倍。约 34 单位的标记档不能当安全线。首选变动、前 30 帧坐标异常和 60 帧诊断分列。全长诊断或换首选涉及 11 窗，按前 30 帧原表的更小坐标线或换首选为 10 窗，不能互换分母。[C03] 28、34–35 [C53] 29–33 [C51] 89、126–139

**二、距离集中不等于收益集中。** 9 个换首选窗占逐窗最大替换轨迹距离总和的 99.46% [C87]。先对这 9 窗分别取换首选行的最大值，再证每窗未换首选行的距离上限均小于这些最大值中的最小值。这补上了只取变化行时需要的比较。结果说明上界由少数窗支配，不能说实际收益也如此。[C79] 12–14 [C55] 2–7 [C02][C03] 31–34 [C54] 90–99 [N01]

**三、数值上界不能直接变成迁移比误差。** 同窗同菜单同真值，令 D 为原生损失减替换损失，H 为全部合法替换收益与 0 的最大值。正收益并列按槽号、再按换入 ID 的 UTF-8 字节序，无正收益则弃权。若零幅复放下的原生轨迹偏移为 d₀，替换轨迹偏移为 dᵢ，每个距离均取前 30 帧平均欧氏距离，则每窗 |H′−H| ≤ d₀ + maxᵢ dᵢ。空菜单时两边 H 都取 0。对本次 N2 06 全体 5,858 窗，右侧均值约 0.201 mm [C88]。它是这个版本对、这个支持集的确定性上界，不是未来运行的底噪估计，也不是正幅效应。[C14] 149–165 [C59] 141–147、223–236 [C57] 35–37 [C58] 207–211、394–395 [C03] 25 [N01]

登记中 R 用 B 原赢家在扰动后 B 的有符号收益均值除以目标 H̄′。T 用另外两颗的原赢家在原 B 兑现，各除 H̄ 后平均。T′ 对应同一扰动目标。WOMD 场景等权，先聚合再除。若只改变目标端且来源动作固定，同一上界 e 也约束分子变化。对比值 r，只有原分母 h 大于 e 时，才能直接写出 |r′−r| ≤ e(1+|r|)/(h−e)。若来源也改变，极小扰动可换赢家，目标收益差可大。S 或 S′ 还要处理 1−T 或 1−T′ 接近 0 的放大。仅有零均值假定也推不出随机分母比值的偏移方向。若仅分子是固定的正数，分母取两个等概率正值，因倒数函数严格凸，分母波动反而会抬高比值期望。若分子与分母同幅同比例波动，比值不变。[C56] 53–59、93–94、114 [C57] 35–37 [C58] 207–211、394–395 [N01]

**取舍。** 保留 N1 08 和 N2 06 原判。N2 07、08 缺测。243 机钟 10:58 仅见 F1、F2 各自检查通过、Z1 启动，四遍一致待联合结果。严格复放成功只能覆盖已测窗口和该配置。N1 08 的实际窗均距离上界约 0.000944 mm [C89]，不应继续用早先的粗界代表本次实测。后续抽约百窗可作验证，不能认证全量。先不加新通过线，不把约 591 作业小时当实测或占卡承诺。合同倍数描述前向数。T1 的环境证据、正控和访问资格独立解决，不能用 V 失败否定主账，也不能由严格复放补写历史环境。[C61] 9–18 [C69] 5–16 [C60] 10–16 [C07] 76、101–106 [C01] 42–55 [N01]

## 5　两条 nuPlan 线及交接边界

- 142 的 MTR nuPlan 07 有第 40 轮末记录，08 a0002 在 GPU1 从第 1 轮、步 0、批 0 开始，已有步 1,256 的原始记录。这与 139 的 WOMD 08 是两项工作。[C62] 9–17、30–37
- 241 的 Wayformer P_diff 替身两次 CUDA 交接字节相同，第二段 56 字段与 CPU 一致。第四段权重有差异，替身 1,915 窗的五分位及三个选窗档成员未变。保留新设备绑定和独立第 13 项。训练样本的跨机集合差异支持固定构建主机，不能拿来证明留出已等价，亦不能把替身结果当成真实留出通过。[C31] 30–39 [C63] 23–39、46–59 [C64] 10–13
- 交接件所问 241 补充指令与原委托和科研（10）发送回执对应。给科研（11）的文件由用户转发，本轮未查到其独立发送回执，不能据发送给科研（10）的记录推认。此前 a03 交还的现场快照已经过期。[C65][C66] 1–3 [C78] 9–18 [C75] 10–15
- 核查范围为交接、台账末段、关键代码、冻结文本、获准汇总及服务器行政记录。对台账补记做了重点抽核，未逐条重做历史各轮，也未改写台账。未读真值、标签、私表或受限逐窗预测，未重开联合汇总，未启动、停止或变更任何实验。本次未发出执行指令。[C01][C67] 17–35 [C68] 3–10 [N01]

## 证据索引与复算依据

```claims
C01 | sha | T5\cl_mainline_handback_codex_20261220\HANDBACK_TO_CODEX_MAINLINE_20261220.md | 354d7c25630bca2d3959b33cadbd25ec31c8616410e8a48a5da59d2edba901a9
C02 | sha | T5\cl_mainline_review_handback_20261220\verify.py | d6a4edbecccc414a27f37c131a40b440794a3804374d93de80e7fedc7ea8e82f
C03 | sha | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 5424ebe38fda90cb16cdc7714e6f12b87cd1d9fa76ff355e703282fd3e24fee8
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10074_10.4.42.241\stdout.txt | 0e68d2e6d0cf2108237a86fac70ecafbeab6fdee54f52d9f65de237ec1893831
C05 | sha | T5\cl_mainline_review_handback_20261220\K6LIVE.txt | 715252e0d658960605c72fa504961aa33e3d65551bd0e5e15500bf5040ef7fa3
C06 | sha | T5\cl1329_keyan11\OWNER_RULING_K6_A03_20261219.txt | c0881f690d2e2fe5b96ec958ee51f45275b9268505e10339426a84782632a68a
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl1329_keyan11\newnum\a03\t1_r1\T1_A03.txt | 34016080e59a53159c45d61621ee765f6a7d6b888e942bf43fc00d9b3ef836d6
C09 | sha | T5\cl1329_keyan11\newnum\a03\t1_r1\main.py | 44978cb4337e570997f69d50c4fc7d1264054f9bc8c85a84aeb101562d58e693
C10 | sha | T5\cl1329_keyan11\t1_29\out_01\LAYOUT29_CHECK.txt | 8eac9492ee36410f5c7b1cc6310819d64a86d558108820de92ee817ae2be7bd0
C11 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C12 | sha | T5\cl1329_keyan11\da29\r2\t1_receiver29.py | 4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f
C13 | sha | T5\cl1329_keyan11\newnum\a03\xreview\DISPOSITION_K6_A03_01.txt | 7ff9d9bd46b7067b0d78a79f01baba31e4148c7efe6c249c1df5bca22363e8bb
C14 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C15 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C16 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C17 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C18 | sha | T5\cl1329_keyan11\newnum\a03\r2\numeric_a03\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C19 | sha | T5\cl1329_keyan11\newnum\a03\A02_SEGMENTS_01.txt | 5e83821eb5c9877c04eea500fdf95a3a7cbb77f7f5639e90907b2902d4f64803
C20 | sha | T5\cl1329_keyan11\k6sim\records\trainstep_118_02.out | a7ba51bb013d71a86ae6d437453798ef5175047b7b331aa7837aabe616ad1f0d
C21 | sha | T5\cl_mainline_review_handback_20261220\ADMIN_139.txt | ad04315858d742ece37c2f3d28db105b2c3bfdc21c4512adeba4ab169bfcc54e
C22 | sha | T5\cl_mainline_review_handback_20261220\HOLD_139.txt | 1c6c6ce71efa444943e2566fc1ff3f2f488de856a342450f264d374faddb43be
C23 | sha | T5\cl_mainline_review_handback_20261220\META_139.txt | f9a492e79183d3360a746c5062416d0866d19f14076083eca35459b87a970bc1
C24 | sha | T5\cl_mainline_review_handback_20261220\ENV139.txt | 1f8e04d2f5d6743f437cf98a7da19f2620118d81e7f6887976a7882e030bbd13
C25 | sha | T5\cl_mainline_review_handback_20261220\LIB139.txt | 1ec25579d5f4854d21a24cb0f67f1c9b84587f6efefd8b48015255f7ffe834be
C26 | sha | T5\cl_mainline_review_handback_20261220\LIBMATCH139.txt | ad2d70ce45805e0a9ad1a5050b4617a504920a66d54b2d61560d97952ac9fa0e
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\evidence.py | 120539a14db387ea96319dbef649fd975af1565b13d9a1d5cbd0d70f7bf8c44f
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\pair139.py | ca2f9dabad30ae15b24dbcf6fe9e8a77ae77ad8f058cde0fd952d0afc144e847
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\OWNER_139_CL1311.txt | 102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C31 | sha | T5\cl_mainline_review_handback_20261220\ADMIN_241.txt | 1a9ceef98db27873d2d1d14e4398c52adc141fe44213678986b9abcc0f32ea7e
C32 | sha | T5\cl1329_keyan11\OWNER_RULING_20261219_1404.txt | 05b0528624e8a7f7c3ee4adc69c3defc65d3b77e0d0a302b2596af6a351f20c6
C33 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C35 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C36 | sha | T5\cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md | 9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07
C37 | sha | T5\cl1329_keyan11\hp07\a05\ACCESS_LEDGER_HP07_A05_JOINT_SUMMARY.txt | c2a05d4b34d2fd5ee6dfbf84bdc03759cd3742e1fe762de5edfdb1e049836319
C38 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10072_10.4.42.241\stdout.txt | 7197c4374851397090b857e635dd7c8cb683c4c93598ab9c01c705c6a9da25e6
C39 | sha | T5\cl1329_keyan11\OWNER_RULING_HP07_A05_20261219.txt | 0b4e0e47b8ce3954847cb97e57fbfb92e7c5b9c9f8ff861f400090dc8c91f27c
C40 | sha | T5\cl1329_keyan11\OWNER_RULING_HP07_A05_SUMMARY_20261220_02.txt | 9e5f07b72523b1e9b7078db0187de7563f5dd077ec3eb1b7437250c38166833d
C41 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1306_keyan10\auto\core\bounds.py | a35e8f4040eea376da33bd30395ca3ca4bbd523c546e5feea96b49ce9103b9d6
C42 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1306_keyan10\auto\core\observe.py | dd1e1b284a8d2fcc55687a510dba9fd47ffc5a863004b168b8d1e439023a342e
C43 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1307_hp_heldout\parent_r2.py | 51708403cf07ee0e3f0775954d8424ce0348715e2586f632cce32e3e3137d858
C44 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1306_keyan10\auto\core\split29.py | adf92143ea904f79019036cdf4b802ecf57621d154285e4c682117b5fc91e2c0
C45 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C46 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C47 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C48 | sha | T5\cl1301_keyan10_mainlines\autobot\DRAFT_CL1301_TWO_BANDS_r2.md | 2e676bb804fd04ac9be4672bdca1a471768f4cf8b9f9c41d947f21656dd1959f
C49 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C50 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C51 | sha | T5\cl1329_keyan11\TABLES243_SECTION_KEYAN11_20261220.md | d5ce83147ba550af61c7695e8c31edea9ae01b59f3a7e02cf46356155957d275
C52 | sha | T5\cl1329_keyan11\ndp243\fourwin\result\tables\tables.json | bd8f351c848351e3ac39d39ab743825c9940f2d2ea89d101caab2c5f5edf1f53
C53 | sha | T5\cl1329_keyan11\ndp243\fourwin\tables4.py | 62d48fc6861fd0e7bec32a0c4f35f31fefeda9e9761ad12456d9dc1ecb33aa78
C54 | sha | T5\cl1329_keyan11\ndp243\tables2\tables5.py | 0fe20486e82d639f422a07a7f41e7403c59c77f70297b6919c39a816b07cf6b3
C55 | sha | T5\cl1329_keyan11\ndp243\tables2\result\DERIVED_02.json | 95e047d52ddfe60e4f13bf7300fd8c26dbec97af9d10235c5c31f36721fef276
C56 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C57 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C58 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C59 | sha | T5\cl168_cross_seed_s2_s3\cl168_cross.py | ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902
C60 | sha | T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md | 2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012
C61 | sha | T5\cl_mainline_review_handback_20261220\STATUS243.txt | 5adbf10ed5fe48a7c5eb7d2d4e2b3af1ae3f19c422c8a0b6c83fa68e37b21eba
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_gpu1_restart_20261219\records\READ_after_arm_02.txt | 501a0d455e4737fbddee39ad2781d55e9e906e15b1fb9a42d6f02b6eaf9d5b4b
C63 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | e4c82227e6d73d0d56110c632431a171a8162e089cbab0a7e7ddae2fd1fdd63b
C64 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | dbc79cecaefe0dc10d3d3f35a6f5c1c10ac059e421f509b62e17b095fd7d2ce9
C65 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\OWNER_241.txt | ca45c1f68d43535639373861d8b50f937808e4e93fd77615d23ddaf86cb9bcbf
C66 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\SENT_KEYAN10_241.txt | 75abd3b65788cc148c6bf6f90a3b44cad59528e354ab8c0f014543d93fe34b15
C67 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\BACKFILL_RECORD_20261219.md | 98d2e01476e961dd60601490c87316e6e52e35bebffa1c2eb35d45c046b3c4ab
C68 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_RECORD_F_20261219.md | 910e48a089c8c87248c8394fd252033e727291d41a0d44cd8043c99cccad776f
C69 | sha | T5\cl1329_keyan11\ndp243\tables2\ACCEPTANCE_PLAN_TEN243_20261220.md | 4624aed246768acc22f8d0a28ba252f8d01b095e0f2c82441454b435fad7e7b0
C70 | sha | T5\cl1329_keyan11\ndp243\tables2\result\out\ledger_20261006.json | ab494b1a49396c937e649c60b99f0495f20b9116973a71bd0ceb34abcfe0ca10
C71 | sha | T5\cl1329_keyan11\ndp243\tables2\result\out\ledger_20261007.json | 549d1a985bd014af0b416fc43560642427ee8dd3ab4a430335b9c800d68a6dc8
C72 | sha | T5\cl1329_keyan11\ndp243\tables2\result\out\ledger_20261008.json | 79cb0751f92db1c723f3268edc13ba06d82759e9c5a1380f361eb36355b2a2ac
C73 | sha | T5\cl_mainline_review_handback_20261220\LIBSCOPE139.txt | ad1419b43bd3b84f137e34694a2abf6129dfb0aab53f2d8bb2ffbb3e528960c4
C74 | sha | T5\cl1329_keyan11\newnum\a03\xreview\REVIEW_K6_A03_GPT.md | 0bc9e6dc53b8cff204672672a7cc46b8cdef65724ee6a92e8c932e5cff2fbf68
C75 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10054_10.4.42.241\stdout.txt | c84e4594841849310d956b2e83dbe8283a750dc93d7933b8be8ddaf65ea2701e
C76 | sha | T5\cl1329_keyan11\newnum\a03\t1_r1\link18.py | 77fecfcd2d7110bde836f58f82515975aab727dc266d00e12bba43134cc6fbb9
C77 | sha | T5\cl1329_keyan11\REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md | 080945591fafa451076285b967d41a896a06d37528d6c27a1218b86b339b2c33
C78 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\SUPP_KEYAN11_241_DENSE_MTR_20261219_r2.md | d318e7b4bb199411e2fdd15b39b1bf84453f92fe2f20d52a0fff66cf3cfcb3b1
C79 | sha | T5\cl1329_keyan11\ndp243\tables2\section5_02.py | aec8b11a0f11610129e8b3792ce039b99cc4bb7395f9638a3f76826b31448662
C80 | sha | T5\cl1329_keyan11\hp07\view_a05_r3\guest\cl1306_keyan10\auto\core\policy.py | c17cbf51d250a83f20bc22509c549711a8c96739f43eaffabae25b7f7dc849b8
C81 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 18 |  G (\S+) choice | 1225.92 | point | single
C82 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 6 | (\S+)$ | 0.01414 | exact | pooled
C83 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 7 | (\S+)$ | 0.01418 | exact | pooled
C84 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 13 | delta (\S+)$ | 0.44% | point | pooled
C85 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 14 | historical W2 (\S+)  | +3.794 | point | pooled
C86 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 14 | main=delta (\S+)$ | -0.609 | point | pooled
C87 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 33 | percent (\S+)$ | 99.46% | point | single
C88 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 25 | bound (\S+) windows | 0.201 | point | single
C89 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 27 | mean (\S+)$ | 0.000944 | point | single
N02 | nonvalue | .2 | 共享库文件名的版本后缀，见 C25 第 30 行
N01 | nocode | 本次审阅的边界、逻辑推导、建议与有条件的时间推断
```
