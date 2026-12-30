# MTR nuPlan：08 的两句处置，和留出集的关键路径

Tier 3 - 若这里判错，08 会带着没说清的数值差去评开发集，留出随后按错的次序开；恢复途径：本件不批任何读取，签字以前都能改 [N01]。
Action: none
写于 2026-12-29 12:23，主线总表（二）（Claude 对话）。收件：负责人；签字以后由他转统筹 [N01]。不含任何评分结果 [N01]。

## 一　现状

- 留出集是主线，负责人 12 月 25 日已定要做 [C01]。准备件早已写好；我查到的件里，正式的留出输入、账本、接标签都没有起 [C02][N02]。
- 留出要等三颗开发集评分齐、Δ_MTR 锁定、策略冻结 [C03]。06、07 在等评分；**08 停在两个硬停点上** [C04][C05]。
- 08 的查因 12 月 28 日 10:20 已经全部结束 [C06]。此后没有人把处置再送给负责人 [N02]。12 月 29 日的主线状态表里没有 08，也没有 MTR 留出 [C07][N02]。

## 二　08 该不该照 06、07 处置

| 核对 | 06 | 07 | 08 |
|---|---|---|---|
| 换次序：12,800 次里超过 1 毫米 | 3,850 [C08] | 3,781 [C09] | 3,914 [C10] |
| 换次序：首选换了 | 14 [C08] | 13 [C09] | 0 [C10] |
| 换次序：最大差（毫米） | 1,157 [C11] | 630 [C12] | 308 [C10] |
| 双精度四条 | 第 2、3 条不过 [C11] | 第 2、3 条不过 [C12] | 第 2、3 条不过 [C13] |
| 最近邻四条 | 全过 [C14] | 全过 [C15] | 全过 [C06] |
| 装批：超过 1 毫米的动作 | 2,127 [C16] | 2,475 [C34] | 2,238 [C17] |
| 装批：首选换了 | 3 [C18] | 3 [C18] | 6 [C18] |
| 装批查因五条 | 全过 [C16] | 全过 [C34] | 全过 [C17] |

- **判断：同一种原因，照 06、07 处置** [N02]。双精度那两条不过，正是并列邻居造成的样子：双精度治不了并列 [C19]。06、07 签字时也是这两条不过 [C11][C12]。
- **08 不同的一处：装批的尾巴重一些。** 首选差超过 1 毫米的动作有 36 个，另两颗是 13 和 15 个 [C20]。256 万个动作里仍是极少数；正式账与证书账并列报，读者看得见 [N02]。
- 12 月 28 日负责人对装批答“暂不签” [C21]。那时换次序的查因还没有做 [N02]。现在两件都有了结果，所以再请一次 [N02]。
- **什么会改变判断：** 评分以后，08 的事后上界在两种装批之间差出超过这一格自己的区间 [N02]。

## 三　请负责人签的两句

签这两句不等于开标签；08 的判定与评分各自另批 [N01]。

**句一，打乱次序超线（08）** [N01]：

> MTR nuPlan 08 的打乱次序核对超过 1 毫米线，我已知悉。原因与 06、07 相同：模型挑最近 7 个邻居时，等距的地图折线按输入次序取舍，另有单精度舍入。1 毫米线不改，结果照“超线”登记，双精度查因照“未过”登记。两份账里每个动作的对象次序固定；在此前提下，这一颗的开发集评分不因这一项被拒。

**句二，装批差异（08）** [N01]：

> MTR nuPlan 08 正式账与证书账的全量比较有超过 1 毫米的差，我已知悉。原因已查明：单精度舍入，被等距地图折线的取舍放大。处置：以正式账为准，证书账不替换正式账，留在比较里；首选不同的动作照登记计数并报告。

- **作用：** 解开 08，三颗才凑得齐 [N02]。
- **会改什么：** 08 可以准备评分；数、线、判据都不变 [N02]。
- **花费：** 两句签字 [N02]。
- **不做会丢什么：** 三颗的合并、Δ_MTR 和整个留出集都走不下去 [C03][N02]。

## 四　给统筹：现在就能并行的

1. **主线表补两行：开发 08、MTR 留出。** 每次报进度都带上 [N02]。
2. **08 的评分准备。** 签字以后，把两件处置写成评分入口认的格式，备好 08 的判定与评分请批件，与 06、07 排在一起 [N02]。
3. **08 的账放哪里。** 两份约 92 GB [C22]。241 的 home 剩 194 GB，evo 剩 167 GB [C23][C24]。一份放一边，两边都还在 100 GB 以上 [N02]。
4. **留出六套账放不进 241。** 原计划接标签前全部拷到 241 本机盘 [C25]；六套约 533 GB [C26]，两个盘现在合起来只剩约 361 GB [N02]。请先定办法 [N02]。我的建议：在开标签以前，从 Lab Drive 逐颗核摘要，把接标签要用的轨迹抽出来放在本机，原账留在 Lab Drive [N02]。这改动接标签的读入方式，要在开发集上先证明与直接读账逐位相同 [N02]。
5. **接标签程序第 3 版现在就写。** 要补的四类已经列清：供体重选、各臂另两个指标、严格数值界、N6 起点 [C27]。只用开发集与造的标签验 [N02]。
6. **第一轮策略与终拟合的起跑件先备好** [N02]。参照 Wayformer，第一轮约 13.8 小时 [C28]。

我这边欠一件：**留出口径页还停在 12 月 25 日的候选稿** [C29]。它不挡 08，也不挡开发集评分；它挡留出放行 [C30]。

## 五　时间（估计，不是承诺）

| 步 | 用时 |
|---|---|
| 三颗开发集判定与评分、锁 Δ | 约 2 天，看请批快慢 [N02] |
| 第一轮策略、终拟合 | 约 1 天 [C28][N02] |
| 留出正式账三颗 | 13 到 21 小时 [C31] |
| 留出证书账三颗 | 一张卡 61 到 136 小时 [C32]；两张卡约减半 [N02] |
| 接标签 | 1 到 2 小时，另加备数据 [N02] |

合计约一周 [N02]。若 08 今天签、06 与 07 明天能评，留出读数大约在 1 月 6 日到 9 日 [N02]。摘要是 1 月 14 日，全文是 1 月 22 日 [C33]，赶得上，但没有多少余量 [N02]。

```claims
C01 | line | T5\cl_mainline_owner_20261225\OWNER_CONSULT_AND_MTR_NUPLAN_HELDOUT_20261225.txt | 6 | contains "MTR nuPlan留出集肯定要做啊"
C02 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 3 | contains "留出放行、构建、接标签都还没有批"
C03 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 185 | contains "三颗开发集评分齐，Δ_MTR 锁定"
C04 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 115 | contains "3,914 / 12,800 组超过 1 mm"
C05 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 117 | contains "本人暂不签例外"
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_J01.txt | regex ^REVIEW .*"N1": true, "N2": true, "N3": true, "N4": true.*"state": "checked" | exactly 1
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29I_r3.md | bdc2774b9bc03b0cf3c81b698f03eec6220f23f38b323f9ee8ba621aff100d8d
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_10.txt | regex ^B10 06 .*"over_1mm": 3850, .*"top1_changes": 14 | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_10.txt | regex ^B10 07 .*"over_1mm": 3781, .*"top1_changes": 13 | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt | regex ^B10 .*"max_xy_mm": 308\.428.*"over_1mm": 3914, .*"status": "over_line", "top1_changes": 0 | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^CAUSE 06 .*"max_gap64_mm": 1157\.303.*"D1": true, "D2": false, "D3": false, "D4": true | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^CAUSE 07 .*"max_gap64_mm": 629\.7155.*"D1": true, "D2": false, "D3": false, "D4": true | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01_flags01.txt | regex ^D01_FLAGS .*"D1": true, "D2": false, "D3": false, "D4": true | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^NEAR 06 .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass" | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^NEAR 07 .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass" | exactly 1
C16 | line | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 75 | contains "2,127 个，五条全过"
C34 | line | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 75 | contains "2,475 个，五条全过"
C17 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 11 | contains "2,238 个，全部重算过，五条判据全过"
C18 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 37 | contains "首选换了的动作"
C19 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_NEIGHBOURS.md | 5 | contains "这不是舍入，双精度治不了"
C20 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 50 | contains "08 有 36 个 [C08]，07、06 是 13 个和 15 个"
C21 | output | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_08_B01_P01_28.json | regex 暂不签，维持原停点 | exactly 1
C22 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 99 | contains "两份约 92 GB"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 114 | contains "sample home free bytes 194055577600"
C24 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 121 | contains "sample evo free bytes 166962868224"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 126 | contains "把六套账拷到 241 本机盘"
C26 | output | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt | regex ^one ledger 88\.8 GB, three 266 GB, six 533 GB | exactly 1
C27 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 184 | contains "把供体重选、各臂另两个指标、严格数值界、N6 起点这一项一次加齐"
C28 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 144 | contains "约 13.8 小时"
C29 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261225_DRAFT01.md | 1 | contains "候选稿 01，不可签"
C30 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 184 | contains "口径页定稿"
C31 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 148 | contains "12.6 到 20.4 小时"
C32 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 150 | contains "60.6 到 135.2 小时"
C33 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 606 | contains "摘要目标为 1 月 14 日，全文目标为 1 月 22 日"
N01 | nocode | 本件的定级、收件、性质，与请负责人签的句子
N02 | nocode | 我的判断、建议、估计，和我查到的缺口
```
