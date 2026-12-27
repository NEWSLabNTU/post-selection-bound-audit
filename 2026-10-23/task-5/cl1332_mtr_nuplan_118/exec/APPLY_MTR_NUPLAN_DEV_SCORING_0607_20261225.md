# MTR nuPlan 06、07 开发集评分：申请

Tier 3 - 评分要打开开发集标签，每颗每个用途只有一次，用掉补不回；恢复途径：本件只是申请，没有读标签，没有评分 [N01]。
Action: none

写于 2026-12-25 18:12，MTR nuPlan 会话（Claude Code）。交统筹验，再转负责人批 [N01]。配套两件：同目录的走查 `WALK_…`、证据清单 `EVIDENCE_…`。

## 先看四条

1. **06、07 可以先于 08 评。** 登记是逐颗来的，见第一节 [C01]。
2. **今天还不能开标签。** 差四件：打乱车辆次序的核对两颗都超过 1 mm 线，原因已查清，怎么处置要裁定；两份装批处置要负责人签；账本还没拷到 241；全量没有演练过。见第三、第五节 [N02]。
3. **每颗开两次标签：** 先可用性判定，约 21 分钟；过了再打分，约 2 小时半。这是 Wayformer 07 在 241 上的实测 [C02][C03]，窗数相同，MTR 自己没有量过全量 [N03]。
4. **打分不占 118 的显卡。** 08 的两份账仍然是 GPU1 上最先的事 [N02]。

## 一　登记怎么说

|问|答|出处|
|---|---|---|
|能不能一颗一颗评|能。“**逐种子**使用固定末 epoch……依访问门在 matched 作 F3，再按登记打分”|Wayformer 计划第 327 行 [C01]。MTR 计划第二版照它移植，负责人 12 月 3 日已签 [C26]|
|一颗评完能用来做什么|报它自己的原生误差、数值核对和单颗描述|MTR 计划第 257 行 [C04]|
|什么必须等三颗齐|阈值、B\*、冻结策略 [C01]；Δ_MTR 要在看任何策略收益之前锁定，用三颗的原生误差 [C05]|同左|
|负责人说过没有|12 月 13 日：“行，那就06先往下走。” [C06]|CL1108|

**有一行可以读成另一个意思。** MTR 计划第 365 行把各颗的判定、打分和 Δ 写在“三颗齐”这一阶段里 [C07]。我读作阶段的范围，不是开评的条件，因为逐颗的条款更具体 [N04]。请统筹确认这个读法。

**所以先评的好处和边界：** 能早知道 06、07 可不可用、原生误差多大。Δ_MTR、策略、跨颗平均、留出都还要等 08 [C01][C05]。

## 二　申请什么

|次序|颗|用途|读多少标签|得到什么|
|---|---|---|---|---|
|1|06|可用性判定|795 窗，40 天|两项比较：六条最小误差对 K6，首选误差对匀速外推。两项均值和 95% 上界都要小于 0 [C08]|
|2|06|打分|2,915 窗|先正式账，存好回执，再证书账 [C09]。每个动作的首选、六条最小、加权三种误差|
|3|07|可用性判定|同 06|同 06|
|4|07|打分|同 06|同 06|

- 前一次对完访问日志，才开下一次。判定不过，这一颗就不打分 [C10]。
- **不算、不打印任何策略收益；不存未来坐标；不算 Δ_MTR。** [N02]
- 程序是 12 月 12 日那一套。06 的包在 241 上用真实预测加合成标签演练过，40 项全过 [C11]。06、07 两个包今天都在本机绑好了正式账的索引，单测各 13 项全过 [C12][C36]。
- 程序从 Wayformer 07 用过的打分包改来，改了读 64 条候选、保留六条的地方，逐处差异全文在 `DIFF_vs_wayformer_s07.diff` [C62]。打开标签那一段只换了登记摘要、种子和日志标题 [N05]。

## 三　开标签以后会停下来的

“花掉”是说这颗这个用途的一次读取就没了。逐步的代码行号在走查里。

|会停的情形|花掉吗|不碰标签先查的结果|
|---|---|---|
|标签文件的摘要不对|花掉|同一个文件，Wayformer 07 两次打开摘要都对 [C13][C14]。放行当天只看大小和修改时间 [N02]|
|某窗的标签损坏、分组或链接异常|单窗损坏只搁置那一窗；分组异常整次停|Wayformer 07 用同样的检查读完 2,915 窗，没有失败文件，正式回执通过 [C14][C63][C64]|
|某窗读两次|花掉|06 演练里每窗只读一次 [C15]|
|两份输出目录都写不下|花掉|**没查**，要上 241 [N03]|
|读账本出错或断线|花掉|账本现在只在 Lab Drive。**要先拷到 241 本机盘**，见第五节 [N02]|
|进程被终止（内存不够、重启）|花掉|**没查**。全量的内存没量过 [N03]|
|证书账打分出错|不花掉正式结果。证书得分缺，不再开标签|注错演练过，正式结果保住 [C16]|
|严格数值界出错|不停，只记缺 [C17]|演练过|
|可用性判定不过|该颗到此为止|没法先查|
|“正向并列须为零”（CL176）|本次打分没有这一条 [N05]；后面算可加性时有。NDPNet 今天就停在这一条 [C18]|首选轨迹完全并列的替换动作，两颗都是 0 个 [C53]|

开标签**之前**就会拒绝的（绑定、回执、名单、分组、判定结果），演练里逐项改错，全部被拒 [C19]，不花标签。

## 四　读标签前的核对，今天做了什么

都在 118 上做，不读标签 [N05]。前五行是登记点名、每颗都要做的。

|核对|06|07|
|---|---|---|
|输入对不对：原生输入一致、写回复原、身份不重复（T1、T2、T4）|100 窗 146,358 个动作全过 [C29]|同左，两颗输入相同|
|空槽位填别的数，输出变不变（T3）|不变：959 个未满槽输入、3,100 个删除输入，三种填法全部逐位相同 [C47]|不变：959 个未满槽输入、3,100 个删除输入，三种填法全部逐位相同 [C48]|
|同一输入再跑一遍（T5）|逐位相同，4,059 个输入 [C47]|逐位相同，4,059 个输入 [C48]|
|打乱周围车的槽位次序|**不过线。** 12,800 次换法里 3,850 次超过 1 mm，最大 1,157 mm；首选换了 14 次 [C40]|**不过线。** 12,800 次换法里 3,781 次超过 1 mm，最大 630 mm；首选换了 13 次 [C41]|
|换批次、换批内位置|超过 1 mm 的已查明，是单精度舍入 [C33]|同左 [C34]|
|替换动作逐个重建，和账本对摘要；槽位次序|2,563,170 个动作全对 [C24]|2,563,170 个动作全对 [C25]|
|打乱次序超线的查因一：换双精度|**不是舍入。** 双精度下最大差仍是 1,157 mm，四条里两条不过 [C42]|**不是舍入。** 双精度下最大差仍是 630 mm，四条里两条不过 [C43]|
|打乱次序超线的查因二：最近邻并列|**查清了**，四条全过 [C44]|**查清了**，四条全过 [C45]|
|两种装批差超过 1 mm 的动作查因|2,127 个，五条全过 [C20]|2,475 个，五条全过 [C20]|
|完全并列的动作|0 个 [C53]|0 个 [C53]|
|账本索引|两种装批都建好，各 2,915 窗、2,563,170 个动作 [C52]|同左|
|装批比较回执|全量比完，状态“待处置”：最大差 355 mm，首选不同 3 个 [C49]|全量比完，状态“待处置”：最大差 181 mm，首选不同 3 个 [C50]|
|原位写回对照，登记只要 07 做|不用做|排在 08 的核对后面，自己跑，还没结果 [N03]。入口不查这一项 [N05]|

**T3 是今天才发现漏了的。** 登记写明每颗末轮检查点各做一次，时间在该颗开发集打分之前；有差异只登记，不挡打分 [C31][C32]。06、07 之前都没有这份记录 [N03]，今天补做。

### 打乱次序为什么超线

**模型在挑“最近的 7 个邻居”时，一样远的按排列次序取。** 编码器给每个对象和每条折线找最近的 7 个邻居。地图里有许多折线到同一点的距离完全相等；算子按扫描次序留一个，扫描从车辆开始，所以换车辆次序会换掉并列的那个 [N05]。

- 每颗 12,800 次换法里，6,505 次有邻居变了，共 13,934 行。换进换出的全是地图折线，而且全都和第 7 近的一样远：12,784 行距离完全相等，其余的相对差不到千万分之一，单精度分不出来 [C46]。
- 邻居没变的 6,295 次：双精度下最大差 06 是 1e-10 mm、07 是 2e-10 mm，一次例外都没有 [C44][C45]。
- 邻居变了的 6,505 次：把原来的邻居放回去，双精度下最大差两颗都降到 1e-10 mm [C44][C45]。
- 单精度下放回原来的邻居，06 没有一次超过 1 mm，07 剩 1 次，最大 5.2 mm，是舍入 [C44][C45]。

所以差只来自两件事：并列的邻居，和单精度舍入 [N05]。

**对打分的首选轨迹影响多大。** 每个动作取四种次序里最差的一次，看原来那条首选轨迹自己平均动了多少。首选换成另一条的 14 次和 13 次 [C40][C41]，不在这个数里：

|颗|中位|第 99 百分位|最大|超过 1 mm 的动作|
|---|---:|---:|---:|---:|
|06|0.0006 mm|5.8 mm|20 mm|3,200 个里 274 个 [C58]|
|07|0.0006 mm|2.6 mm|19 mm|3,200 个里 189 个 [C59]|

**意味着什么：**

- 两份账里每个动作的车辆次序是定死的，两种装批用同一次序；这 3,200 个动作不换次序重算，和证书账没有一个不同 [C40][C41]。得分能重现。
- 论文里不能写“MTR 的输出与车辆次序无关” [N04]。
- 删一辆车、换一辆车也会挪动后面的次序，所以单个动作的收益里可能混有这一项 [N04]。量级参照上表，读结果时要一并报。

**地图并列的清点还没做全。** 第二版计划要 MTR 自己数一次 [C35]。今天只在 100 窗上数了编码器这一处，84 窗有并列 [C60]；其余的窗没有数 [N03]。它影响解释，我读作不挡打分 [N04]。

## 五　开标签前还差的

|件|谁做|要什么|用时|
|---|---|---|---|
|打乱次序超线的处置|负责人定，文件我来备|见第七节第 2 条 [N02]|—|
|账本拷到 241 本机盘，逐片核摘要|我|241 登录；一颗约 92 GB，两颗 183 GB，空间没查过 [N03]|按 118 今天的读速，一颗约 1.3 小时 [N03]|
|部署两个包，核评估名单。索引摘要今天已写进去 [C12][C36]；第七节第 2 条批了，就换成候选包 [N02]|我|241 登录|不到半小时 [N03]|
|全量合成标签演练，量内存和用时；加上打乱次序处置件的该过和该拒两种情形|我|241 登录|约 3 小时 [N03]|
|装批处置件，06、07 各一份|负责人签|签一句：原因已查明，证书账留在比较里 [C20]|—|
|访问日志排队|日志保管方|统筹安排|—|
|GPT 侧复核，负责人签字|统筹|两件走查和证据|—|

## 六　118 GPU1 时间线

|件|GPU1 小时|依据|
|---|---|---|
|08 开发集：核对|1.8|07 实测 [C21]|
|08 开发集：正式账|2.2 到 3.5|06、07 实测 [C21]|
|08 开发集：证书账|10.4 到 23.2|06、07 实测 [C21]|
|08 开发集：超 1 mm 的查因|5.0 到 7.4|07、06 实测 [C21]|
|**08 开发集合计**|**19.5 到 36.0**|[C21]|
|**三颗评分**|**0**|在 241 的 CPU 上，每颗约 3 小时 [C02][C03]|
|留出正式账，三颗|12.6 到 20.4|按动作数外推 [C22]|
|留出证书账，三颗|60.6 到 135.2|按动作数外推 [C22]|
|留出超 1 mm 的查因，三颗|29.3 到 43.1|按动作数外推，可在别的卡上做 [C22]|

- 下限是 06（独占一张卡），上限是 07（和别人共用）[C21]。118 两张卡现在都有别人的进程，请按上限排 [N03]。
- 不算查因，08 开始到留出证书账结束，GPU1 要 93 到 192 小时，合 3.9 到 8.0 天 [C23]。这里没有算签字、评分、拟合的等待 [N03]。
- 08 的检查点 15:54 到了，842 个张量和训练侧摘要全部相同 [C27]。无标签核对 16:07 已起跑 [C28]，两张卡逐位相同这一项已过 [C61]，其余还在跑 [N03]。今天我给 06、07 做的查因和它共用 GPU1，其中一项等显存从 16:38 等到 16:55 [N05]，所以 08 这次核对会超过 1.8 小时 [N03]。两份正式账还等 08 的放行件 [N02]。

## 七　请批

1. 读法：06、07 先于 08 评（第一节）。
2. **打乱次序超线怎么处置。** 登记写的是“T5、置换或改批超差先调查后解释” [C30]，没有说不许打分；是评分入口自己只认“通过” [C55]。我建议：
   - 1 mm 线不动，结果照“超线”登记，原因写明 [N04]。
   - 入口加一处：只有“原因已查明”和“负责人签字”两件都绑定到这份回执，才放行；少一件、错一件都照旧拒绝 [N04]。
   - 候选已写好，没有启用 [N02]：`exec\scoring_prelaunch\b10_candidate\bundle_s06\DIFF_vs_bound.diff`，两颗改动相同，SHA-256 `d3f7599379b3bf4474f3853ab9ea852695f9b040a177ade6264ef744e217e14d` [C56]。本机试了 18 种情形，该过的 2 种过，该拒的 16 种全拒 [C57]。
   - 另一条路是改模型的并列规则。那样三颗的账全要重跑，算的也不再是原来的模型，我不建议 [N04]。
3. 准我登录 241，只做第五节那几件不读标签的准备。
4. 上面齐了以后，再请负责人逐次签四次读取。**本件不请求现在开标签。**
5. **08 的放行件请先备着。** 生产程序只认写明下面两份作业摘要的放行件。08 的无标签核对全过才用得上；有一条不过就不起，报负责人裁 [N02]。
   - 正式账 `prod_formal_s08.json`：`2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f` [C65]
   - 证书账 `prod_certificate_s08.json`：`511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c` [C66]

## 八　顺带请定

开发集评分现在不存逐动作三秒终点误差，和 Wayformer 开发集一样 [N05]。留出那边已打算存。要让两边对齐，就得在这次开标签之前加；标签关上之后补不了 [N04]。我建议加一列，代价可忽略；但这样就和 Wayformer 的开发集存法不同，所以请统筹定。

```claims
C01 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 327 | contains "\| nuPlan 训练及标签前验收 \| 逐种子使用固定末 epoch"
C02 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^EVENTS .*2026-12-08T00:28:49\.503743.*2026-12-08T00:49:44\.218091 | exactly 1
C03 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^EVENTS .*2026-12-08T01:46:58\.382650.*2026-12-08T04:17:07\.898987 | exactly 1
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 257 | contains "One authorized usable checkpoint can support its own native error"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 167 | contains "calculate and lock that scale before computing or seeing any formal or certificate policy gain"
C06 | line | T5\cl1108_ruling_mtr_nuplan_s06_first_and_correction\RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md | 18 | contains "行，那就06先往下走。"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 365 | contains "\| Three eligible development systems \| Under later release: own F3 dispositions"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 318 | contains "nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 89 | contains "Formal scoring and its receipt precede certificate scoring in the same authorized access after F3"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\preconditions.py | 63 | contains "f3['passed'] is True and"
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^REHEARSAL PASS 40/40 \[\]$ | exactly 1
C12 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\test_units_s07_bound.txt | regex ^UNITS PASS 13/13$ | exactly 1
C13 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^CHECK access_h5_digest PASS$ | exactly 1
C14 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^(READ_COUNT 2915)$ | exactly 1
C15 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^PASS R05 every label window read once  | exactly 2
C16 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^PASS R13 formal result survives: certificate_read  | exactly 1
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\scoring.py | 183 | contains "rigorous_enclosures='undetermined')"
C18 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 29 | contains "规则**：某窗的交换增益矩阵里"
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6931_10.4.42.241\stdout.txt | regex ^PASS R03 refused before the label file:  | exactly 38
C20 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_118_SUPP01_CAUSE_20261224.md | 10 | contains "07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过"
C21 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex ^08 development on GPU1: checks 1\.8 h, formal 2\.2 to 3\.5 h, certificate 10\.4 to 23\.2 h, cause 5\.0 to 7\.4 h, together 19\.5 to 36\.0 h$ | exactly 1
C22 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex ^held-out, three seeds: formal 12\.6 to 20\.4 h, certificate 60\.6 to 135\.2 h, cause 29\.3 to 43\.1 h$ | exactly 1
C23 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | regex GPU1 only: 93 to 192 h, 3\.9 to 8\.0 days$ | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_rank_01.txt | regex ^ecd7b45e4a027ef1a94f2232954cffd12a21798b3343300761db276abb2d4bda  | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_rank_01.txt | regex ^601f4c38d0de7700f162c6a36db73be0cd16928c931ec328cab0c5f8de60240e  | exactly 1
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "The owner signs nuPlan §8.6 and its dependencies"
C27 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_ckpt_local_01.txt | regex ^TENSORS ."state": 842, "checked": 842, "wrong": 0, "missing": 0 | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_start_01.txt | regex ^2026-12-25T16:07:24\+08:00 start gpu0_formal_off_s08 try 1$ | exactly 1
C29 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_01.txt | regex ^T124 \{.*"actions": 146358, .*"status": "pass", "windows": 100 | exactly 1
C30 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 71 | contains "T5、置换或改批超差先调查后解释。"
C31 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 373 | contains "时点：每个种子的最终 checkpoint 各做一次，在该种子的 dev 打分之前。"
C32 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 383 | contains "T3 的差异不阻塞打分"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 10 | contains "四组超线的原因都是单精度舍入"
C34 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 11 | contains "四组超过 0.1 mm 的差异都查明了"
C35 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 111 | contains "effective-tie principle needs MTR's own inventory"
C36 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\test_units_s06_bound.txt | regex ^UNITS PASS 13/13$ | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_10.txt | regex ^B10 06 .*"over_1mm": 3850, .*"status": "over_line", "top1_changes": 14 | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_10.txt | regex ^B10 07 .*"over_1mm": 3781, .*"status": "over_line", "top1_changes": 13 | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^CAUSE 06 .*"max_gap64_mm": 1157\.303.*"D1": true, "D2": false, "D3": false, "D4": true | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^CAUSE 07 .*"max_gap64_mm": 629\.7155.*"D1": true, "D2": false, "D3": false, "D4": true | exactly 1
C44 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^NEAR 06 .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass" | exactly 1
C45 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^NEAR 07 .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass" | exactly 1
C46 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^GEO 06\+07 .*"orders": 12800, "orders_changed": 6505, "rows_changed": 13934, "rows_exact_tie": 12784, "rows_map_only": 13934, "rows_tied": 13934,  | exactly 1
C47 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^T3 06 .*"repeat_bitwise": true.*"status": "invariant", "support_as_registered": true | exactly 1
C48 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^T3 07 .*"repeat_bitwise": true.*"status": "invariant", "support_as_registered": true | exactly 1
C49 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^PACKING 06 .*"receipt_sha256": "55270a18e161d05f983f783f0fb9f826156647523d161fa15573b23c7dc2a505" | exactly 1
C50 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^PACKING 07 .*"receipt_sha256": "94593ef5a523dd70ba0dfb484a8fd61850a28f092e66b9d811848cd41f3bf711" | exactly 1
C52 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^IDX index_[a-z]+_s0[67]\.out INDEX .* windows 2915 actions 2563170$ | exactly 4
C53 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_08.txt | regex ^TIES 0[67] .*"tied": \[\], "totals": \{"as_native": 0, "groups_same_input": 0, "groups_same_slot": 0, "repeated_inputs": 0, "replacements": 2484681 | exactly 2
C55 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\preconditions.py | 48 | contains "== (gate, 'pass', 'production', ws)"
C56 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\b10_candidate\bundle_s06\DIFF_vs_bound.diff | d3f7599379b3bf4474f3853ab9ea852695f9b040a177ade6264ef744e217e14d
C57 | output | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\b10_candidate\test_s06.txt | regex ^ORDER_GATE PASS 18/18$ | exactly 1
C58 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_near_extra.txt | regex ^TOP1 06 .*"max": 20\.1880.*"over_1": 274,  | exactly 1
C59 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_near_extra.txt | regex ^TOP1 07 .*"max": 18\.7311.*"over_1": 189,  | exactly 1
C60 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_near_extra.txt | regex ^TIES_BY_KIND .*"windows_with_any_boundary_tie": 84 | exactly 1
C61 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_read_05.txt | regex ^PASS K4[fc] equal 18832 of 18832$ | exactly 2
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\DIFF_vs_wayformer_s07.diff | 8bf15f4ecf210beba3d4b7e2b6b5a5b3bfc586534eec2c9a9ce9a51c2ccbd9f9
C63 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^CHECK no_failure_files PASS$ | exactly 1
C64 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt | regex ^CHECK formal_receipt_passed_primary_equals_backup PASS$ | exactly 1
C65 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C66 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
N01 | nocode | 分级说明、收件人和配套文件
N02 | nocode | 我的安排或承诺
N03 | nocode | 没有查、没有量或还没有结果的事项；估算的依据写在同一行
N04 | nocode | 我的读法或建议，等统筹定
N05 | nocode | 由代码和回执直接读出的事实
```
