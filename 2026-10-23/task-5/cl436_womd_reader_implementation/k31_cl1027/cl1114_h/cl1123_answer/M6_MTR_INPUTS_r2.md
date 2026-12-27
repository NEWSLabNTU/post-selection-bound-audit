# M6 r2｜MTR WOMD 读取输入清单
Tier 1 - 混淆正式和证书、遗漏顺序对照会改变主读数。可在读取前核回执和登记修正。本件仅更新本机清单。[C01][C02][N01]
Action: none
Kind: disclosure

接替 CL1114 的 M6.tsv，保留旧表。状态取 CL1118 与 CL1122–1124 的交付快照。文中“齐”限所引证据，未重访服务器。I 为 T5/cl829_mtr_formal_training_entry/exec/cl1118_inputs。完整路径、分片头和摘要分别按 I 下的 M1_M5_FACTS_20261213.tsv、M2_SHARD_HEADERS_20261213.json、M0_NOISE_LEDGER_TABLE_20261213.tsv 查取。[C01][C02][C03][C04][C05][C06][C07][C08][N01]

|项|输入|生产者|位置及来源|绑定方式|现状与需补件|
|---|---|---|---|---|---|
|L06|正式 06|MTR|241 /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal|按事实表逐颗绑 HEADER.json、LEDGER.jsonl、READBACK.json、RUN_IDENTITY.json 与检查点|四件相符，5858 片。原读回曾核逐片散列，CL1118 复点片数与字节，未重算全部分片摘要。[C02][C03][C09]|
|L07|正式 07|MTR|139 /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal|同上，实用程序摘要已与账本头比对|四件相符，5858 片。接入后仍验实用件。[C02][C03][C09]|
|L08|正式 08|MTR|139 /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal|同上，PC 代码在 I/copies/production_s08.py|四件相符，5858 片。正式单机生成。分部合并只涉及证书。[C02][C03][C09]|
|CERT06|单动作 06|MTR|241 /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate|四件及 MERGE.json|八段首尾相接，合计 3150786 动作。不能用其合并格式推断 08。[C02][C03][C09]|
|CERT07|单动作 07|MTR|139 /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate|四件、检查点与正式名单|已有读回，06、07 证书与三份正式和两处输入同序。[C02][C03][C09]|
|CERT08|单动作 08|MTR|A 在 139 /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A，B 在 133 /var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B|窗口闭区间 A 为 0–3644，B 为 3645–5857。两部 RUN_IDENTITY 摘要前缀 bb7ee44a、1fd0470b，输入及程序相同，检查点路径分开|交付时 A 在算，B 有 NAS 对照。08 主读前需核合并后 certificate/RUN_IDENTITY.json 的 merged_parts、无缺重覆盖和 READBACK.json。没有另设合并回执。未以预计结束代替完成。[C01][C02][C03][C09]|
|HEAD|真实头|MTR|I/M2_SHARD_HEADERS_20261213.json，窗 637f20cafde22ff8|三颗正式头一致。该窗 traj、probs、kept_traj 为小端 f4，形状依次为 (931,64,30,2)、(931,64)、(931,6,30,2)。kept_ids 是小端 i8 的 (931,6)，top1 为 i2。另核动作三列、三个世界系字段和 side_json|首窗头需求已满足。动作数取各窗实值，证书 side_json 长度单看。头部不证明全体预测数值正确。[C02][C04][C09]|
|MENU|名单与历史件|MTR 输入线|06 在 241 /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209，07 和 08 共用 139 /var/tmp/thsxw_mtr_womd07_139_20261210/full_inputs|INPUT.json、SELECTION.json、BUILD_RECEIPT.json 摘要前缀 a49f2062、630de8a2、6aeb1dc8。按原名单、窗口键、slot/cand、噪声序号和每片散列连接|两处三件逐件相同，各 5858 个历史件重算相符。接入时与实际部署再绑定。[C02][C03][C09]|
|CACHE|全集及排除|缓存线|原 V 下 stage0、排除表、cache 与 MTR 名单|按 ID 核 superset_index、未筛字节序和最终资格|三表已有历史依据。MTR 实际映射和排除来源仍待真实输入阶段核。[C08][C10][C11]|
|HIST|历史地图与 F0|MTR 输入线及读取线|MENU 的 w/，上游 241 /home/thsxw/cl722_supp06_20261129/eval_history_map|原始 0.h5 摘要来自构建回执，另核时标、位姿、原始与合成字段、S4b 和本颗 S0|没有重开 0.h5。MTR 用自己的 F0 约定，不套用 DenseTNT 视图。[C02][C08][C10]|
|FOLD|场景折|读取线|实际名单派生|逐 ID 加盐 SHA 模五，留逐颗同序证据|待真实输入绑定。[C08][C10]|
|SOURCE|转换场景与注释|来源方|历史 241 仅作线索|核场景、目标唯一性、时刻、坐标系、有效掩码、解码身份|需新签发，未接触来源。[C08][N01]|
|SCALE|资格与尺度|读取线|正式 S0、历史 CV 及获准结果|按附录 W 第 305–312 行，尺度来自可用正式种子场景等权原生误差，固定后比较证书|待实际门与配对结果。少于两颗不出合并尺度。[C08][C10]|
|TRAIN|训练侧校正与偏差|训练方|同颗训练 SDC 统计|另核分层、支持、切点、逐时中位数和均值|表和独立权限待给，按依赖项处理。[C08][C10]|
|FIT|指定训练|训练方|各正式运行身份|按 CL211 实物映射、训练顺序、40 轮末、源与归档核|实耗谱系另核，不能从目录名推出。[C08][C10]|
|O|顺序对照|MTR|CL1124 甲的计划根按种子分设，尚无交付|按窗口、占用槽和原对象键，末槽也留。对本装批 S0 算有符号、绝对值及窗内最大增益|正式三类动作不含 O。各颗主读前须补。单动作证书范围见同目录乙节答复，未视作已派。[C01][C02][C10][N01]|
|NOISE|搜索、重测与曲线|MTR|按 M0 表逐颗和幅度查段位置及回执|正幅和 V、R、K 单列。噪声按段绑定，不能沿用正式头或假定有 kept_traj|交付时正幅在算或排队。CL1123 甲已另派零幅与键往返。三闸及噪声齐备性约束噪声支路，不阻塞独立主读。次序在签发时写明。[C04][C05][C06][C07][C12][C13]|

V 为历史 /mnt/evo/thsxw/womd_eval/formal_v1。正式与证书分开签收，正式选择固定，证书不重拟合。以上未交项不作完成推断。[C08][C10][C11][N01]

SUPERSEDED-OK M6.tsv 原清单，保留供比对。


```claims
C01 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M1_M5_MTR_INPUTS_20261213.md | 4ad07f918261de968d1251d17cef4b91278ccb24f8f50c42e0e4cc1199182c29
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M1_M5_FACTS_20261213.tsv | f342debe205d38cb7cf39d921c2db3927cacf02496efeeb1ced4103811ead0fa
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M2_SHARD_HEADERS_20261213.json | 6d2233f2ddda01016a41678a041b92bb313d55365579ebb98cda21760d93b53f
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_NOISE_LEDGER_TABLE_20261213.tsv | 31093274dbc9de48d9ac5e86dc78661f6be7f0963edff1641e6de548d645c9b1
C06 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C07 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 39bed2ab7f4a0e7b215d062f49474274071a878b2981705307be5fb83accf505
C10 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C12 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md | 606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
