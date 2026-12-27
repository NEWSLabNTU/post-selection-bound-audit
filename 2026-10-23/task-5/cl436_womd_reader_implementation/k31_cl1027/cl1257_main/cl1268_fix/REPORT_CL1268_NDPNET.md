# CL1268｜NDPNet 逐颗回执更正

Tier 1 - 将整份回执用作各颗身份会掩盖证据边界。只更正本机备审引用，保留旧件和既有拒绝记录。[C01][C02][C03][N01]
Action: none
Kind: disclosure

## 更正结果

原 review_inputs.py 第 64 行把 #9375 整份 stdout 的摘要写给每颗。新脚本按原字节从 BEGIN 截至该颗 SEED_EXIT 行末，保留换行。各件为读取侧 A1–A5 种子摘录，来源均为同一次作业。上游生产方回读另有来源，未以摘录代替。[C04][C05][C06][C07][C09][C20][C21][C22]

|种子|母件行号，含首尾|字节偏移，从零起，右端不含|摘录及散列|
|---|---|---|---|
|20261006|26–39|2087–4485|[C06][C09][C11]|
|20261007|40–53|4485–6883|[C06][C09][C12]|
|20261008|54–67|6883–9281|[C06][C09][C13]|

新版 NDPNet_E9_REVIEW.json 仅变更上表每颗的 ledgers.<seed>.readback_sha 与 ledgers.<seed>.accepted。前者取对应摘录 SHA256，后者沿用原 ident 对模型名、整数种子、主件摘要、权重摘要、摘录摘要依次组成的列表求值。SEED_EXCERPTS.json 保存母件路径和摘要、各段范围、各字段旧值和新值。[C04][C05][C07][C08][C09][C10]

逐字段核对保留原种子、权重、输入、顺序、折、S0 与 F0 身份及全部科学设置。DenseTNT 原配置摘要不变。新文件均在 cl1268_fix 下，本轮未连接服务器、读取研究输入、运行校准或评估。[C01][C05][C07][C08][C10][C14][C19][N01]

## 两项设计来源

**同时期文字。** 两份决策单第 11 行均写每帧每轴等概率取正负 5 mm，第 17 行解释判据量级参照微扰，未解释为何改变分布。CL1262 第 18–19 行追溯早期连续均匀方案，第 37 行指出两点分布的单轴方差为原来的三倍。此处早期方案据该复核转述，未重开早期生成器。[C15][C16][C17][C18]

**代码。** 本次涉及的组装脚本仅生成备审输入，plant 仍为空。入口作业限输入核验，不能用其回执证明已按任一分布生成微扰或已执行 P2。[C04][C05][C07][C08][C20][C21]

**意图与记忆边界。** 两稿第 11 行定义 z 为原生胜者末帧横向坐标的符号，第 13 行明确把同一 z 用于纵向搜索目标。按提案文字，这是有意写入的跨轴规则，横向提供符号，纵向指定搜索方向。同期未写选择这条映射的动机，也未找到以两点代替连续均匀的理由。我没有可独立核实的撰写回忆，不能补称当时已比较过分布或证明跨轴更优。两项均未获本件裁定。[C03][C15][C16][C17][N01]

```claims
C01 | sha | T5\cl1268_k6_calibration_and_corrections\DISPATCH_CL1268_REVIEW_FIX_r2.md | 81bffa57d0cac2f886d4578bb79166635517075165d7d7a86a697790f586bec1
C02 | sha | T5\cl1268_k6_calibration_and_corrections\CLAIMS_DISPATCH_CL1268_REVIEW_FIX_r2.txt | 76667756cc17e4727e41dea12d870098200ed00c5b0141b353740190a5de205a
C03 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\review_inputs.py | d5425ad8b3ff12673f53eb706bb0d5ce96c3db75408fc9c5de3240643fd8890d
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\NDPNet_E9_REVIEW.json | 59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\review_inputs.py | 54e99168713f86f2b8213597188bd056b2f213eecc0cd1e73acdf66f8b6a022f
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_E9_REVIEW.json | fa9f3a3f27c6dfcd21fd6685244194d33a557f41bd7c95e9be6835c0b0a260a3
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\SEED_EXCERPTS.json | f94cacb8dbb4791ba69ef9f86a55e20ba7f3e66f2210f6e511c5aa7f1ae5c2f6
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REISSUE.txt | 8504fdf6c4b56c2e227898bc81c89fc3982fd1c09ec4328bbf9ff29be3621c45
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261006_SEED_EXCERPT.txt | 794636d7d91603cbfc31681716fa809e6b89748036bcc7b8e3a259918f21a81b
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261007_SEED_EXCERPT.txt | 23ef78ed53eeaa32abd238c4896796119f4e843c5b495d4990815041760842f0
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261008_SEED_EXCERPT.txt | b7c1654ba76158403e0725b75deaf942eeaf62cd9249e3258803a3bfa4c15c09
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DenseTNT_E9_REVIEW.json | a46c184cd3f683a15f4ba78bdeb041b8e31aa3809b6d6ee74da2cad2f92711c9
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C17 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C18 | sha | T5\cl1262_k6_threshold_provenance\CLAIMS_REVIEW_CL1262_K6_THRESHOLDS.txt | e3739e30b80aa65624589dbcbc9b21c280df44b22c8271bf64eec51a0d229c48
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\inventory_r2.tsv | c24b7548e709fb9fbee776de21c19178d992fff368625c1148c69f76fe8b49ed
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\start.sh | 50d5c4616ead7a96c75072e1d3ce131ccffe0c1b626ccc94954b0e2ea266904a
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_REPORT_CL1257_r3.txt | e0228612fd5950ae98fbb554e66ed69fb6143dcb979545783a4f8ac1394b394f
N01 | nocode | 本轮工作范围、作者记忆边界及对同期文字的解释。
```
