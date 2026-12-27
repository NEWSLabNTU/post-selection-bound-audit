# MTR nuPlan 留出读取：口径页（候选稿 01，不可签）

Tier 3 - 若有错，MTR nuPlan 留出那一次接标签会按错的范围去读，读过不能重来；恢复途径：签字前改本稿，签字后另出更正件 [N01]。
Action: none

写于 2026-12-25 11:28，主线总表（二）（Claude 对话）。收件：负责人；抄统筹。本页不放行任何构建、前向或接标签 [N02]。

## 一　结论

1. 留出的终点和读法不需要新登记。12 月 3 日签字的 MTR 复现登记已经写了，签字范围写明包含之后的留出读数 [C01][C02][C03][C04]。本页不改那份登记的任何一个字 [N02]。
2. 登记明文留到留出阶段再定的有两件：留出要不要做证书账本 [C05][C06]；接标签时私有记录里留什么 [C07]。本页请您定这两件，另加我的一项补充（第四节）[N02]。
3. 本稿还不能签。缺 MTR nuPlan 会话的走查，也缺我对几份上位文件其余章节的通读（第七节）[N02]。

## 二　已经签过字、本页照用的条文

|内容|出处|
|---|---|
|主终点是 N6 减 C-med，关键次要终点是 S 减 N6，S 减 C-med 作描述|[C02]|
|在开发集上拟合并冻结，再用到另行批准的留出录制上|[C08]|
|C-med、N6、S 各在 MTR 自己的开发集数据上拟合，读留出输入之前冻结；N6 与 S 是事先指定的，不在 MTR 开发集上重选|[C09]|
|留出的描述项（O1 到 O21、B1 到 B3）照搬；暴露的四个边际与紧宽两档剔除照搬|[C10][C11]|
|Δ_MTR 要三颗种子的开发集原生误差，在算出或看到任何策略增益之前锁定；不用两颗或一颗代替|[C12][C13]|
|投影与符号：MTR 的开发集行与留出行各自单列；同一批留出录制上的几个模型算一个共同样本|[C14]|
|证书读数的规则：正式打分和回执在先，证书在后；证书读数里选择、支持和 Δ 固定，不重新拟合|[C15]|
|评估的数值环境：三颗、开发集与留出集、正式账本与证书都在同一种卡、同一软件栈，负责人 12 月 12 日已定|[C16][C17][C23]|

## 三　请您定的两件（登记留到这一步的）

### 1　留出证书账本

- 我的建议：做全量，规则照开发集那一套 [C15][N03]。
- 理由：证书回答“换一种装批，读数还在不在”。MTR 在开发集上两种装批的差超过了登记线，查因的结论是单精度舍入经地图折线选取放大 [C24][C18]。所以这个模型的装批敏感是实有的。留出又是这一格读真值的那一次，读完不能回头补 [C19][N03]。
- 代价：12 月 13 日的推算是两张 4090、8 个进程约 27.7 小时，没有实测 [C20]。
- 备选：证书只覆盖原生输入和 S 实际选中的动作。两个终点能给出两种装批下的值；事后空间、安慰剂比和其余描述项没有证书版 [N03]。
- 什么会让我改主意：走查给出的实测吞吐表明全量证书会把留出读数推到论文用不上的日期。那时退到备选，由您定 [N03]。
- Wayformer 的同一个问题也是留到留出阶段定的 [C06]。它现在定成了什么，我没有查到：台账里“留出”与“证书”同现的条目我都看了，没有这一条 [N04]。建议两个模型用同一个做法 [N03]。

### 2　接标签时私有记录里留什么

- 建议留下这几样，都留在受限目录，不出主机 [N03]：
  - 每窗每个动作的标量误差：三秒 Top-1 ADE、保留六条里的最小 ADE、概率加权 ADE、三秒终点误差 [N03]；
  - 每窗各臂的误差、出手标志、所选动作的键 [N03]；
  - 三个决策量：N6 的决策分数、预测残差的范数、S 所选位移的范数 [N03]；
  - F0 特征与难度分数 [N03]。
- 未来坐标不留 [N03]。
- 理由：这样读后的分档、跨种子照搬、位移份额、与响应表的配对，都能从私有记录算，不需要第二次接标签 [N03]。MTR 的 WOMD 首读就差一点出这种事：登记要的一列程序算了不存，读完补不回，12 月 24 日才发现 [C26]。
- 留出登记把保留内容明文交给这一步定 [C07]。
- 待走查回答：现有接标签程序实际存哪些字段，上面哪几项要改程序 [N04]。

## 四　我的补充（待您确认）

同一次接标签里多算两组描述量。它们都是描述，不进终点层级，不与 Δ 比 [N03]。

1. 两个终点在另外三个指标下的值：概率加权 ADE、保留六条的最小 ADE、三秒终点误差；逐系统和三系统都给两条带 [N03]。理由：AutoBot 留出那次，这类补充分析的三系统行没有带，而最小 ADE 下 N6 减 C-med 的三系统点值为负 [C25]。MTR 这一格在读之前写定，就不会再缺 [N03]。
2. 留出集上的跨种子照搬：六个有向种子对，定义照开发集 B3 的读法 [N03]。理由：论文第一问在留出集上现在只有安慰剂比一个量 [N03]。AutoBot 留出有没有这一项，我没有查到 [N04]。

这两组是在 12 月 3 日签字之后才提出的，那时还不知道别的格的结果，现在知道了。论文里它们标为“在 MTR 留出读数之前、其他格读数之后写定的描述量”[N03]。

不建议现在加的：AutoBot 留出 v1.1 的位移份额那一套。有第三节第 2 件的保留，它读后可以不接标签补算 [N03]。

## 五　请 MTR nuPlan 会话在走查里回答的

|问题|为什么要|
|---|---|
|留出窗口与 AutoBot 留出文件逐键相同吗；合格车日数和录制数各是多少（不看标签）|几个模型在同一批留出录制上才能并列 [C14]；留出登记要求同一份数据在一台机器上构建 [C21]|
|从 08 检查点到留出接标签的每一步，各在哪台主机，实测或推算各要多久|排期，以及证书的取舍 [N03]|
|接标签程序存哪些字段；第三节第 2 件和第四节各要改哪几行|读后补不回 [N03]|
|开标签之后会停下整次运行或合并的规则，逐条列；能不看标签先查的先查|NDPNet 的首读今天就停在这样一条规则上 [C27]|
|盲终拟合用哪台主机、哪个设备，与 AutoBot、Wayformer 是否一致|设备不同会改变难度分数的数值 [N03]|
|留出证书按全量和按备选各要多少卡时|第三节第 1 件 [N03]|

## 六　签字时请您填的

登记 12 月 3 日签字时，您声明不知道 AutoBot 留出和 Wayformer nuPlan 的结果 [C04]。本页写在那之后。签本页时请照实填下表。填“已知”不影响 12 月 3 日那份登记的效力，它决定的是第四节两组量怎么标 [N03]。

|结果|签本页时：已知 / 部分已知 / 未知|
|---|---|
|AutoBot nuPlan 留出的两个终点|〔签字时填〕[N02]|
|Wayformer、AutoBot、DenseTNT 的 WOMD 读数|〔签字时填〕[N02]|
|NDPNet 的 WOMD 读数|〔签字时填〕[N02]|
|MTR 的 WOMD 读数|〔签字时填〕[N02]|
|MTR nuPlan 开发集的任何打分结果|〔签字时填〕[N02]|
|Wayformer nuPlan 开发集或留出的结果|〔签字时填〕[N02]|

## 七　定稿前还差什么

- MTR nuPlan 会话的走查（第五节）[N04]。
- 我还没有通读的：留出登记第 3 到 7 节和第 11 节；Wayformer nuPlan 计划第 2 节的逐项条文；装批修订全文；MTR 设计页 [N04]。本稿引到的行我都对过原文。没有引到的章节里若有与第三、四节冲突的条款，定稿时改 [N04]。
- 定稿后送一轮窄的跨家族复核（OpenAI 接口），再请您签 [N03]。
- 留出输入用 241 上 AutoBot 留出线已有的转换后场景来建，要您点名授权；统筹已向您提请，不在本页 [C22]。

## 八　时间

这一格在 08 检查点之后还有这些步骤：08 的两套账本，三颗打分与 Δ 锁定，第一轮，盲终拟合，留出构建，留出两套账本，接标签 [N03]。现在没有实测排期。12 月 13 日推算的留出接标签时间是 12 月 23 日到 27 日 [C20]。08 检查点到今天我没有查到到位的记录 [N04]。照此这一格会越过 12 月 29 日（推断）[N03]。请统筹按走查给的实测重排 [N03]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 199 | contains "Keep primary N6 minus C-med, key secondary S minus N6, and descriptive S minus C-med."
C03 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 397 | contains "The scope includes development readings and later held-out frozen-policy readings"
C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Held-out certificate scope decided there"
C06 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 87 | contains "Whether a held-out certificate ledger is built"
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 199 | contains "Fit and freeze on development, then apply to the separately approved held-out recordings"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 124 | contains "Carry endpoint hierarchy, coverage"
C11 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 125 | contains "Carry history census and held-out four-flag margins"
C12 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "calculate and lock that scale before computing or seeing any formal or certificate policy gain"
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 169 | contains "Do not replace it with the mean of two passing seeds"
C14 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "Publish separately named MTR development and MTR held-out rows"
C15 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 89 | contains "there is no certificate refit"
C16 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 9 | contains "三颗、开发集与留出集、正式账本与证书都在 RTX 4090、同一软件栈"
C17 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 8 | contains "要，马上安排"
C18 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 14 | contains "原因是单精度舍入经地图折线选取放大"
C19 | line | T5\cl_mainline_owner_20261225\OWNER_CONSULT_AND_MTR_NUPLAN_HELDOUT_20261225.txt | 6 | contains "MTR nuPlan留出集肯定要做"
C20 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 4 | contains "含留出证书 27.7 h"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "同一份数据只在一台机器上构建，不跨机器拼接"
C22 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 18 | contains "需负责人点名授权"
C23 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 7 | contains "评估全部改到 118 两张 4090"
C24 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 12 | contains "查明超线原因"
C25 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 3 | contains "计划要求的三系统带缺"
C26 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_20261225.txt | 15 | contains "程序算了不存，读完补不回"
C27 | sha | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 8d507fbde6939c3b3bf3d4ac0cdeb9adebafa359b597db01063c54aead878f5a
N01 | nocode | 分级说明
N02 | nocode | 本页的状态、范围与待填项
N03 | nocode | 主线总表的建议、理由、备选与推断
N04 | nocode | 未核或未查到的事项及找过的范围
```
