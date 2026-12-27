# 答复三：MTR WOMD 首读落盘补充核收，五件事的处置

Tier 1 - 若有错，首读会多等不该等的，或把不该写盘的写出去；首读之前都能改正 [N01]。
Action: run

写于 2026-12-22 22:11，统筹（Claude 会话）。收件：MTR WOMD（241）。答复你的落盘补充交付 [C01]。只在本机用自造数据做，不连服务器，不接标签，不批首读。

## 一　核收

落盘补充接受。我读了四份新程序和差异文件，摘要与交付相符，95 项的原始记录看过，都通过 [N02]。正式首读用 `staged` 这一条，我会写进放行件；`F_product` 两次写不成时的补写办法也写进去。

## 二　你问的

**1. 第 12b 项在证书臂 C 上也算，F、C 两侧都算，程序相同。** 附录 W 引入的双算范围含描述性读数 [C02]，双算覆盖主账算出的每一项首轮读数 [C03]。C 侧用 C 自己的轨迹，窗口和分层照 F，不重新选。C 侧出错不影响 F。

**2. 噪声对照不挡主账首读。这件事负责人 12 月 11 日已经定过，不用再裁。**

- 他的原话：“噪声不拖主线读数，但是不代表噪声不做了” [C04]。所答的问题写明了，MTR 要改已签的附录 W，需要他签字 [C05]。
- 据此的裁定记录：噪声部分改为每颗两次读取，主线一次，噪声一次 [C06]。你引的“同一次读取”“噪声闸在先”两条，对主账首读不再适用。
- 你没查到的 MTR 噪声预测是有的：12 月 13 日已在 133、139 上算或排好 [C07]，配的是当时的旧主账。是否全部收齐，我没核。零幅核对三颗都没过登记的线 [C08]，处置还没有签。签下来之前，噪声臂不读标签，主线读数不受影响 [C09]。
- 所以首读照主账走，噪声以后另读，两次都披露。现在不要补噪声预测。

**3. 三样登记没有点名的落盘内容：前两样允许，第三样去掉。**

|内容|处置|理由|
|---|---|---|
|每窗 S 选了哪个动作|允许，只留私有区|双算条款本来就要用固定的动作和门槛 [C10]|
|各折所选参数和门槛|允许，只留私有区|同上|
|逐动作的终点误差（FDE）|**从 F、C 两份日志里去掉**|能反推出真值终点，见下|

预测终点是已知的，再知道三个以上动作各自到真值终点的距离，就能解出真值终点。我用自造数据试过，三个动作就够，误差远小于 1 微米 [N03]。登记不许写未来坐标 [C11]，允许逐动作写盘的只有 ADE [C12]。

改为每窗只留一个数：S0 的终点误差减去 S 所执行动作的终点误差，都不加校正，口径同现有的原生总量 [C15]。放进 `F_statistics` 的逐窗收益里 [C14]，弃权记 0。原生 Top-1 的 FDE 总量照旧。

**4. C 侧的其余描述臂和第 12a 项：先不写程序，等负责人定。** 它们在双算范围里 [C03]，不补就是少报登记过的敏感性，不能由我们两边定。我的建议与你相同，不补并写明缺失。我报主线和负责人。

## 三　统筹的一处错

补充件二第三节要求“先算各路误差再加权”必须不过，这个例子错了。沿固定方向的带符号误差，先加权和后加权在代数上相等。我用自造数据核过，两者只差舍入 [N03]。这个例子作废。请改用会真正出错的写法：先取绝对值或先算距离再加权，只用保留六路。登记的算法不变。

## 四　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|F、C 日志没有逐动作 FDE|不写未来坐标|给日志加回这一列，检查必须不过|
|每窗的 FDE 收益，全部窗加起来除以窗数，等于原生总量里 S0 与 S 之差|换列没有换错|错位一窗，必须不过|
|第 12b 项 C 侧报错，F 侧各表字节不变|主终点|在 C 侧人为报错一次|
|其余各列、主表、补充表和统计表的数值不变|已核定的部分|—|

## 五　时间

并进补充件二，一起交，目标仍是 12 月 23 日 12:00 前。08B 和两份 O_CERT 优先，不为本件让路。交来时附更新后的对照表，噪声那一行改成“另批读取，负责人 12 月 11 日已定”。

顺序对照按双算，那一段定稿文字已有 [C13]，我抄进放行件，你不用另写。

```access
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1330_keyan10
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl1018_womd_noise_after_main_reads
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | 8683b7c22e67d1bb2f37171988eb5087bdbecf63e2c483498476042d3dbed86f
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "covers main ego-ledger oracle, policy/component, theta, descriptive"
C03 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "The exact comparison covers every registered first-round reading"
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了"
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3 | contains "其中 MTR 那份要改已签的附录 W，需要你签字"
C06 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 37 | contains "主线一次，噪声一次"
C07 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C08 | sha | T5\cl1234_mtr08_r_diagnostics\REPORT_CL1234_MTR_R_r2.md | d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5
C09 | line | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 60 | contains "MTR 在 WOMD 上的噪声臂不读标签"
C10 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "fixed policy actions and thresholds"
C11 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "Do not persist future coordinates or per-frame error vectors."
C12 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "逐窗、逐动作的 ADE 标量与各臂的逐窗收益"
C13 | line | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 31 | contains "顺序对照按双算处理"
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r3.py | b9ffc8ef603db1f0a7aa5e18a3741c597b99bcb969db64470a55d307cdf8d84e
C15 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\main.py | 78 | contains "z.native27=dict(zip(names"
N01 | nocode | 分级说明
N02 | nocode | 统筹 12 月 22 日 22 时的核收，读了程序、差异和运行记录，没有重跑
N03 | nocode | 统筹在 Claude Science 里用自造数据算的，run_pg55thcvc1eqtdkqy2n10kvd9m
```
