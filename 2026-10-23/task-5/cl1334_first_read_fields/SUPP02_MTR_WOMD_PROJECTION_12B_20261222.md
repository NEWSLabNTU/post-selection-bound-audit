# 补充件二：MTR WOMD 首读，补投影与符号、第 12b 项两段程序

Tier 1 - 若有错，登记过的两项会在首读时丢掉；首读之前都能改正 [N01]。
Action: run

写于 2026-12-22 21:39，统筹（Claude 会话）。收件：MTR WOMD（241）。接 `SUPP_FIRST_READ_FIELDS_WOMD_20261222.md` 乙节 [C01]，那一件照旧。先调用 research-core。

只在本机用自造数据做。不连服务器，不接标签，不批首读。08B 和两份 O_CERT 优先，不为本件让路 [N01]。

## 一　依据

- **投影与符号：** 主线总表（二）答复，漏做而非有意不做；负责人同意补，增列为架构次要的扩展站点 [N02]。附录 W 本来就引入了 §3.1 的投影定义 [C02]，契约里的扩展站点却只列了 NDPNet 和 DenseTNT [C03]。
- **第 12b 项：** 附录 W 的登记项 [C04]，首读程序里没有代码。这是补齐已签定的登记项，不改口径。只做评估侧；训练侧要另外的许可，不做 [C05]。

这两项都用到带方向的误差，逐动作损失里算不回来，所以必须在同一次读取里算完。

## 二　投影与符号：定义

照方案第 65–66 行 [C06][C07]、契约 K4 [C08] 和增补 v0.10 [C09]。契约 K5 的种子规则、档位、小格抑制和句式照搬，模型名写 MTR [C03]。

|量|MTR 上怎样取|
|---|---|
|对象|正式臂 F，每窗的 S0 和全部删除。证书臂 C 不算|
|主口径|各输入自己保留的六路里，真实误差最小的那一路；完全并列取**原始编号最小**|
|换了没有|比**原始编号**，不比返回位置。同时记：选中的编号有没有进出另一侧的六路，并报窗数和动作数|
|Top-1 伴随口径|在全部 64 路里取概率最大的一路，并列取原始编号最小；不管它在不在六路内|
|供体方向|用第 12a 项实际抽到的供体，不另抽。两种口径各用供体窗自己的 S0 误差方向|
|重抽样|1,000 次，随机流照增补的写法，站点号 **7**（记作 S7）|

三处是我补定的，主线总表可以改 [N03]：

1. 站点号取 7，接在 S1 到 S6 之后。
2. 主口径并列时按方案取最小原始编号。旧核心程序在并列时先保留首选 [C10]，这一处不能照搬。
3. 增补 §3 第 6 条的旧对照表里，`fixed6` 和替换两类，方案没有给 MTR 的定义。不做，结果里写明没有 [N03]。

## 三　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|六路恒为 0 到 5 号、首选在其中、没有并列时，与 NDPNet 现用的投影程序逐数相同（只比第二节要算的量）|与其余站点是同一个统计量|把一个动作的六路换序而编号不变，“换了没有”跟着变，必须不过|
|首选不在六路内的窗照常计入，主口径不受影响|不丢窗|把这类窗删掉，窗数核对必须不过|
|`g−B ≤ D ≤ g` 逐动作成立|登记的界|人为改大一个 D，必须停下|
|供体序列与第 12a 项的摘要一致|不另抽|换一个供体，必须报不一致|
|三颗合并走到 `complete`，登记措辞非空|DenseTNT 就是缺增补文件，在这一步失败 [C11]|拿掉增补文件，验收必须不过并单独报出来|
|投影或 12b 报错，主表、补充表和统计表照常收下，不要求再读|主终点|在两段程序里各人为报错一次|
|第 12b 项先用 64 路概率加权出每一时刻的坐标，再算沿行驶方向的误差；与首选、匀速两种预测并列，1、2、3 秒|登记的算法 [C04]|改成先算各路误差再加权，或只用六路，必须不过|
|统计代码、随机流、分母、主表数值一个不变|已核定的部分|—|

两条提醒：

- 标签流只过一遍，而供体要等全部窗口收完才知道。方向要用的 S0 和删除轨迹，得在流里先留在内存。未来坐标和逐帧误差不写盘 [C12]。
- 自造数据要由登记的写盘程序生成，不要手工拼。今晚 DenseTNT 的补做就停在这里：自造的 `seed.json` 手工放进了 `scenes` [C15]，而登记的写盘程序写 `seed.json` 之前已把它移走 [C16]。

## 四　时间和交付

- 以两份 O_CERT 都收齐为限，主线总表定的 [N02]。请争取 12 月 23 日 12:00 前交我。赶不上就提前说，由负责人决定等不等。
- 你手上那份落盘补充，不用等本件，做完先交。本件单独交：改动差异、自造数据结果、更新后的对照表。
- 对照表里其余补不回来的项，例如噪声对照、C 侧描述臂，写清楚交来。那是科学取舍，由主线和负责人定，你不用自己裁。

普通工程问题自己解决，事后记录。其余照核对纪律 v4 [C13]。

```access
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1330_keyan10
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields
```

```claims
C01 | sha | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "native-mode placebo and projection use §3.1's adopted per-use definitions"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Sites S5 (NDPNet) and S6 (DenseTNT)"
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 293 | contains "Item 12b: full-distribution longitudinal bias."
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 286 | contains "Training figures require their separate permission"
C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "ties by lowest raw ID"
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 66 | contains "Use probability winner q(a) over Q."
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "sites S5/S6 bound in K5"
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C10 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\cl474_core.py | 12 | contains "retains that winner"
C11 | line | T5\cl1329_keyan11\dense_t1_sum\DenseTNT-CL1330-T1-a01-statx-r1\statx.json | 1 | contains "unexpected_FileNotFoundError"
C12 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "Do not persist future coordinates or per-frame error vectors."
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | exec | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C15 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\syn_join_gen.py | 115 | contains "doc.update(scenes=rows"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 308 | contains "p.pop("scenes")"
N01 | nocode | 分级与排程说明
N02 | nocode | 主线总表（二）的答复，负责人 12 月 22 日 21:34 转来，本机没有另存原件
N03 | nocode | 统筹补定的三处，待主线总表确认
```
