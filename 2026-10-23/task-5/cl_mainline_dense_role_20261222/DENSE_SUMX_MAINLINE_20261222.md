# DenseTNT 补充汇总放回论文主线：更正与对照

Tier 1 - 若对照有误，会把已有的结论当成新发现，或漏掉主线表格真正缺的一行。可从所列原件恢复。
Action: none

2026 年 12 月 22 日，台北。Claude 对话写给负责人。更正[上一份读数](DENSE_SUMX_READING_20261222.md)的 §1 第 2 条、§3 的“这对论文意味着什么”一段、§6 的一处推断和 §8 第 2 条，原件不动，其余数值不变。DenseTNT 数值同级保护，不外发。没有连服务器，没有读标签、逐窗文件或私表。单位 mm。〔[C01][C02]〕

## 1　我错在哪

1. **把已有的结论说成了新发现。** “去掉一个对象后预测可能更准”是删除一侧已有的结论，Beyond Accuracy 就是做这个的，我们 11 月 22 日已把它定为删除侧最近的先行工作。〔[N01]〕我写“对论文最有分量的新读数”之前没有去查写作备忘和查新记录。
2. **没有对照主线总表。** 总表（四）§5.1 已经有“删除、抽一名换入者、抽 32 名、穷尽全部”这张表，结论是“单列本身没有显示稳定优势，允许事后多选才出现大差额”。〔[C03][C04]〕我的“七成来自删”只是这句话在 DenseTNT 上换了一种算法，不是新的一条。
3. **因此要错了字段。** 上一轮我给导出列的清单是按自己想看的量列的。总表那张表在 DenseTNT 上要用的数，读取程序当时已经算好并写进了各颗汇总，我没有列进去。〔[C05]–[C07]，§3〕
4. 上一份 §6 说投影一项“事后补不出来”，这个推断错了，见 §4。

以后的做法：读任何结果之前，先把总表的三问和“最容易被推翻的句子”那张表摆出来，逐行问这次的数落在哪一行。涉及“新不新”的话，先查写作备忘和查新记录。

## 2　这次取回的数，落在总表的哪一行

总表（三）的摘要句有三段：知道未来能挑出好动作；同一先验下一次输出修正已能降低误差；再换对象还剩多少增量，依赖实现和数据域。〔[C08]〕

|总表里的句子或表|DenseTNT 这次给了什么|对这句话的作用|
|---|---|---|
|第二问。“一次修正可作强基线”〔[C09]〕|W4 在 36 列先验下为 11.671 [9.908, 13.426]，29 列为 12.100，判级都是甲类（A）|支持，且与先验列数无关|
|第二问。“再换对象的增量依赖实现和数据域”〔[C08]〕|W2 在两份先验下都是整带为负，−3.402 与 −3.739|从“依赖实现”加强为“符号随模型改变”。与 Wayformer 是同窗数、同槽位数、同折、同列数的对比|
|第二问。“已测 WOMD 的额外增量上端低于 1%”|两份先验下 W2 上端为 −1.862 与 −2.301，本格参照 5.028|没有推翻。三个 WOMD 模型的上端都低于各自参照|
|第一问。总表（四）§5.1 的删除、U1、U32、Uall 一表〔[C03]〕|这次只取回了两头：能换窗里最好一次删除 29.7 / 28.1 / 31.5，最好一次替换 35.9 / 34.8 / 39.3，相差 6.1 / 6.7 / 7.8|**方向与表里两个模型一致，但填不进表。** 表用的是至少 32 名候选的窗，这里是全部窗补零。中间两列没有取|
|第一问。“事后空间大不表示决策时价值大”，11 月 17 日定的框架点〔[N01]〕|六路重排的事后空间 220.5，是换对象空间的 6.0 倍。Wayformer 为 156.0 与 3.5 倍|把框架点的前一半（空间大小之比）推到两个新模型的 WOMD。后一半（同先验下各兑现多少）WOMD 上没有测|
|第三问。“选中动作胜过同窗均匀动作”〔[C10]〕|S 的原始改善 8.1，全体能换窗均匀随机换为 −0.94|方向一致，但两者的窗不同，不是总表定义的那个差。只作旁证|
|第三问。“选择的价值体现在哪里”|S 选中的替换里，只删占 61% 到 72%|登记的描述项。它说明 DenseTNT 上 S 的改善主要来自换出谁，是第三问的一条材料，不是标题|
|同上|四种只看历史的规则三颗平均 −0.15 到 +0.40|无带，三项未经正控。只能写“没有显示出可见的改善”|

**不该进摘要的**：删占七成、空间集中在 5% 的窗、底座弱。它们是解释材料。

**该进摘要的仍是上一份说明的那一条**：Wayformer 的事后空间比 DenseTNT 大而实得小，它直接回答核心问题。这一条的两个模型同为 31 槽位、5,858 窗，不受总表“支持不同不能排名”那句的限制。〔[C04]〕

## 3　主线表格真正缺的 DenseTNT 字段

读取程序对每窗算了 `alignment_raw_*` 和 `alignment_abstain_*` 各七项，即删除、U1、U32、Uall 及三段差，限至少 32 名候选的窗；还算了加性拟合的 R2 与留出 R2、最坏损失 W。它们进了各颗汇总的同一张统计表，带窗数、均值、95% 带和分位数。〔[C05]–[C07]〕这些正是总表（四）§5.1 那张表在 DenseTNT 上缺的一行，以及加性拟合在 DenseTNT 上的数，都在 241，没有取回。

取回它不需要真值、前向或重算，但要负责人另批一次只读导出。我建议与 §4 的那一步合成一次办。

## 4　投影与符号一项：原因、补法和 NDPNet 的放行条件

科研（11）第 2 版总报的三问，我的意见如下。〔[C11][C12]〕

1. **原因认可，属强推断。** 我在本机核了三处：状态文件里三颗都是完成，失败在合并读取，类别是找不到文件；合并读取要打开增补文件并核其摘要；正式部署树的清单有 96 个文件，其中没有 governing 目录。〔[C12]–[C14]〕241 上那条只读的存在性检查是工程核实，由统筹定。
2. **DenseTNT 这一项可以补，而且不用再读真值。** 合并读取只用三颗已存的投影产物、过门情况和窗名单，再加增补文件里的登记措辞。〔[C15][C16]〕各颗产物都是完成状态。这一步没有可调的地方，失败时也没有产出任何能影响判断的读数。建议批准只重跑合并读取这一步，条件见下面的批准原文。
3. **NDPNet 的 T1 首读**：原因既已查明，放行条件改为两条。包里带上这份增补。发令前用合成数据经正式入口把合并一步走到投影状态为完成。这两条由统筹核收，不必再回到负责人。

```text
批准对 DenseTNT-CL1330-T1-a01 补做投影与符号一项的合并读取，并顺带取回主线总表缺的汇总字段。不新增真值读取、前向、重抽、重拟合或调参。

一、合并读取
1. 只把登记的增补文件 ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md（摘要 3c21d155…）补到程序要找的位置，其余代码一字不改。
2. 输入只用三份 seed.json 里已存的投影产物、过门情况和窗名单。不打开 actions.jsonl、components.npz、私表、标签。
3. 用原登记的合并读取函数原样执行一次。原 joint.json 不改，结果另存，并记录这是首读之后补做的一步及原因。
4. 先在本机用合成数据走通实际调用链。任何身份、摘要或名单核对不符即停，只报字段名，不重试。
5. 结果按 12 月 22 日 19:06 那次清单第 4 条的字段交回：状态、L 与 K 的点值和带、支持数、原登记句子。

二、汇总字段
从三份 seed.json 的 summary 再取：alignment_raw_ 与 alignment_abstain_ 开头的各项，R2、R2_above_09、holdout_R2、interaction_rms、W。每项取窗数、均值、95% 带、中位数和四分位数。小格抑制照原样保留。

结果只在原受限账户内交给主线总表，不外发。NDPNet 的 T1 首读用同一份清单。
```

**理由。** 第一部分补回一项登记读数，第二部分补齐总表已有表格在 DenseTNT 上的一行。**风险。** 合并读取是首读之后补做的，论文仓库里要如实记录。**不选的办法。** 这一项在 DenseTNT 上留空。它是合同登记的站点，留空要负责人明确取舍。

## 5　给统筹的话

见回复正文。上一份 §8 第 2 条“请保管端查 AutoBot 与 Wayformer 有没有只删和删补拆分字段”撤回。那两格在总表（四）§5.1 已有同口径的行，缺行的是 DenseTNT。

```claims
C01 | sha | T5\cl_mainline_dense_role_20261222\DENSE_SUMX_READING_20261222.md | 007329223b02df4eddd9f6114a106ce5dc46cbb866e2809c674ff40c5c42d641
C02 | sha | T5\cl_mainline_dense_role_20261222\SUMX_READ.md | 68824b3ada908fce867b2cfdebb3f7837f3cb95c50b8d2484a0386c3b8c31637
C03 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 187 | contains "最值得放在跨模型正文的第二张表"
C04 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 196 | contains "单列本身没有显示稳定优势，允许事后多选才出现大差额"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 55 | contains "out['alignment_'+suffix+'_'+key]=v"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 166 | contains "base.update(statistics_core.candidate_alignment(D, deletion, ordinal))"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 168 | contains "keys = sorted({k for r in rows"
C08 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 10 | contains "进一步用选择策略换对象，相对该修正还剩多少增量，依赖实现和数据域"
C09 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 16 | contains "一次修正可作强基线"
C10 | line | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 18 | contains "选中动作胜过同窗均匀动作"
C11 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r2.md | 62310afa211a92a1a47aa60df84f788db06fb7ee20b99ce2650dcfb4da5956d9
C12 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "unexpected_FileNotFoundError"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 35 | contains "check_sha(path, PB.DOCS['addendum'][1], 'projection-sign addendum')"
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 119 | contains "seeds[str(s)] = dict({k: doc[k] for k in"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 226 | contains "joint windows"
N01 | nocode | 出自写作备忘与定位记录里负责人 11 月 17 日、11 月 22 日的原话，本机没有另存原件
```
