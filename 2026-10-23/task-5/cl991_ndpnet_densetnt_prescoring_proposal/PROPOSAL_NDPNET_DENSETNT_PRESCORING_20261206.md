# NDPNet 与 DenseTNT 评分前待定项方案（E8、K2、K4/K5、nuPlan），交负责人定

Tier 1 - 若写错，负责人可能按错误前提签认评分前的绑定或排期；恢复途径是本文件不触发任何执行，负责人定后另写派发并过闸，届时按原件重核。
Action: none
写于 2026-12-06 13:31，「NDPNet 和 DenseTNT 训练准备（2）」统筹会话，skills 发布 `T5\cl635_skills_release_active` [C01]。管辖分析规格 `REVIEWED_WOMD_ANALYSIS_SPEC_r2.md` [C02]。本文件只提方案，不派发、不启动、不轮询；133 上 DenseTNT 06 的样例重试仍归原执行方；全量预测账本与评估真值读取仍待单独放行。

本文件服务的论文句子：选择策略与一次前向定步长修正的登记读数（W4 主终点、W2 关键次终点）在五个模型、两个数据集上都有实现。负责人原话：“要在5个模型2个数据集上实现” [C03]。全文截止 2027-01-22 AoE（台账科研（3）12:42 条所记，我未另核官网）[C04]。

标注：〔定理〕由定义推出；〔计数〕我的脚本从原件数出；〔推断〕带假设的估计，假设写在同句或同节。

## 1 E8：两颗种子时的汇总与报告；第三颗

### 1.1 决定与方法

两个模型都加第三颗 20261008，在 118 上按“排法 B”接续：
- GPU1：DenseTNT 07 结束后跑 NDPNet 08；
- GPU0：NDPNet 07 结束后跑 DenseTNT 08。

汇总与报告：
- 三颗齐之前，任何两颗汇总都标“阶段性（two-seed interim）”，只进内部材料，不进论文表 [C05]。
- 三颗齐之后，照登记的三颗规则汇总：种子等权均值、场景重抽带、写明“三颗登记种子中有几颗通过” [C06]；读取器走 AutoBot 读数所用的联合路径。
- r2 E8 的两种子适配文字保留作后备：第三颗训练失败，或 1.4 的时间条件触发时启用；启用的决定在看到任何读数之前做并记台账。
- 第三颗开训须负责人另行放行（新发布文件，含 NDPNet 在 GPU1 上的绑定），不在本文件内。

### 1.2 依据：按五模型主结论的要求，两颗是否够

我的判断：两颗不够。逐条：
1. 主读数本身两颗可算。W4、W2 是种子等权均值，带是场景重抽带；登记写明这条带“不量化训练种子之间的不确定性” [C07]。所以第三颗不是为了把带变窄。
2. 噪声对照的读法要求三颗。WOMD 补充说明 04 写“它的每条规则都要求三颗种子” [C08]，噪声登记写“每条规则都要求三颗种子同时满足” [C09]；N2 的 T_B 是进入种子 B 的两条定向迁移比的平均，“缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替” [C10]。〔定理〕两颗时每颗只有一条入向迁移，T_B、S_B 必为 NA，重测读法在两颗下不可能成立。AutoBot 的 WOMD 读数含重测与搜索两条噪声读法（台账科研（3）12:58 条）[C72]，两颗的新模型复制不了这一部分。
3. 一颗过不了可用性门的后果。projection–sign 的站点值要求至少两颗通过 [C11]；r2 E8 的两颗适配也只在两颗都通过时出汇总 [C05]。两颗时一颗失败，该模型只剩单颗数值、没有读法；三颗时还有“三颗中两颗”的读法。
4. 读取器。联合阶段在三颗完成记录不齐时停（`joint_main.py:54`）[C12]；两颗要改写这一层（r2 E8 所说的适配，r2 写明不能靠改标签去掉三颗依赖 [C05]），三颗走现成路径。
5. 第三颗的输入已备。三颗种子的正式顺序都已读回 [C13]；20261008 的显存已实测，NDPNet 分配 / 预留 16.573 / 22.691 GiB [C14]。

### 1.3 训练时长、机器、何时完

- 机器：118 的两张 RTX 4090（状态文件 11:27 读数）[C15][C16]。三颗同一卡型，与已训两颗一致。
- 速率〔计数〕：NDPNet 06 从 BEGIN_SEED 12-02 22:47:56 到第 28 轮结束，平均 3.0204 小时/轮，32 轮约 96.7 小时 [C17][C85]；DenseTNT 每颗 51.0–65.0 小时（07 末三轮折 30 轮，到 06 实测总长）[C86]。
- 现有队列〔推断，按上述速率外推〕：NDPNet 06 约 12-06 23:27 结束，07 约 12-11 00:06 结束 [C87]；DenseTNT 07 约 12-07 19:30–20:23 结束 [C88]。
- 排法 B〔推断〕：NDPNet 08 约 12-11 20:09–21:02 结束，DenseTNT 08 约 12-13 03:05–17:06 结束；全部训练约 12-13 完成 [C18]。
- 不选排法 A（各在原卡接续）：NDPNet 08 要到约 12-15 00:45 [C89]。

### 1.4 主要风险与改主意的条件

- 关键路径是推理，不是训练。全量预测账本现仍暂停 [C19]；两模型的账本吞吐没有实测，118 上的演练账本只写了 4 个预测、没有计时 [C20]。噪声对照每颗约为主账本的 9.27 倍（2.4）。第三颗使推理总量加三分之一，并在 12-07 至 12-13 与 06/07 的账本争 118 的卡。
- 改主意的条件：账本放行后，按第一次实测吞吐算出“三颗 × 两模型 ×（主账本 + 噪声）”在可用卡上不能于 2027-01-04 前做完（给写作留约 18 天，是我按截止日倒推的，不是登记值），就在看到任何读数之前退到两颗，启用 r2 E8 的两颗文字，论文写明新模型只有两颗、噪声读法不适用。
- 另一风险：两个 NDPNet（07 在 GPU0、08 在 GPU1）同时读 `/mnt/renegade` 的 CPU 与盘竞争没有实测；现有并行是 NDPNet 加 DenseTNT。08 头几轮的每轮时长就是这条的读数，照常记录即可，不另测 [N01]。

### 1.5 备选与不选的理由

只训两颗，把 r2 E8 的两颗适配定为终稿：省第三颗的训练约 148–162 卡时（NDPNet 96.7 加 DenseTNT 51.0–65.0）[C85][C86]和三分之一推理。不选，因为 1.2 第 2–4 条：噪声读法按登记必为不适用或 NA，一颗失败就没有该模型的读法，读取器还要改写；这些都直接削弱“五个模型都有实现”这句话。

## 2 K2：K31 的噪声与计数怎样对应原 K14

### 2.1 决定：逐条对应

原则：登记写的是规则（“每个非 ego 占用槽位”“U32 的 32 个候选”），K31 上照规则原文取值；不照搬 K14 的数字，也不另造规程（r2 K2 [C21]）。

| 项 | K14 原设置（原文） | K31 对应 |
|---|---|---|
| N1 次数 | 每个非 ego 占用槽位恰好 L_w 次，每窗 n_occ × L_w [C22] | 每窗 31 × L_w；每颗每个幅度 2,996,460 次前向〔计数〕[C23] |
| N1b | 每次抽取平移全部 14 个占用槽位，按槽号升序取 14 个角，实验号 3；联合位移范数是 N1 的 √14 倍 [C24] | 每次平移全部 31 个占用槽位，按槽号升序取 31 个角，实验号 3；次数同 N1；联合范数是 N1 的 √31 倍〔定理：31 个独立方向、各自模长 δ，范数平方和为 31δ²〕 |
| 幅度 | δ ∈ {0.1, 0.3, 1.0, 3.0} m [C25]；ε ∈ {0.01, 0.1} m [C26] | 不变；δ 是每个对象自己的平移幅度，与槽数无关 |
| 随机流 | `[20261117, 实验号, 幅度序号, 窗口序号]`，N1 按槽号升序、槽内按抽次，N2 先占用槽位后截断外候选 [C27]；窗口序号在全集 5,858 窗上按字节序编 [C28] | 元组与窗口编号不变；N1 槽位 1–31 依次各取 L_w 个角；N2 先该窗全部占用槽位（可替换窗为 31 个）、后截断外候选，顺序照 K31 名单；同一窗口同一次抽取的平移对两模型、三颗种子相同（配对） |
| N2 前向量 | 扰动后整本账本重跑 | 每颗每个 ε 3,299,254 次前向（S0 5,858、D 148,468、R 2,996,460、O 148,468）〔计数〕[C73] |
| 候选数对齐版 | L_w ≥ 32 的窗口上 N1 每槽取抽次 0–31，共 14 × 32 次；N1b 取前 448 次；与同窗 U32 并列 [C29][C30] | 1,121 个 L_w ≥ 32 的窗口〔计数〕[C74]上，N1 每槽取抽次 0–31，共 31 × 32 = 992 次；N1b 取前 992 次；U32 定义不变 |
| U1、U32、Uall 与 D | 每窗 100 次、每次无放回抽 32 个候选，窗口候选数不足 32 不算（`statistics_core.py:44-47`）[C31][C32][C92] | 定义不变；输入矩阵由 14 × L 改为 31 × L：原 `items18.py:80` 写死 `reshape(14, L)` [C33]，r2 已列为必须改的点 |

读法门槛不变：搜索读法用 ρ(0.1 m)，更大幅度的 ρ“只作曲线展示” [C34]；重测读法用 R(0.1 m) 并以 R(0.01 m) 作第 0 步前提 [C35]。两者都是对同一 K31 菜单的 H̄ 取比值，K 不进门槛。

### 2.2 依据

- 〔定理〕K14 的 448 = 14 × 32 恰是 U32 每次抽取的菜单大小（14 个槽位 × 32 个候选）；候选数对齐版要对齐的性质是“N1 的抽次等于 U32 菜单里的动作数”。K31 上 U32 的菜单是 31 × 32 = 992 个动作，对应值就是 992。照抄 448 会让 N1 的搜索次数不到 U32 菜单的一半，正是 r2 说不能照搬的情形 [C21]。
- 〔定理〕N1 照原文“每个非 ego 占用槽位恰好 L_w 次”取值，仍等于该窗的合法替换数，即 H 的搜索次数；“等搜索次数”这一性质在 K31 上原样成立 [C22]。
- 〔计数〕K31 名单 5,858 窗：3,247 窗有截断外候选、2,611 窗没有，截断外 ID 共 96,660 [C36]；替换动作 2,996,460 = 31 × 96,660 [C73]，3,247 窗的 n_occ 全为 31 [C23]，L_w 最大 239 [C75]。

### 2.3 主要风险与改主意的条件

- N1b 在 K31 上的总位移是 K14 的 √(31/14) 倍，ρ_b 高于 AutoBot 的部分不能全归于同样多次的搜索；照登记原句的限定（“也含位移总量更大”）披露 [C24]。若负责人认为跨模型比较 ρ_b 必须总位移相同，才改用 2.5 的备选。
- K31 的替换菜单比 K14 大，噪声前向量随之变大（2.4）。

### 2.4 成本

- 每颗种子全套〔计数〕：N1、N1b 各 4 个幅度，N2 2 个幅度，共 30,570,188 次前向，是主账本 3,299,254 次的 9.27 倍 [C76]；读法要用的子集（N1、N1b 在 0.1 m，N2 两个 ε）12,591,428 次，3.82 倍 [C77]；其余三个幅度 5.45 倍 [C78]。
- 建议照登记全做，执行顺序先读法子集、后其余幅度。若实测吞吐表明全做来不及，由负责人在任何噪声输出出来之前决定是否删 0.3、1.0、3.0 m 三条曲线，并披露。

### 2.5 备选与不选的理由

把 N1b 的每对象幅度缩成 δ·√(14/31)，让联合范数与 K14 相同。不选：登记的量是每个对象的平移幅度 [C25]，联合范数不进任何读法；改了反而换掉登记的估计对象。

## 3 K4、K5：projection–sign 在两个新模型上的站点标识、输入与供体抽样

### 3.1 决定

| 项 | NDPNet | DenseTNT |
|---|---|---|
| 站点 | S5：NDPNet，WOMD 评估集，种子 20261006/07/08 | S6：DenseTNT，同一评估集与种子 |
| 地位 | 新模型扩展站点，按 S3 的“架构上的次要站点”写，不是原确认性站点 | 同左 |
| site_index | 5 | 6 |
| bootstrap | `SeedSequence([20261122,35,site_index])`，固定 1000 次，每颗种子重新初始化 [C37] | 同左 |

- 站点号：接在 S1–S4 用 1–4 之后 [C37]，与已登记站点不同流；由负责人在此定，执行方不自造（r2 K5 写明 “no invented site seed/index” [C38]）。
- 输入：结构同 S1。每颗种子自己的正式 K31 账本，主人群是全部删除动作（148,468 个，不限可替换窗）[C73][C39]；六条原生路径与基线 best-mode；真值只在该颗唯一一次读取的内存中；计算挂在新模型读取器 item 12 之后的钩子里 [C40]。Top-1 变体单列。
- 供体：直接用该模型 item 12a 实际抽到的供体，不重抽 [C41]。原代码的流是 `SeedSequence([20261118, 12, sidx, lexical u])` [C42]，sidx 是种子在 (20261006, 20261007, 20261008) 中的位置 [C43][C44]；新模型沿用同一元组。供体池按该模型自己的基线误差排序，两模型的供体编号可以不同；登记要的是“用 item 12 的实际抽取”。供体序列摘要照 S1 由 item 12 与钩子各记一次。
- 种子规则：照 S1。过可用性门者才解读；至少两颗通过才有站点值；正好两颗时每张合并表与每句标“三颗登记种子中两颗通过”；一颗时只报数值 [C11]。
- 导出：只经读取器规格修订新增的行写出 [C45]；行结构照 S1 的修订 r3（第 279–286 行）[C46][C47]，只换站点名与 site_index；小格规则照该修订第 3 节，支撑场景 4 个及以下只留标识与抑制元数据 [C48]；不导出场景键或动作键。

### 3.2 依据

- v0.10 的站点表只列 AutoBot 与 Wayformer [C49][C50]；r2 K5 写明新模型是 “intended new-model adaptation, not an original confirmatory site” [C38]。所以只能作扩展站点。
- 全部量都由账本、六条路径、真值和固定供体算出，r2 K4 写明 “reuse ledger, no new forward” [C39]；放进各颗唯一一次读取是 S1 的现成做法，不增加真值访问。
- 〔定理〕g − B ≤ D ≤ g 与模型无关，L、K 的定义在新模型上原样适用。

### 3.3 主要风险与改主意的条件

- 新模型读取器还没写；S5、S6 要等读取器规格修订。实现方若把两个站点合在一份修订里，不影响科学内容。
- 若负责人要求新模型的 projection–sign 与 AutoBot 同级（确认性），需先冻结一份新的站点补充；按现有时间我不建议。

### 3.4 备选与不选的理由

不设站点，只在附表里描述性地报两模型的 L、K、p。不选：丢掉事先写定的档位、种子规则和小格规则；导出仍要读取器修订，省不下工作。

## 4 nuPlan：数据转换、训练、机器与最早读数

### 4.1 现状

- 负责人 11-27 原话：“DenseTNT 和 NDPNet 先只在 WOMD 上训，有时间再考虑它们的 nuPlan 训练” [C51]。12-06 的五模型两数据集要求见开头 [C03]。目前没有两模型的 nuPlan 计划文件。
- nuPlan 转换后的场景（ScenarioNet 格式）在 243：MTR 的 nuPlan 输入 20 批已在 243 建完 [C52]；Wayformer 在 243 建 20 批共约 89.9 小时 [C53]。nuPlan 全量训练 705,832 笔（MTR 线的计数）[C54]。

### 4.2 数据转换要多久

- 两模型的 WOMD 输入从 Waymo 原生记录建；nuPlan 只有 ScenarioNet 场景，需新写两个适配器。NDPNet 要车道边界，ScenarioNet nuPlan 没有逐车道右边界，要自己推 [C55]。
- 适配器加核对〔推断〕：3–5 天，人与 CPU 时间，不占 GPU。依据：WOMD 上从负责人 11-27 20:29 的决定到 12-02 22:47:56 首颗开训约 5 天 [C51][C17]，其中训练环境与入口在 nuPlan 上可沿用。
- 建库本身是小时级〔计数〕：WOMD 上 NDPNet 100 个分片逐片耗时合计 2.993 小时（4 个工作进程）[C56]；DenseTNT 最后 40 个分片墙钟约 8 分钟（22:12:55 至 22:21:03）[C90][C91]。nuPlan 行数约为 WOMD 物理中心数的 1.45 倍 [C54][C57]。
- 在哪台建：场景在 243；118 的 `/mnt/renegade` 在 12-02 建库时只剩 170,281,533,440 字节 [C59]。成品按 WOMD 的 10.20 GB 与 42.95 GB [C60]乘 1.45 估约 15 GB 与 62 GB〔推断〕。是否在 243 建、成品运往哪台，由只读摸查定。

### 4.3 训练要多久〔推断〕

- 按样本数缩放：705,832 / 486,484 = 1.4509，假设保留比例与每样本耗时同 WOMD [C54][C57]。每颗 NDPNet 约 140 小时，DenseTNT 约 74–94 小时（单张 4090）[C82]。
- 合计：每模型两颗约 428–469 卡时 [C83]，三颗约 643–704 卡时 [C84]。

### 4.4 用哪台机器

- 已有两模型训练环境、卡型又与 WOMD 相同的主机，按现有记录只有 118 [C15]；两张卡排到约 12-13（含第三颗），之后还要跑 WOMD 的账本与噪声。
- MTR 的 WOMD 训练在 241 GPU1（审查（4）12-06 所记执行方读数）[C61]，MTR 的 nuPlan 种子在 142 [C62]；142、243、133 有无空卡没有新读数。要排 nuPlan，须先派一次只读摸查（各主机空卡、显存、可用盘），这一项现在答不了。
- 卡型：审查会话 12-01 的建议是跨数据集的硬件差异只需披露 [C63]，这是建议，不是负责人裁定；两模型若在别的卡型上训 nuPlan，请负责人一并定是否沿用。

### 4.5 最早何时能出读数〔推断，不含 nuPlan 账本时间〕

- 只用 118，12-13 17:06 起每卡一个模型、种子串行：一颗时 DenseTNT 约 12-16 19:05 至 12-17 15:24、NDPNet 约 12-19 13:24 训完 [C81]；两颗时 DenseTNT 约 12-19 21:05 至 12-21 13:42、NDPNet 约 12-25 09:42 [C64]。这会与 WOMD 账本、噪声抢同两张卡，WOMD 读数随之推后。
- 另有主机出两张 24 GB 级空卡，假设适配器 12-11 就绪：两颗串行时 DenseTNT 约 12-17 03:59 至 12-18 20:36、NDPNet 约 12-22 16:36 训完 [C80]；四张卡可两颗并行，约 12-14 01:59 至 12-16 20:18 训完 [C79]。
- 读数性质：nuPlan dev 上是探索性读数。要在 nuPlan 留出录制上出确认性读数，需要两模型自己的分析合同和一次单独放行的标签读取；冻结的留出登记按“再取三个系统的算术平均”写定 [C65]，没有为新模型留位置。按以上，两模型的 nuPlan dev 读数最早在 12 月下旬，再加未测的账本时间。

### 4.6 决定

- 现在只建议做两件不占 GPU 的事：派适配器设计与只读摸查（243 上的场景字段是否够两模型用、各主机空卡与盘）；摸查回来再定 nuPlan 的种子数与主机。
- 种子数：摸查找到额外两张以上空卡，nuPlan 也三颗（理由同 1.2）；只能用 118 时，建议每模型两颗、只出 dev 探索性读数、噪声读法记不适用，论文写明。
- 主要风险与改主意的条件：适配器是新代码，3–5 天是推断，NDPNet 的车道边界推导可能更久。摸查发现 243 的场景缺两模型必需字段，或 12-20 前没有可用卡，就改为 nuPlan 只留 AutoBot、Wayformer、MTR，论文写明。12-20 是我按截止日倒推的门槛：从那天起 NDPNet 两颗串行约 280 小时（140 × 2）[C82]，训完已到 12 月底，再加账本与写作就贴近截止日。
- 备选：不做两模型的 nuPlan，主结论写成“WOMD 五模型、nuPlan 三模型”。不选，因为负责人已要求五模型两数据集 [C03]；只在上面的改主意条件触发时用。

## 5 读了什么

- 全文读过：`REVIEWED_WOMD_ANALYSIS_SPEC_r2.md`；`DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md` 正文第 1–56 行（其后是声明块）；`status_once_20261206.txt` 全部 26 行（JSON 行由脚本解析）；projection–sign 补充 v0.10 第 0–5 节、实现规格 v1、冻结记录 [C02][C93][C71]。
- 按节或按行读过 [C94][C95]：`DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md` 第 8–20 行；噪声对照登记 v1.0 第 1、2、6、7 节全文，第 3、5 节每行前 260 字；WOMD 补充说明 04 第 207–213、236、394 行；WOMD 训练登记第 58、71、78 行；读取器修订 r3 按词检索命中的行（行表第 34–41 行与第 3 节第 136–152 行中的命中行，不是全文）；留出登记 v1.0 第 0–1 节；`items18.py` 第 78–82 行；`item12.py` 第 40–100 行；`common.py` 第 8–16 行；`statistics_core.py` 第 43–50 行；`joint_main.py` 按词检索到的计数与种子判断行；两份建库记录由脚本解析；台账快照中本文件引用的各行。
- 计数脚本与输出都在本目录 `tools\`、`outputs\`。
- 未读：两模型训练代码本身（本文件不改训练）；新模型的读取器尚未编写，无从读。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C03 | ruling | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 7015 | contains "要在5个模型2个数据集上实现"
C04 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 7015 | contains "全文截止 2027-01-22 AoE"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59 | contains "if a third seed is planned, early two-seed summaries are interim"
C06 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
C07 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 78 | contains "不量化训练种子之间的不确定性"
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 236 | contains "它的每条规则都要求三颗种子"
C09 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 86 | contains "每条规则都要求三颗种子同时满足"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替"
C11 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
C12 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 16 | contains "三颗种子各自的正式顺序均已读回"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 55 | contains "16.573 / 22.691"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 15 | contains "NVIDIA GeForce RTX 4090"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 3 | contains "24564 MiB, 91 %"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 13 | contains "BEGIN_SEED 20261006 2026-12-02T22:47:56"
C18 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^Option B: NDPNet 08 on GPU1 end ~12-11 20:09 to 12-11 21:02; DenseTNT 08 on GPU0 end ~12-13 03:05 to 12-13 17:06$ | exactly 1
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | 6 | contains "The full ledger remains paused on both hosts"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\ndpnet\receipt.json | 20 | contains "predictions": 4"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 68 | contains "exact K31 noise/count binding is a pre-scoring signoff dependency"
C22 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
C23 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^n_occ among replaceable windows \{31: 3247\}$ | exactly 1
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
C25 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "δ ∈ {0.1, 0.3, 1.0, 3.0} m"
C26 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | contains "ε ∈ {0.01, 0.1} m"
C27 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
C28 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C29 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
C30 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 212 | contains "N1b 取前 448 次"
C31 | line | T5\cl197_womd_probe_stage1\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
C32 | line | T5\cl197_womd_probe_stage1\statistics_core.py | 46 | contains "[20261114,155,index,32]"
C33 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
C34 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C35 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 96 | contains "第 0 步，前提"
C36 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md | 10 | contains "3,247 with outside candidates, 2,611 without, and 96,660 outside IDs"
C37 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
C38 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 72 | contains "no invented site seed/index"
C39 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 71 | contains "reuse ledger, no new forward"
C40 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
C41 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 152 | contains "Donor directions come from item 12"
C42 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
C43 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 77 | contains "sidx = SEED_INDEX[seed]"
C44 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C45 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
C46 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 34 | contains "279 · S1 · Donor"
C47 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
C48 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
C49 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
C50 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 140 | contains "Wayformer, the same held-out recordings"
C51 | ruling | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 1723 | contains "DenseTNT 和 NDPNet 先只在 WOMD 上训，有时间再考虑它们的 nuPlan 训练"
C52 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 3863 | contains "nuPlan 243 已建 20/20 批"
C53 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 2004 | contains "合 89.9 小时"
C54 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 2852 | contains "nuPlan 全量 705,832 笔"
C55 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 1822 | contains "NDPNet 接 nuPlan 时边界要自己推"
C56 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\BUILD_TIMES.txt | regex ^  elapsed_seconds n 101 sum_h 2.993 | exactly 1
C57 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 12 | contains "486,484 个物理中心"
C58 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 12 | contains "raw80 有效 387,903 个"
C59 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 5 | contains "170281533440"
C60 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 21 | contains "42,949,128,192"
C61 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 6988 | contains "a0009在241 GPU1接续"
C62 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 4304 | contains "种子 20261007、20261008 均从 142 的"
C63 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 3821 | contains "跨数据集的硬件差异只需披露"
C64 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  2 seed\(s\) serial: NDPNet ~12-25 09:42; DenseTNT ~12-19 21:05 to 12-21 13:42$ | exactly 1
C65 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "再取三个系统的算术平均"
C66 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\tools\k31_counts.py | 94433c85750b7471a85f82ca65f83abef320caf2e185f09185372dc3b7603e5d
C67 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\tools\schedule.py | 38e59201a27a1ef138b939571138ee37f69b2f744dc2d29befc335efba955f2c
C68 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\tools\nuplan_schedule.py | 59e8f726fed369699a492fe29012fe109069c167407b4391241dc579da4f0167
C69 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\tools\build_times.py | f440629b9ea1861c8c785041eb988a1c16a22d2d11b7ae98ae922b284ac52326
C70 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C71 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | de9f07496a5e9d3004a22c576bc7ad2a614a66a8667d683cdd8d282d95ba0a8b
C72 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 7026 | contains "重测第 3 支"
C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254$ | exactly 1
C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
C75 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^max L_w 239$ | exactly 1
C76 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex 30570188 ratio to main ledger 9.2658$ | exactly 1
C77 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex 12591428 ratio 3.8164$ | exactly 1
C78 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex 17978760 ratio 5.4493$ | exactly 1
C79 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  1 seed\(s\) serial: NDPNet ~12-16 20:18; DenseTNT ~12-14 01:59 to 12-14 22:18$ | exactly 1
C80 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  2 seed\(s\) serial: NDPNet ~12-22 16:36; DenseTNT ~12-17 03:59 to 12-18 20:36$ | exactly 1
C81 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  1 seed\(s\) serial: NDPNet ~12-19 13:24; DenseTNT ~12-16 19:05 to 12-17 15:24$ | exactly 1
C82 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^nuPlan scale 1.4509; NDPNet nuPlan seed ~140 h; DenseTNT nuPlan seed ~74-94 h$ | exactly 1
C83 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^nuPlan GPU-hours, 2 seeds per model: 428-469$ | exactly 1
C84 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^nuPlan GPU-hours, 3 seeds per model: 643-704$ | exactly 1
C85 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^NDPNet rate 3.0204 h/epoch .* seed 96.7 h$ | exactly 1
C86 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^DenseTNT seed range 51.0-65.0 h | exactly 1
C87 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^NDPNet 06 end ~12-06 23:27; NDPNet 07 end ~12-11 00:06$ | exactly 1
C88 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^DenseTNT 07 end ~12-07 19:30 to 12-07 20:23$ | exactly 1
C89 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex NDPNet 08 on GPU0 end ~12-15 00:45$ | exactly 1
C90 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\BUILD_TIMES.txt | regex START_TAIPEI=2026-12-02T22:12:55 | exactly 1
C91 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\BUILD_TIMES.txt | regex END_TAIPEI=2026-12-02T22:21:03 | exactly 1
C92 | line | T5\cl197_womd_probe_stage1\statistics_core.py | 47 | contains "for _ in range(100)"
C93 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 8876f0af1a80b22f644030f31d1249b8bbcf24f470a792ffcf6927dca91dd374
C94 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md | a6a7e9d1ede1890a8900fed7a9a053f5a69b9188296ff061c1de7a35b834f931
C95 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
N01 | nocode | 本句说两个训练进程同时读盘的竞争没有实测，不对任何代码作断言
```
