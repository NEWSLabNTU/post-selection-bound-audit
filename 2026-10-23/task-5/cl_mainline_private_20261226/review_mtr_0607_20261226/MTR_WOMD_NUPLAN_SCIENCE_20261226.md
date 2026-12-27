# MTR 两条线的独立复核与论文判读

Tier 3 - 若把静态核收当成实际读权，可能消耗一次开发集读取。可在各次申请前纠正。本件为内部科学意见。[C01][C02][C03][N01]
Action: none

台北 2026-12-26。最晚的统筹材料为 16:01，进程观测到 15:56:46。输入仅用本机点名的文稿、程序、综合读数和行政回执。只写本目录的审阅与核算记录，未接站、发令、签发、调付费模型或改动实验。下文建议交负责人讨论。[C03][C06][C07][C08][C53][N01]

## 1　我的判断

**维持 WOMD 优先。** 我同意统筹对当时状态和排期的判断。三份材料能支撑 WOMD 的免标签启动、nuPlan 06 与 07 四套候选及启动留证的本机核收。尚无依据把它们写作 MTR 科学结果，也不能把 16:01 以后的状态补成已知。此处“尚未开读”限这次 WOMD 首读和 nuPlan 四笔开发读取，不能泛指历史上没有预看或其他用途的访问。[C01] 11–16、29–32 行，[C02] 9–18 行，[C03] 11–27 行。[N01]

**建议论文保留一条限定。** MTR 的主结果描述固定输入编辑方式下的可选空间。在 07 的 100 个计时窗里，同一个替换用两种次序写回，143,158 个替换中有 22 个改变首选轨迹编号，落在 8 个窗。这个比例不足以断言事后取最大值对次序稳健，也没有测得次序造成的收益。下节给出一条不增加读取的定量判断。[C09] 50、54、130 行，[C10] 20–29 行，[C11] 25–63 行，[C12] 21–36 行，[C49] 118–126 行。[N01]

## 2　先回答会改变论文哪句话

**问题是事后空间是否依赖输入次序。** 固定同一预测对象、相同的换出与换入对象。正式做法把剩余对象排紧，再把换入者放在尾部。对照把换入者写在原槽。比较两种写回各自首选轨迹的 30 帧平均欧氏距离 d，单位 mm。首选编号改变也按两条实际首选算。两次运行所列汇总扣掉用时后相同，7,818 个输入不变的对照最大差为零。只复核已有输出，没有重做前向。[C09] 50–54、130 行，[C11] 25–43、66–77、104–119 行，[C12] 21–36 行，[C49] 118–126 行。

| 07 计时窗中发生了什么 | 窗数 | 可以推出什么 |
|---|---:|---|
| 所有替换的 d 都不超过 1 mm | 85 | 每窗事后空间的变化幅度至多 1 mm。[C12][C49][N02] |
| 没有首选编号变化，但有 d 超过 1 mm | 7 | 每窗的变化幅度至多 4.606 mm。[C12][C49][N02] |
| 有首选编号变化，其余动作 d 均不超过 1 mm | 5 | 少数替换允许大差异，未测收益方向。[C12][C49][N02] |
| 同窗既有首选编号变化，又有未换首选且 d 超过 1 mm | 3 | 两种来源并存，不能把全窗变化归给一项。[C12][C49][N02] |

**复算。** 22 个切换动作的 d 全超过 10 mm，未切换动作的 d 最大为 4.605970 mm。全部动作中有 15 窗超 1 mm，未切换者有 10 窗超 1 mm，切换涉及 8 窗，交集为 8＋10−15＝3。首选的 d 超 1 mm 共 909＋22＝931 个动作。原摘要中的 7,671 用所有轨迹、所有帧的最大距离，不能用来算首选越线率。也不要把“5 窗只有切换者超 1 mm”和“5 窗最大位移超 100 mm”当成同一批窗。[C11] 39–75、110–116 行，[C12] 21、25、29、31–35 行，[C49] 118–126 行。[N02]

### 2.1　一个仍能使用原方案的上界

设 Hc 和 Hi 是紧凑、原位写回下的事后最大改善，含不动。两边共用同一原生轨迹和同一组替换键。把首选编号在两种写回间不同的动作同时删去，得 Hc0 和 Hi0。令 m0 为该窗保留动作中最大的 d，无替换取零。ADE 对预测轨迹距离满足反三角不等式，取最大值也不会放大逐动作最大差。因此 |Hc0−Hi0| ≤ m0。若更换原生参照，须另计参照位移。[C09] 33–35、130 行，[C10] 24–28 行，[C11] 51–63 行，[C17] 52–76 行。[N02]

**无需标签即可复算。** 程序用线性插值分位数。将这 100 个 m0 从小到大排列，第 1–50 个不大于中位数，第 51–90 个不大于 P90，余下十个不大于最大值。100 窗等权平均的上界为 (50×0.01559542＋40×0.81183353＋10×4.60596980)／100，按原值计算再向上取整得 **0.794 mm**。对完整菜单按 50、85、90、92、95、99、100 名分段，同法只得 **19.812 mm** 的宽界。后者含 92 个无切换窗的 4.606 mm 约束。两数是确定性上限，不能相减解读为切换造成的损失。均限这 100 窗等权，不能代入 40 个车日的正式参照。[C11] 46–63 行，[C12] 25、29、31–35 行，[C50][C51] 4–34 行，[C09] 33 行。[N02]

**我建议优先利用既定的删项读数。** 令 Lc＝Hc−Hc0，Li＝Hi−Hi0，两者均非负。下式中的平均限于这 100 个窗等权，两边都保留原生不动，且匹配完整。[C10] 28–29 行，[C51][N02]

> Hc−Hi ＝ Lc−Li＋Hc0−Hi0。因此，平均 Hc−Hi ≤ 平均 Lc ＋ 0.794 mm，另有平均 |Hc−Hi| ≤ 19.812 mm。[C49][C51][N02]

若锁定 Δ 后、按原更正件获准汇总的 Lc 很小，这条单侧界能限制“紧凑写回高估了多少”。若 Lc 很大，只能说紧凑菜单取最大值依赖这类动作。原位写回可能也很依赖同批动作。没有 Li，不能由 Lc 单独确定高估、低估或哪种实现更好。若只交日权结果或支持不全，不能相加。该判断不涉及 S、N6 或两者之差。[C04] 48–50 行，[C10] 22–29 行，[C09] 33、130、148 行。[N02]

**合成反例。** 原生误差 50，紧凑写回两项误差为 20、49，第一项切换且移动 15，第二项不动。Hc 为 30，删项后为 1，但原位第一项误差可以是 5 或 35，Hi 分别为 45 或 15。相同的 29 mm 删项损失对应相反方向。另一个例子让第二项切换，移 40，删去它不损失空间，原位仍可把上界从 30 提到 41。数值取沿直线、各帧相同的误差，目的仅为反驳从删项推断方向。[C48][C49] 127–133 行。[N02]

### 2.2　要和负责人商量的取舍

**我的建议是保留原四步和更正件，先不加一次评分。** 等三颗正式原生误差齐、Δ 锁定并允许读出原有核对时，优先并报紧凑写回的 Hc、删项损失 Lc、同窗分母及上节的单侧界。若这样已经能回答紧凑写回会否严重抬高该子样本的上界，就到此为止。现阶段无须扩大为三颗全量写回，不动 WOMD，不要求补齐其他四个架构再出主表。[C01][C04][C09][C10][N01][N02]

若该界仍宽，值得讨论的备选只有一项。设 b 为原生误差，e 为某替换的紧凑误差，d 为两种写回的首选距离，均取同窗同动作。原位误差在 [|e−d|, e＋d] 内。因此 Hi 至少为 max(0, maxₐ(b−eₐ−dₐ))，至多为 max(0, maxₐ(b−|eₐ−dₐ|))。按原支持逐窗先算再平均，比先放宽到全窗最大位移更有针对性。若下界接近 Hc，可排除大的向上偏差。若区间仍宽，保留未定。须能核同一动作、同一原生基准、同一 30 帧及单位，并另有私域联算许可。此处只推公式和算合成例，未查逐动作记录是否可用，未提取或新增任何正式读数。[C09] 33、50、130 行，[C11] 110–122 行，[C16] 20–29 行，[C49] 127–133 行。[N01][N02]

**和五模型论文的关系。** 这条分析应放在 MTR 输入次序敏感性的附录。主表仍问相同观察条件下，直接修正相对校准、换对象相对直接修正、换对象相对校准分别改善多少。不能拿单颗计时窗的比例解释五模型的 W2。跨格叙述至少要分清下列四种比较。[C09][C10][N01]

| 比较 | 它回答的问题 |
|---|---|
| nuPlan 07 的同一次替换，两种写回 | 同一对象集合换次序会改变什么。这里只覆盖计时名单。早期随机排列也不能与本表拼分母。[C09] 50、130 行，[C10] 15–18、22–29 行。 |
| 正式账 128 个动作一批与证书账单动作 | 装批的数值影响。固定正式选择、支持和尺度，不用证书重拟合或替换正式账。[C09] 87–89 行。 |
| 原生首选与编辑后首选 | 对同颗的指定动作，把改善拆作原首选轨迹移动和换首选两项。事后赢家和折外 G_direct 两张表分开读，不能据此归因于次序或真实交通机制。[C09] 142–159 行，[C16] 16–29 行。 |
| WOMD 恢复同一对象至末位 | 检验只变次序、没有换人的对照。它与 nuPlan 的处理、分母和适用种子不同。[C09] 259–265 行。 |

## 3　排期、权限和实际可用证据

**WOMD。** 第 12695 号第 2–7 行，三颗免标签核验均于 15:28:44 启动，共用一个父进程。第 12697 号第 2–8 行，15:56:46 仍见父进程和三个子进程，三份均无 EXIT，间隔 28 分 02 秒。返回码 0 属于查询。原批有效期到台北 12 月 29 日 14:21，约束 06 首次开标签。按原批，先核三份真实退出及回执，两套拟合最大差超过 1e−9 或两份特征最大差超过 1e−12 就不起 06。其余条件仍照原批，06 单独先起。没有依据从本轮材料判断三笔已合格。[C05] 9、16、32–33 行，[C06][C07][C08][C38][C49] 19–23 行。

**nuPlan。** 同意保留 06 可用性判定、06 评分、07 判定、07 评分四笔顺序。逐笔由本人决断，前笔先对账，避开 WOMD 接触标签到主结果封存。795 窗的 F3 判断该颗是否可继续，正式评分的目标范围是开发集 2,915 窗、40 个车日，其中 1,915 窗可替换。四笔开发工作不能算作留出确认。06 与 07 可先做的理由是 08 的检查点已指定为完成第 40 轮，且须把收益隔离到锁定尺度后。未核 08 现况。[C01] 16、31–32 行，[C02] 17–18 行，[C03] 26–27 行，[C09] 33–35、75 行，[C27] 26–31、59–65 行。

Δ_MTR 应为三颗正式账原生 S0 的 Top-1 ADE 各按录制内、日内、车日三级等权后取三颗均值的 1%。F3 通过不能代替原生数值，F3 未通过也不能抹去已按权限取得的合法原生值。缺任一必要输入就没有本格 Δ。不能取过关两颗、F3 子集、证书或他模尺度，不能因缺值补开。若未锁定，保留允许报告的状态、数值核对和既有独立描述，不看策略收益。即使尺度有效也不意味着三颗都具备下游资格。[C09] 33、167–181、257 行，[C14] 60–74 行，[C33][C34] 第 7 行，[C55]。

### 3.1　逐项核对原六条及启动补件

| 事项 | 复核与判断 |
|---|---|
| 两句签字 | 把关稿 28 行所说未见已由第 12665 号填签和同颗核对补齐。空件和错误种子用作拒例。签的是次序、装批处置，超线仍需披露，评分入口另核同颗 F3。[C01] 11 行，[C04] 28、58 行，[C18] 3–32 行，[C14] 44–74 行。 |
| 请求与启动 | 原四套各四件都是待签候选。补件只插入主调用前。四套入口命令摘要、前缀、原尾段及独立启动命令逐套对上。仍缺每笔实际批准、最终字节、独占、脱离登录运行和真实退出。[C02] 13–14 行，[C19] 134–155 行，[C21] 23–51 行，[C32][C49] 24–89 行。 |
| 双卷 | 本机能拒绝同设备和过期快照。实际不同设备、两侧余量、未兑现占用、共享写入、/home 原 200 GB 线都要当次确认。WOMD 查询中的两个空余数不能直接代入。双份结果仍保护不了主目录独写的访问、计数与事件。[C02] 15 行，[C04] 32–38 行，[C08] 7 行，[C13] 108–142 行，[C15] 116–146 行，[C31] 31–35 行。 |
| 文件身份 | 6368 和 6419 各第 8 行的路径、50,936,357,525 字节和整秒修改时间相同。6391 未测这组属性。只作前后旁证。开件后还要在同一描述符上核整件摘要。[C01] 20–27 行，[C13] 111–134 行，[C36][C37][C55]。 |
| 收益隔离 | 走查 61 行须按把关稿 46–50 行读。逐动作改善和每窗最佳值确实在私域计算并存储。Δ 锁定前不汇总、打印、传出赢家或收益。三秒终点误差只作描述。可独核通过数与摘要。[C04][C16] 12–46 行，[C17] 52–76 行，[C27][C02] 17 行。 |
| 逐笔对账 | 预约写在打开前。文件描述符可能已打开而 h5py 初始化尚未成功，因 opened 标志在其后才设，单见 open_failed 不能证明一次机会未耗。走查 27 行按已耗处理是合理的。正式提交后可能出现证书失败并正常返回，所以还须分别核两账、双份、计数、事件、证书描述和两套数值界。异常照原处置，不据此重读。[C13] 108–142 行，[C15] 91–146 行，[C27] 27–34 行，[C02] 18 行。 |
| 启动留证 | 候选在同号预检子进程核 24 个成员、版本和来源，写入回读成功才到模拟入口。仅改入口字节、号、回读号或写入失败都未到模拟入口。它不能证明实际业务进程随后加载的模块或真退，旧环境不能替代现场版本。权威访问日志及排他交接仍缺现场证明。[C03] 11–13、25–27 行，[C22] 23–39、52–96 行，[C23] 22–28 行，[C26] 28–34 行，[C35] 27–28 行。 |

**请求摘要计数的纠正。** 原交接 38 行写工作脚本“两处”，生成器 138、140、144 行实际有文件校验、主程序实参、退出记录三处。补件 38 行加了启动预检，变成四处，独立启动命令另有一处，预检规格也要绑定同一请求。统筹辅助脚本 205 行少算一处，原输出 79 行保留失败，最新核收 17–21 行已纠正口径。我的独核逐套按作用比对了四处和主调用原字节，没有改或重跑该失败脚本。正式填件应按新说明和完整字节核，不再沿用旧文的计数。[C19][C20][C21][C24][C25][C03][C26][C49] 33–89 行。

## 4　复核范围与复现

**第 0 步。** 三份指定文稿逐件核了相邻 CLAIMS 的末行、填后摘要和实件，见 inputs.txt 第 5–16 行。关联的六份回执与原文、80 个所列本机文件、两套各 24 个成员、16 件旧候选见 basis02.txt 第 4–167 行，两个程序包只有各自的 mtr_binding.py 有别。数字指比对范围，彼此有重叠。旧文计数、签字是否已见、收益是否计算三处有时间差或表述差，上文已逐项列明，不据此代替现场验收。[C01][C02][C03][C04][C39][C40][C46][C47]

**验收依据。** 原六项的通过例、单改拒例和程序摘要沿用 PLAN26 第 2–11 行，留证单项沿用 START_PLAN 第 2–6 行。我的脚本只查记录和不变性。原准备和替身记录分别 116、188 行，补件 27 行，各观察值与原预期相符，集合按集合比。它们包括静态项与预期拒例，不能写成 331 次独立实站试验。没有复跑原验收、重设阈值，未由文件时间倒推验收计划在开跑前的实际签发时刻。[C23][C28][C29][C30][C31][C48][C49][C54][C55]

**我的辅助核对也有一次错误。** 首版 basis.py 把 PACK.sha256 中模板的相对基准当成清单父目录，找不到第一份模板。原始输出保留。只打印原交接和生成器定位，另存差异后一次改为文件所在的 review 子目录。原 16 项、原路径身份和摘要判据不变。首次记录、诊断、单行差异和复核分别为 records 下的 basis.txt、diagnosis.txt、basis_correction.diff、basis02.txt。与统筹的次数误写分别记录。[C20][C25][C32][C41][C42][C43][C44][C45][C46][C47]

**前提文件。** 第 1、3 节用 [C01] 至 [C08] 及 [C13] 至 [C38] 的文稿、授权边界、回执、程序和候选为据。第 2 节用 [C09] 至 [C12]、[C16][C17] 的定义与授权汇总。其余摘要匹配物作背景，逐项路径在 [C47]，本次证据和工具见 [C39] 至 [C56]。本机使用 research-core、research-analysis、核对纪律 v4 和 v6 文证工具，版本摘要另见 [C56]。Claude Science 原把关与更正按交来的原件审阅，本轮没有可调用的同名专用入口，未另请模型答题。[C04][C10][C53][C56]

**复现与扫描。** 本机 Python 3.9.13 标准库，固定算式，无随机抽样。各脚本与原始输出配对，输出首尾列命令、运行前后脚本摘要与退出状态。独立计算见 independent.py 与 envelope.py。仅使用已交 07 结果的汇总行计算，没有将逐窗产物作为输入。未读研究私件、标签、封存判断、访问日志正文或留出实物，未核现场主机、两卷及当前进程。[C48][C49][C50][C51][C52][C53][C54][C55]

本线程当前轮次第 5987–6347 行调用扫描原件为 [scope.txt](records/scope.txt)，51 项，未解析行 0。它是关键字扫描，不检查嵌套工具实现。人工补记随后对旧回执的本机只读比对、查看研究方法与门工具、保存本件及 v6 取证。使用点名文件和已绑定程序的内部依赖，没有新增远程命令、覆盖、删除或修改原权限。[C52][C53][C54][C55][C56]

SUPERSEDED-OK basis.py 此处保留首次路径诊断的必要原程序，同目录 basis02.py 仅为路径修正后的程序。[C41][C45][C46]
SUPERSEDED-OK basis.txt 此处保留首次路径诊断的必要输出，另以 basis02.txt 对照修正后结果。[C42][C45][C47]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md | de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2
C04 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C05 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12695_10.4.42.241\stdout.txt | d56f9d6421ad85b0a72e39f67943c3d5107fe7d5267a5f179678a1f62c5524e0
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12697_10.4.42.241\meta.json | fad10c3bf307b3d47daf646613690f2d8ac6eb7690de14014e5d92d293efc7d7
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12697_10.4.42.241\stdout.txt | d8f582c7db66ff7d87f65a22443c40d4262dc20c1ff02fb18efbfb9ad6910839
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C10 | sha | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce
C11 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\writeback_mtr_r2.py | 851afc9fa19e50cdafa9bdd4e1173a4aa20028276df99fb641c2702c9ca2de32
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | a4addc0c3bd052247a8aecd96a954311cd625b227556ee05e20c0df764850732
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C16 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\out\d13_sign_real_01.txt | dc7473502408d9db74224d4d3f809a5b08343ee7a4e87f98c8d0fc425f9014ad
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\records\single01.txt | 546b44f2af523cdf608515d69bc373c9860905ae10f03f8914ab53e31328ad81
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_dev0607_start26.py | b49ebba7e77f77e7aa7ed2daf546afb38e94ace95422c21098bcd5ffc9358308
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev0607_start26_01.txt | be473a1bc03b6d1ee53e0a15dc5e375b56dfa594b0b15006f0ce2e806a128988
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C27 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C28 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PLAN26.md | dbc953cc6967da3f5504f9de8620a55b5b35f48d53330f9d5bdb88c5accbb6f1
C29 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\START_PLAN.md | 61d9e097a209b056f53c7cdc59be1936a88883661bb59d503d96069dea7eba44
C30 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\prepare01.txt | d7b0f481bda2627c04a87b45922b665a33955fab0dee0d66da4e0900a89690b3
C31 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\records\synthetic01.txt | 69bf6efa8836268b4da1c9e92a113af5089be76f48f6cf9656954568d36e7d30
C32 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PACK.sha256 | f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793
C33 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\mtr_binding.py | e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde
C34 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\mtr_binding.py | b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd
C35 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6368_10.4.42.241\stdout.txt | 7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6419_10.4.42.241\stdout.txt | 4ac0627401ec11e18f475ba10cdc36850fac8c0b415d24bd8a643c4463ea29a9
C38 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_241_PRELABEL_20261226.md | 8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c
C39 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\paper_inputs.py | 521aafa0118e82556bbd88aa9b29ed1923a96ad32dc226f9c25086863b35ca9e
C40 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\inputs.txt | 8f25cab285b9a758fcc6c6fe8616cd827cdba4f52bfde13fdef78c950f9eabf7
C41 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\basis.py | ab3a6885e9541322ba24134d4ea4a8715a601b3b2adfa8a9f8fe3825fbe37215
C42 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\basis.txt | 2268794018d3bab6c0a5a74126e203a6b164d2dd08896ba7d1b58c6ba9b14e71
C43 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\print_packing_source.py | dd022a4a586eb9cab1f0fb987a85b94c4947373fff00bab23ddf5a54bd8d7387
C44 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\diagnosis.txt | 6e46a9934db5b969b4eb5e2e234adbe99734a996b954592fe4cd6b17325e8379
C45 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\basis_correction.diff | 682371edadf5fdddc7e34cfb052732fe9f3acb437f3d28264245966204c36427
C46 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\basis02.py | f2930f53ca8c72393d6782cda770172c71f7bbca3e8c2531a91a9e33ec3bb9a7
C47 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\basis02.txt | c9b29fb8ce17f7045cc9b70d88b22f2c7c13def1777684281110ff627db2566b
C48 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\independent.py | eeaef27b498c8639aecc36a0fc39efb1476bbbed209af4d6309e30ad640ace9b
C49 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\independent.txt | addea086f768d8caad9738184095be014aca42fa1400332313b38cc783491134
C50 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\envelope.py | 4811f3b5f827bddfe47917c9ee9ad28ec9594ffaed273b9c262284a694ef3817
C51 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\envelope.txt | 1209e606963dbfc58e27e54d92bf419db9ac00eb0078d50c0426bcce95b99fc6
C52 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\scope.py | af698221825b246c7063cd2329f5ed288d2fafe91d599b7ed81e3026f4c9cc65
C53 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\scope.txt | 2f74cfaba8e0016489097929bd8344f08bfef563a8c2bf889a0b8bc53f6523bc
C54 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\receipt_rows.py | b5475897107feaf25ff7ac4aec7c204c058569bd57d9ef889cef0913bb1379e5
C55 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\receipt_rows.txt | 99998524de696f6d136923d85112da4b2131db908afb886cc3120ecaed79ec8e
C56 | sha | T5\cl_mainline_private_20261226\review_mtr_0607_20261226\records\methods.txt | 5c30fce6e8c7b95a3c935b58b978323e31c280ed2759ce12741c787b38bede1a
N01 | nocode | 审阅者的证据分级、科学解释和建议。未作授权裁定、部署、登记或读取。
N02 | nocode | 对公开汇总分位数和原生同基准的数学推导、构造反例及其适用范围。新增的界是方法讨论，不是登记终点或已观察的评分差。
```