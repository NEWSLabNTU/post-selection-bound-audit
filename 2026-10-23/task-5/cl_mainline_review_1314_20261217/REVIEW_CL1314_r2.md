# CL1314 独立复核 r2｜哪些工作能提前拿到第二、第三个模型的结果
Tier 1 - 若把核验完成当成科学结果，会误判论文证据。可从原回执、代码与本次采样复算。
Action: none

2026-12-17 台北。依据 research-core 与 research-analysis 复核本机交付和六机只读状态。本件供负责人判断，未签发操作、联系执行方或改变作业。未接触逐窗输入、真值、标签、封存内容，未复跑实验。云端沿用交付方说明。[C49][C50][C02]

**结论**　WF9 与 HP-M 各解决了一个真实问题。前者确认九个原生异常，后者把最大片约束到 41.48 MB。两者都未产生策略收益。Wayformer WOMD 仍最有希望先提供第二模型证据。现在优先做通首读的资格来源和汇总出口，同时为 DenseTNT 的 08 补空间。241 还要安排主存，单看卡上可用显存会高估并行能力。[C01] 9、21–28、32–38、48–52，[C04] 10–22、37

| 先做什么 | 本次判断和交付标准 |
|---|---|
| Wayformer WOMD | 把首读父进程接到真实来源，先在不接触标签的范围内完成身份、投影、独算及失败保留的准备。三读规则一起锁定，首读不等噪声或展示曲线出数。满足原调序条件就先做 WF-O，首读另获准再实行。[C05] 18–35，[C06] 164–170，[C07] 27–35 |
| AutoBot 多对象留出 | HP-M 已结清，H 仍未开。现在按阶段合计真实主存峰值、限额和隔离，记录从 H 到前向能否连续完成。不要再查分片大小。与 Wayformer 并行准备，实际重叠看资源。[C05] 45–51，[C31] 1–17，[C32] 34–43 |
| DenseTNT WOMD | 放卡且原任务收齐后，按本次盘量优先 B2，再接 B1 的 06、07。现在处理 08 的空间，未解决前不承诺整套收货。B3、B4 继续沿原许可准备。[C05] 37–43，[C04] 30–40 |
| MTR WOMD | 241 的 06 和 139 的 07 已在并行。139 上 07 收齐且排除共同问题后接 08，无需等待 06。先备齐训练校正及原终态收货，当前不建议分拆两臂或另启共卡。[C05] 53–57，[C43] 9–28，[C04] 20–29 |

## 一、先查论文能得到什么

**WF9 已完成。** 本机总报和压缩包摘要与交付吻合。总报 60 项、三读稿 32 项、索引 143 项、包内 23 件均匹配。候选 67 件逐项相符，其中 59 件 Python。WF9 的行政原件绑定六份记录，子进程、外层和 SSH 都退出 0，9 项输入对应 9 项指定异常，评分读取 0，下游未开放。00:19:28–00:19:35 有效。未打开受限逐窗异常件。[C03] 14–54，[C04] 1–10，[C08] 3–41，[C09] 1–4，[C56] 1–3、64–66

**九窗异常和总体资格分别核。** CL1177 确认九窗来源身份，WF9 补本构建指定异常。若授权首读确认筛前合格 5,867 窗，9 / 5,867 约 0.153%，在原 1% 规则内，扣除后为 5,858。仍须另报实际合格数、评分数和有标注数，不能用缓存数量倒推资格。缺标与已标注空集在新版 WF 分支已区分。[C21] 13–23，[C10] 9–19，[C06] 17–19，[C55] 5–35，[C26] 34–42，[C13] 158–170，[C58] 30–36

### 本次从实际调用发现的两处缺口

**1．有效性信息从哪里来，决定首读能否顺利开始。** [C07] 17、29 已说明资格和现场接入待办。下面把它定位到具体调用。

| 位置 | 逐项对照 |
|---|---|
| 预核路径 | ingress_r3.prelabel → Source.census → claim_metadata_only_once → physical.census → wf_roster → census_wf。第一步在三颗非标签核验期间。后面要求每条 valid 至少 51 项，且 21–50 帧全有效。[C12] 48–59，[C13] 26–32，[C14] 55–86，[C52] 14–22，[C15] 15–28 |
| 现有证据 | 新 native_link 在 67 件之外，接口从调用方接收 valid。WF9 明确未核未来有效性。CL250 转换身份只给当前有效和历史计数，候选清单筛第 20 帧。67 件中查到调用，未查到该父端方法的定义或覆盖全体的获准掩码来源。不能据此认定外部原域没有旧证。[C17] 16–48，[C54] 1–12，[C10] 17–19，[C18] 53–57，[C19] 155–181，[C04] 5–7 |
| 可复用的实现 | 原 AutoBot 扫描在每颗同一遍内先核身份、再取有效位，仅对缓存命中且有效者取目标。现候选 NativeProvider 对未缓存九项要求只传有效位，成功窗才取目标。[C20] 285–319，[C16] 13–53，[C13] 125–158 |

**建议直接处理。** 先核原域是否已有同版、用途允许、独立绑定的资格记录。若有，复用并按冻结在授权读内核定。若没有，把预核限于全集身份、异常、F/O 及顺序，最终资格放到各颗正式预记后的同一遍读取，在任何打分和统计前核全体。九项只交所需有效性，不重演异常，不构造全真掩码。两个阶段对同一场景的索引映射须一致。授权覆盖范围与实际路径一起写进原定首读申请，唯有与冻结冲突才另提。不得以“元数据”为由提前取未来值。[C06] 17–18、164–170，[C51] 21–29，[C05] 31–35、71

**2．三项次要描述量的最终出口未查全。** 训练登记及 v0.6 明列 minADE6、Top-1 FDE、minFDE6，均为 3 秒描述量。现有 native.losses 算了六路最小 ADE、首选末帧欧距，paired_r3 复核逐模态 ADE。查 67 件清单、主算与独算的汇总字段和 #12b 后，未查到六路末帧欧距取最小的完整路径，也未确认三列如何进入可交付表。#12b 在三个时点算纵向带符号误差，无法替代二维 FDE。[C22] 70–76，[C06] 194，[C11] 1–67，[C04] 5–9，[C15] 39–66、80–89，[C23] 12–29，[C24] 79–97，[C25] 22–39，[C29] 142–163、201–219

建议在今后首读获准后的同一数据流中直接复用六路和已选动作。第 30 帧二维欧距按概率首选取一项、按六路取最小，沿用 ADE 已选动作，不按 FDE 重选。若另有已绑定实现，指出现成出口即可。只补缺项，不升格为门、不开第二遍，不拖住 WF-O。首读前把受限投影与验收事实一起核清，超范围则留缺说明。[C06] 194，[C22] 72–76，[C07] 29，[C63] 43–56、97–117

### 主句如何读

- 按同颗、同窗、同折、同支持，以 ADE 降低为正，负值照报。B 为评估校准相对原生，W3 为训练校准相对原生。W4 为 N6 相对评估校准，W2 为 S 相对 N6。两者相加是 W1。S 相对原生是 B＋W4＋W2。两套总量、B−W3 及差值都用配对重抽。按相同折与种子核准主量和配对附表。训练件按颗过门后用，主读至少两颗通过才做合并判读。一颗只报该颗，零颗留门结果。过门本身不代表换对象有增量。[C06] 19、64–73、84–98、100–117，[C53] 102–125，[C29] 165–205，[C61] 25–47
- 人工组 0.129209 mm 的 W2 与同窗相对均匀替换至少约 61.395 mm 的优势可以同时成立。后者为本构造的解析下界。真实结果若 W2 小，只能先说两策略平均差小，不能据此证明策略不会挑对象，也不能推出所有策略均无收益。事后上界、实际可用修正和选择增量须分列。收益集中性与同窗均匀替换继续限既有获准输出，无新读取。[C57] 1–7，[C46] 20–39，[C04] 14，[C05] 61–71

## 二、241 同时要算 GPU 和主存

**HP-M 数字复核相符。** 两层退出 0，三颗各 4,817 件，最大 41,478,758 B。未压缩每动作至少 7,233 B，单窗至多 5,734 行。原分片和一份轨迹临时副本合计至多 82,957,516 B。三颗选列数组 71,801,520 B。按基底 74,832,956,439 B，算一组双缓冲为 74,987,715,475 B，三组并存为 75,153,630,507 B。后者只是压力情景，仍缺库、模型、解包、通信、其他分配和隔离证据。[C31] 1–17，[C33] 1，[C32] 22–41，[C34] 80–106、162–168，[C59] 6–12，[C03] 55–63，[C04] 11

**首读单颗的部分同时存活数组。** 下表按候选代码推算逻辑字节。镜像随主算入队，主算先保留全部窗口，过门才用独算消费镜像。未假定三颗同时读。[C27] 37–78，[C30] 27–42，[C26] 26–53

| 量 | 公式 | 字节 |
|---|---|---:|
| 独算镜像中的六路、概率和首选 | 3,150,786 × (6×30×2×4＋6×4＋2) [C27] 46–55，[C15] 42–59 | 4,619,052,276 |
| 主算首选轨迹 | 3,150,786 × 30×2×8 [C15] 10–13、57–59、88–89 | 1,512,377,280 |
| 场景重抽索引 | 20,000 × 5,858 × 8 [C28] 146–152，[C29] 14–21 | 937,280,000 |
| 部分合计 | 不含 Python 对象、工作区等 [C03] 64–70，[C04] 12–13 | **7,068,709,556** |

00:46、00:51、00:53，241 可用主存分别为 81.913、81.942、81.990 GB。HP07 三组情景与上表相加约 82.222 GB，比第三次可用量多 0.232 GB。当前 06 的常驻匿名内存约 1.94 GB，退出后要重新实测。HP07 的最紧阶段也未必与首读重合。该比较表明不能预先承诺并跑，没有证明放卡时必然不足。用实际可用量扣除同时存活的增量，同一进程已占部分只计一次。若扣除并发开销后仍满足两边的实际需求就并行，否则错开高峰，优先让 HP07 连续执行。不据此缩菜单或降低数值精度。[C02] 28–67、151–196、250–296，[C04] 12–20，[C35] 11、25–33，[C05] 35、51

**接卡顺序已足够明确。** 06 完整收货、科学验收并实际释放后，在 H 或 O 任一预记前判断。都能启动且 Wayformer 只剩 O 依赖就先 O，回读后直接交卡，不等审批。HP07 未就绪且空档覆盖 O 全程也可先做 O。否则 HP07 就绪就先接。O 三颗共 445,404 个动作，0.182 卡时只算前向，末槽与 S0 同输入只做数值参照。放卡前办完非 O 事项可以避免让它排在 30.38–56.88 卡时之后。[C05] 18–35，[C45] 70–85，[C62] 16–20，[C06] 33

HP07 仍按同一父端三颗 CPU 核验后逐颗放权重。全菜单 O、U 各 9,446,433 行，重选最多再 36,729 行。分开看历史复原、摆放变化、组合重选和收益偏移界。多对象正式主比较 S_k−N6 与相对单次的 S_k−S 待 Q6。无标签结果不能裁定真实收益或双带。[C05] 51，[C01] 48–52，[C32] 41

## 三、118 的 08 需要新增空间，06、07 可以先做

原 23:50:02 两盘共 102,899,589,120 B。按原末批方案、B2 扣 896,234,890 B、整窗宽度和回执边界，复得 29,333,348 B，原报告当时的算术成立。00:53:25 两盘为 40,989,011,968 和 59,294,552,064 B，总量下降 2,616,025,088 B。未查到下降原因，不将其认作可迁文件。[C02] 298–309，[C36] 1–21，[C38] 29–85，[C04] 30、37

| 沿用原预算的情形 | 本次现场合计净额，正数为可覆盖的差额 |
|---|---:|
| 普通 B1 三颗并预扣 B2 [C04] 30、37 | −4.633 GB |
| B2 先行，含 B1 包及 06、07 [C04] 30、37 | **＋14.699 GB** |
| 前两颗保留，08 满足条件用 25/15 GB 并计最低竞争写入，B2 按完整预扣 [C04] 30、37 | **−2.587 GB** |
| 同上，B2 仅按训练件及包 646,410,240 B 举例 [C36] 23–33，[C04] 37 | −2.337 GB |

以上为合计推算，GB 按十进制。按完整预扣，前两颗每颗在首盘可分 0–892,120 行，按现算法目标约 263,423 行，第二盘约 3,035,831 行。公式为逐盘可用量扣包、训练、30/15 GB、512 MB 和两份 5,858×4,095 B 后除以 2×5,845 向下取整，再按两盘容量差取中点。实际逐窗切分仍看原程序。B2 收齐后以新盘量算，不重复扣。[C03] 112–133，[C04] 30–39，[C38] 51–68，[C39] 53–95，[C40] 14–68

**建议**　先在已有范围迁移确认不用且有可核副本的冷数据，优先保留 NVMe 上的活跃输入。上轮释放已算入本次快照。以补上约 2.59 GB 加实际新增写入为当前目标，不外推原单件删除许可。原 288 片、总检、退出和两卡释放核完后，先做能做的批次。B1 三颗与 B2 全收才按既定私人 Lab Drive 进 B3，三颗接收回读完成接 B4。不能靠提前转走未验收账解决 08，正式切源和读数仍待原决定。[C05] 39–43，[C37] 5–13，[C01] 56–62

## 四、按真实完成条件看服务器

以下估计均按台北时钟，采用最后样本和原排程假设。采样时刻见 [C02]。139 自报时钟慢约 218 秒，按 PC 时间及进程已用秒数换算。短时速率受窗口大小、共卡和读写影响，推算无法给出正式出表时刻。[C41] 1–12，[C42] 53–75，[C60] 17–24，[C03] 72–134

| 资源 | 现场与条件性预计 |
|---|---|
| 241 GPU0，MTR WOMD 06 | 00:53 C 已提交 3,214 窗、1,780,815 动作。与另一进程共卡。首个新窗提交后累计 6.52 动作/秒，估 12/19 11:14 完算，假设收尾两小时约 13:14。三次相近观察的收齐估计在 13:14–13:50 之间，仅反映速度变化。WF-O 若先做，按末次样本约 13:24 完算。若后做约 12/20 19:47 或 12/21 22:17。均另计 H、装载、交卡及未实测读写。[C02] 250–296，[C04] 15–22 |
| 139 GPU0，MTR WOMD 07、08 | 00:53 F 5,858 窗、3,150,786 动作，生产及回读退出 0。C 354 窗、212,062 动作，约 29.15 动作/秒。未见 08 目标目录或其他计算 PID。按 07 收尾 2 小时、交接 0.25、08 F 1.855、回读 0.5、C 同速再收尾 2，估 12/18 06:53、12/19 17:31 收齐。NVMe 仅约 10.94 GB 可用，08 按原同机选择器，保留 07 两根。[C02] 226–248，[C04] 23–25，[C43] 9–12 |
| 118 双卡，DenseTNT | 00:53 按前缀合计 208/288，06、07 各 96 片及总检退出 0，08 有 16 片。最近四、六个间隔外推约 12/17 12:15–12:35 完算。若无等候、按理想 14.39 小时，约 12/18 02:39–02:59 到生产端。这一情景要求盘量先解决，另计额外读写、核验和交接。[C02] 298–323，[C04] 37–40，[C05] 39，[C47] 6–7 |
| 142、133、243 | 00:46–00:47，142 GPU0 MIG 已用 1 MiB、GPU1 仍见 2751054。133 有三个 CarlaUE4 进程。243 三个计算进程。仅据本次设备采样无法确认训练轮次或 NDPNet 最新分片。MTR nuPlan 07 自然训练，08 不恢复，Wayformer nuPlan 延续原安排。NDPNet 的 V 和无噪声准入分开，133 不拆科学比较两臂。AutoBot 多对象 WOMD 结项。[C02] 97–125，[C05] 57，[C01] 26–28 |

**139 共卡的价值有变化。** 按 2 小时准备、同等吞吐保留率、其他代价不变的假设，各保留 45%、50%、60% 时，三颗一起收齐分别晚 2.92 小时、早 2.75 小时、早 4.30 小时。按 241 必须在 O 与 HP07 后接训练校正 a02 的现行顺序，中速假设的训练前向也要到 12/20 20:44，另计配对、独算和验收。三种情景对含训练主表均提前 0 小时。原结论仍成立，时间差已更新。若训练依赖提前或 139 明显降速，再评估。07、08 各看三类超线边际与并集，核次序、集合及 A、W。06 另查原 32 窗与明细覆盖。[C04] 20–29，[C41] 13–24，[C43] 16–28，[C44] 11–29，[C05] 55–56

## 五、负责人现在要决定什么

**暂无新增裁定。** 下次优先收 Wayformer 第一读的真实就绪情况，尤其是有效性信息来源、实际接入和最终汇总。内部差异随同一份首读申请处理。其余只在需新访问、正式评分、改冻结、切源或变更已定顺序时再单列。已核九窗、HP-M、六件私表和人工正控都不重做。第二、第三个模型只按正式验收结果认定。[C05] 31–35、69–73，[C07] 29–35，[C48] 1–4

本次已在 T5 用 Python 运行 recheck.py，完整调用、结果、采样命令及时间见 [C04] 1–40、[C02]。统计为行政汇总上的确定性运算。所有文件引用在文末给出 T5 相对路径与 SHA-256。r2 在容量表各行补齐本地证据引用，数值与建议未变。

```claims
C01 | sha | T5\cl1314_keyan10\SUMMARY_CL1314.md | ac6768aafdd80241cebb27c033a00a238f33166a47aaa73093debafefe2b1389
C02 | sha | T5\cl_mainline_review_1314_20261217\OBS_CL1314.txt | 69ccfb64849065ac8a7b35980cadbdb80b3942d3e6168d46b57018b09ddb9501
C03 | sha | T5\cl_mainline_review_1314_20261217\recheck.py | 4e61aea1661dd780dc8cc340618e61f168672bc7918dc9ea5c1a13f4c0370c4b
C04 | sha | T5\cl_mainline_review_1314_20261217\CALC_CL1314.txt | e00883535a7be219fdff2c6af4828e12e6b79809dbbded8cd44291b230aa1a90
C05 | sha | T5\cl_mainline_next_after1313_20261216\NEXT_KEYAN10_AFTER_CL1313.md | 0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be
C06 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C07 | sha | T5\cl1314_keyan10\READS_CL1314.md | 30f08b574259a731bc39365ed61ee67b01b9cb4f29656670667fe1851b438bd1
C08 | sha | T5\cl1314_wf9_parent\RECEIPT_WF9_9654.json | 7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5
C09 | sha | T5\cl1314_keyan10\WF9_CHECK.txt | 4673c4b00c7bcb161f421b9f4c5292b352f3f78e370d15c2ad35e73e9a3554df
C10 | sha | T5\cl1314_keyan10\REQUEST_WF9_CL1314_r2.md | 2155f9d6c02a52fe668fd76f3f9d06e4837644cb07d98a7c40b3500e0229de10
C11 | sha | T5\cl1314_keyan10\r4\READS.tsv | 299b71b5e64ee7fa46c7e23ffe38e986b5e323a643b1edcfbb110241690d2f9e
C12 | sha | T5\cl1313_keyan10\wf\ingress_r3.py | ed0c07e0ffd2714503b7f9a2905e1172c020ef400ee61629b824d2859c3f7672
C13 | sha | T5\cl1314_wf_first\adapter.py | 949f6c01f6fe6365a69bec84df9c506ba635ac7056f1fbee95d770a8ce6da2e0
C14 | sha | T5\cl1314_wf_first\physical.py | 735c5313850c52da7639efcc8f2eb37916d08259a2587f3c5f794e934f9ec5ed
C15 | sha | T5\cl1313_keyan10\wf\readers39\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C16 | sha | T5\cl1314_wf_first\native_provider.py | fbec39a24f773a8f36ce4525bb1afcf665c896b223c5cfad765ae4d4f18632d1
C17 | sha | T5\cl1314_keyan10\r4\native_link.py | ecea6deab3b3f44ba2163aac5762ae75aa4f14d6f256a6fe77beb2a406722183
C18 | sha | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | c8a74f2954d0fb950b0958fed2063312a72b48402bacb9fa5841cdc1d1f48e46
C19 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C20 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C21 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C22 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\registration\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C23 | sha | T5\cl1314_keyan10\r2\paired_r3.py | 5f168bec65c039d82f2981c1445d0980ddfe68430c9332ae1c6b90ab4d8a0839
C24 | sha | T5\cl1314_wf_first\proposed\items18_k31.py | 1a881f3f1117854b082de130fec5ac4460bfb60b8da18a5f060f2ddaa2e17767
C25 | sha | T5\cl1313_keyan10\wf\profile_eval.py | 4598fe459155f6ade67ffdc0c72e5835f667edeb95dbeeeaad38e69213fd31bb
C26 | sha | T5\cl1314_keyan10\r2\main.py | 5fdabb7bb3e884e54814bedd02541a13a48ba9e2e914a2771a4ae0d95920da5a
C27 | sha | T5\cl1312_keyan10\wf\inputs.py | 9d8b81dc58efa02d2c655225d771a08e38bfc26b32a1c427b5322ed64cf2db67
C28 | sha | T5\cl1313_keyan10\wf\readers39\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C29 | sha | T5\cl1314_keyan10\r2\parent.py | 63dd0e483258cddf71ec9dfe8aa0dfb14b0ec61d03c777554c18ea292fccd448
C30 | sha | T5\cl1313_keyan10\wf\readers39\three.py | 27c47f2a91b29cae433552805286cf4b5cbb66f22a1cf1c0f4d445cdf1183afc
C31 | sha | T5\cl1314_hp_origin\HP-M-CL1314-a01.exit.json | 4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a
C32 | sha | T5\cl1314_hp_origin\HANDOFF_CL1314.md | 0496ff1a0e3c19d32f6f3de2dec4079cd3d2c2b107213b7666704ab098d64b91
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9652_10.4.42.241\stdout.txt | d7854835ce0fd2508efc5536cb49ab2eab6381ee26842617cb4f77472382e60e
C34 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C35 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\space.txt | 034eff03ef396a60d4d3108f68985ef8466ce0ac0e3d4c3596775c52601718d3
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\REPORT_CL1314_DENSE.md | 805ee2d2227588d8630822f617578836773c4febad6e675ccabe0c64766a8aaf
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\capacity14.py | d8b3a7c70d602d7e76bb421884779754a4371d471b9e4af5305181f4e7cf8afd
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\b1_conditional\package\floor08.py | 97c91ef24280aebb553c3e34594c773b6402327eee30f97aa0033a11fd4a6250
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\b1_conditional\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C41 | sha | T5\cl1314_keyan10\TIMING.txt | fca0449f79510c7ffea9d618636d3f985e9b718237c216e682c22a8a8f1a5387
C42 | sha | T5\cl1314_keyan10\work\timing.py | f87f074df9d34be74a1c22cf55f7259a6f635a0a8df85c5a068479722be99c2b
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1314_mt\REPORT_CL1314_r2.md | 17fe0d62b2d3932faffa549fbeef5b818da4b2bdd6e6f44e9299fae96c131054
C44 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C45 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C46 | sha | T5\cl_mainline_review_1313_20261216\REVIEW_CL1313.md | b220de8acbc5c7c01c170246e6f410fe649e8198b21f9282873ed68b9b40861a
C47 | sha | T5\cl1314_keyan10\RECONCILE.txt | 404228558acd4ce91b7d9a98ec57f1d18c3fad8cc9e79adc9a9be04b08a638de
C48 | sha | T5\cl1313_keyan10\work\WF_RECEIVED.txt | aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570
C49 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C50 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C51 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C52 | sha | T5\cl1311_keyan10\reading\r2\same_pass.py | ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21
C53 | sha | T5\cl1314_keyan10\r2\use.py | 60ea454f243014f9ed7ac12da3493886773b768016de30e9f4cf289cf0c79a3d
C54 | sha | T5\cl1314_keyan10\work\rvN.txt | 61c4807fcdf22a29972a8494941aa701e941f40a298d41306160874161d8ac91
C55 | sha | T5\cl1308_keyan10\wf\native_exception.py | 9beaa1711a0d286fcad77292338b89b7e69e38d8b4b8bfad348615576b6fb3d5
C56 | sha | T5\cl1314_keyan10\CLAIMS_SUMMARY_CL1314.txt | b418da470df8285141f26cde8d63d66b46d61b7c00c1059258be0f120a248f6d
C57 | sha | T5\cl1313_keyan10\DIAGNOSTIC.txt | 0de22842f2b06474f26c78202bb7e21d147622b9690c156600d717fa3c294024
C58 | sha | T5\cl1314_keyan10\work\rvO.txt | c132a95adc69ab7de50c1e4d0a5a1dee9c5667222e3a3eb68da1bbe7d4b7b0aa
C59 | sha | T5\cl1314_hp_origin\ram.py | 67e0310bf03f3e65929dcc4af6ff3d66b5f4221034935156b83c237b51f9fab2
C60 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9649_10.4.42.241\stdout.txt | c1f98445faaa64521baeb4f314ff5a1162cded97952f30ea89a08160f028b529
C61 | sha | T5\cl1314_keyan10\wf\contrast.py | 7b462db2d1cd86584907dd5156d002b0957fdd07e8db02d92787574567aee4f9
C62 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C63 | sha | T5\cl1314_keyan10\r3\pair_store.py | 49d925e58d2e68aadc97743988b7de2c727096305e25d3b2682f6f750292ed26
```
