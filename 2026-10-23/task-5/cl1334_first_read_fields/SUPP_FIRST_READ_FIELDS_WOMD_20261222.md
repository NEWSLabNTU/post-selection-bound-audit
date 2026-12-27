# 补充件：NDPNet 与 MTR 的 WOMD 首读字段，和 NDPNet T1 的放行条件

Tier 1 - 若有错，首读会漏掉一张登记过的表，或者合并一步再次失败；首读之前都能改正 [N01]。
Action: run

写于 2026-12-22 21:09，统筹（Claude 会话）。收件两方：**甲节给科研（11），乙节给 MTR WOMD（241）**。各看各的一节，丙节共用。先调用 research-core。

本件只补字段和放行条件。不批首读，不批真值读取，不批评分；这些仍由负责人定。正在跑的 S5、08 C 都不停。

## 为什么要补

总表（四）§5.1 要一张五个模型都有的表：在至少有 32 名候选的窗里，比较删除、抽一名、抽 32 名、穷尽全部，以及三段差 [C01]。再加上加性拟合的 R2。主线总表今天提出这项要求 [C02]。

我读了两套读取程序，结论不同：

|模型|算了没有|存下来没有|要做什么|
|---|---|---|---|
|NDPNet|算了 [C03][C04]|存在各颗 `seed.json` 的 `summary` 里 [C05][C06]|只差导出清单，`sumx2.py` 现在没列 [C07]|
|MTR|算了 [C08][C09]|**没有存**。统计表只留在内存的 `gates` 里 [C10][C11]，写盘的四个文件都不含它 [C12]|首读之前必须加落盘，否则进程一退出就没了|

用同一批自造数据跑两套程序，19 个字段都有值，两边逐数相同 [N02]。所以这不是新增分析，也不用新写统计代码。对 MTR 来说，这几项本来就在签定的复制方案里 [C13]。

## 甲　科研（11）

### 甲一　T1 首读的导出清单

在 `sumx2.py` 清单和逐窗出手标志之外，从三份 `seed.json` 的 `summary` 再取丙节的 19 个字段。放行件 `RELEASE_NDP_S5_P01_20261222.md` 第五节其余不变。

### 甲二　T1 首读的放行条件

负责人今天的话是“查明原因之前，NDPNet 的 T1 正式首读不放行” [C14]。原因现在是这样：

- 你的推断我认可。我在本机用 S5 包里的同一段程序试了一次：增补文件在，读得出登记措辞；把它拿掉，报的正是 `unexpected_FileNotFoundError`，与 241 上记录的类别相同 [C15][N02]。
- 你现有的本机入口检查用的是替身 `fake_execute` [C16]，走不到合并投影这一步，所以它通过不能说明合并没问题。

放行条件因此改成下面两条，由我核收。核收之后，首读本身仍要负责人批。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|241 上实际部署的那棵 T1 树里有这份增补，摘要 `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` [C17]|合并要读的文件齐全|拿掉这份文件，发令前的检查必须停下|
|用自造数据经正式入口走到三颗合并结束，投影状态为 `complete`，登记措辞非空|登记过的投影与符号一项|合并投影失败时，验收必须不过并单独报出来，不能只留在 `joint.json` 的状态字段里 [C24]|

第一条顺带查全：把合并一步会打开的文件逐个列出来，都核一遍摘要，不只查这一份。

### 甲三　241 上的只读检查，批准一次

- 只查 DenseTNT-CL1330-T1-a01 部署树的 `dev35` 目录下两个路径在不在：增补文件，以及 `womdr/projection_sign_joint.py`。后一个应当在，用来证明路径没有写错 [C25]。
- 只用 `test -e`，只报“在”或“不在”。不列目录，不读内容，不写，不碰 `restricted`。
- 和下一次本来就要连 241 的动作一起做，不单独占时间，不耽误 S5 起跑。结果报我和主线总表。
- DenseTNT 的合并补做和汇总导出是另一件事，等负责人批，现在不要动。

## 乙　MTR WOMD（241）

08 C 明早才完，这段时间正好补上。只在本机用自造数据做，不连服务器，不接标签。

### 乙一　先补落盘

首读程序在同一次读取里，把三颗的整张统计表写进私有汇总。就是 `three_r3.collect` 或 `staged.combined` 返回的 `gates`，整张存，不挑字段。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|三颗的统计表都在私有汇总里，丙节 19 个字段都有值|登记项；真值只读一次|统计表缺一颗或缺一个字段，验收必须不过|
|写这份表失败，不影响主表和补充表，也不要求再读一次|已经收下的主件|写表时人为报错，主表和补充表必须照常收下|
|窗数不超过 4 的格只留窗数|小格抑制，与 NDPNet 一致 [C18]|放一个 4 窗的格，数值必须不出现|
|没过可用性门的那一颗也存|归档要求|三颗里一颗不过门，它的统计表仍在|

统计代码、随机流、分母、重抽样一个字不改。

### 乙二　再交一张对照表

签定方案里 WOMD 的登记项，逐项写三格：哪一行算、存进哪个文件、没存的标“只在内存”。凡是“只在内存”的，首读之前都要补上落盘，或者报给我，由负责人取舍。科研（10）留下的说明里也写过，其余敏感性统计还没有补齐 [C19]。

另外请写明：正式首读用的是 `three_r3.py` 加 `mtr_sink29_r2.py`，还是 `staged.py`。两套我都看到了，落盘的内容不一样。

交付：改动差异、自造数据的结果、对照表，一次交齐。08B 和两份 O_CERT 照原安排，不受影响。

## 丙　共用字段

每颗都要，名字照程序原样：

- `alignment_raw_` 和 `alignment_abstain_` 两组，各七项：`D`、`U1`、`U32`、`Uall`、`U1_minus_D`、`U32_minus_U1`、`Uall_minus_U32`。限至少 32 名候选的窗，这是程序里原有的条件 [C20]。
- `R2`、`R2_above_09`、`holdout_R2`、`interaction_rms`、`W`。
- 每项取窗数、均值、95% 带、中位数、两个四分位数。三颗分开给，不要自己合并。

普通工程问题自己解决，事后记录。碰到真值、登记口径、正在跑的任务，停下来问。其余照核对纪律 v4 [C21]。

```access
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11
READ | pc | T5\cl1330_keyan10
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted
```

```claims
C01 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 187 | contains "最值得放在跨模型正文的第二张表"
C02 | sha | T5\cl_mainline_dense_role_20261222\DENSE_SUMX_MAINLINE_20261222.md | 4268ed1e54123775934c1a1490178778cfe4fc78facfc6f3b3dd7f1dadbf362d
C03 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 165 | contains "statistics_core.additive(D, ordinal)"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 166 | contains "statistics_core.candidate_alignment(D, deletion, ordinal)"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 239 | contains "summary=stats"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p"
C07 | line | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 27 | contains "'Hcomb','H_nat','model_minus_CV')"
C08 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\items18_k31.py | 92 | contains "SC.candidate_alignment(D, deletions, k)"
C09 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 131 | contains "lib.items.cl197_bootstrap"
C10 | line | T5\cl1329_keyan11\da29\r2\collect_01\three_r3.py | 106 | contains "gates=gates"
C11 | line | T5\cl1330_keyan10\mt\primary30\staged.py | 179 | contains "gates=gates"
C12 | line | T5\cl1329_keyan11\da29\r2\mtr_sink29_r2.py | 23 | contains "NAMES = dict(primary='MTR_F_MAIN_PRIVATE.tsv', supplement='MTR_F_SUPPLEMENT_PRIVATE.tsv'"
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 279 | contains "full and held-cell additivity, D/U1/U32/Uall"
C14 | sha | T5\cl1329_keyan11\dense_t1_sum\ORDER_OWNER_DENSE_T1_STAT_20261222.md | 7926a3886a61504f557e5be0b98f35d04b56352253185200b3ec390164ca9135
C15 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "unexpected_FileNotFoundError"
C16 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_t1_pc\entry30\check_entry_pc.py | 109 | contains "def fake_execute"
C17 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C18 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 217 | contains "stats={k:v if v.get("n",5)>4 else"
C19 | line | T5\cl1330_keyan10\mt\primary30\BEFORE_08.md | 31 | contains "补齐登记覆盖的其余敏感性统计"
C20 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | sha | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058
C23 | exec | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 850566214bef066563ac633e4ca6b9b74cc87d4a2dd4516e885e2aec5d7c9731
C24 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 150 | contains "category=PS.category_of(exc)))"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 35 | contains "PB.DOCS['addendum'][1]"
N01 | nocode | 分级说明
N02 | nocode | 统筹自己的自造数据检查，12 月 22 日 21:07 前后在负责人电脑的计算环境里跑，只用随机数，没有真值
```
