# M6 r3｜MTR WOMD 读取输入清单
Tier 1 - 漏掉正式顺序对照会缺失登记读数，误开证书会越过签字范围。读取前可按放行件核对两项。本件只更新清单。[C01][C02][N01]
Action: none
Kind: disclosure

本版按 CL1132 乙节更新 O、新增 O_CERT。其余行沿用 M6 r2 的交付快照，原证据索引见该清单各行及文末。未复查服务器，未改代码，实际接入留待真实输入阶段。[C01][C02][C03][N01]

## 顺序对照的签收与读取

- **每颗先签收正式侧。** O 的正式值进入登记读数。三颗证书孪生的制备已另派，是否纳入双算仍由负责人在读取放行件上签定。[C01][C02][C03][C04]
- **明确签准读入 O_CERT** 时，在该颗同一次访问内紧接正式侧处理证书，单独出回执。证书只报配对敏感性，固定正式侧的选择和支持，不重拟合。证书侧失败单记，保留正式回执。[C02][C03][C04]
- **放行件未签准读入 O_CERT** 时，跳过该账本，在该颗回执明记“O_CERT 未读，放行件未授权”。此分支仅针对顺序对照证书，正式 O 和主证书的要求照旧。[C01][C04][N01]

## 逐项清单

I 为 T5/cl829_mtr_formal_training_entry/exec/cl1118_inputs。完整路径、分片头和摘要分别按 I 下的 M1_M5_FACTS_20261213.tsv、M2_SHARD_HEADERS_20261213.json、M0_NOISE_LEDGER_TABLE_20261213.tsv 查取。[C01][N01]

|项|输入|生产者|位置及来源|绑定方式|现状与需补件|
|---|---|---|---|---|---|
|L06|正式 06|MTR|241 /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal|按事实表逐颗绑 HEADER.json、LEDGER.jsonl、READBACK.json、RUN_IDENTITY.json 与检查点|四件相符，5858 片。原读回曾核逐片散列，CL1118 复点片数与字节，未重算全部分片摘要。[C01]|
|L07|正式 07|MTR|139 /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal|同上，实用程序摘要已与账本头比对|四件相符，5858 片。接入后仍验实用件。[C01]|
|L08|正式 08|MTR|139 /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal|同上，PC 代码在 I/copies/production_s08.py|四件相符，5858 片。正式单机生成。分部合并只涉及证书。[C01]|
|CERT06|单动作 06|MTR|241 /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate|四件及 MERGE.json|八段首尾相接，合计 3150786 动作。不能用其合并格式推断 08。[C01]|
|CERT07|单动作 07|MTR|139 /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate|四件、检查点与正式名单|已有读回，06、07 证书与三份正式和两处输入同序。[C01]|
|CERT08|单动作 08|MTR|A 在 139 /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A，B 在 133 /var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B|窗口闭区间 A 为 0–3644，B 为 3645–5857。两部 RUN_IDENTITY 摘要前缀 bb7ee44a、1fd0470b，输入及程序相同，检查点路径分开|交付时 A 在算，B 有 NAS 对照。08 主读前需核合并后 certificate/RUN_IDENTITY.json 的 merged_parts、无缺重覆盖和 READBACK.json。没有另设合并回执。未以预计结束代替完成。[C01]|
|HEAD|真实头|MTR|I/M2_SHARD_HEADERS_20261213.json，窗 637f20cafde22ff8|三颗正式头一致。该窗 traj、probs、kept_traj 为小端 f4，形状依次为 (931,64,30,2)、(931,64)、(931,6,30,2)。kept_ids 是小端 i8 的 (931,6)，top1 为 i2。另核动作三列、三个世界系字段和 side_json|首窗头需求已满足。动作数取各窗实值，证书 side_json 长度单看。头部不证明全体预测数值正确。[C01]|
|MENU|名单与历史件|MTR 输入线|06 在 241 /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209，07 和 08 共用 139 /var/tmp/thsxw_mtr_womd07_139_20261210/full_inputs|INPUT.json、SELECTION.json、BUILD_RECEIPT.json 摘要前缀 a49f2062、630de8a2、6aeb1dc8。按原名单、窗口键、slot/cand、噪声序号和每片散列连接|两处三件逐件相同，各 5858 个历史件重算相符。接入时与实际部署再绑定。[C01]|
|CACHE|全集及排除|缓存线|原 V 下 stage0、排除表、cache 与 MTR 名单|按 ID 核 superset_index、未筛字节序和最终资格|三表已有历史依据。MTR 实际映射和排除来源仍待真实输入阶段核。[C01]|
|HIST|历史地图与 F0|MTR 输入线及读取线|MENU 的 w/，上游 241 /home/thsxw/cl722_supp06_20261129/eval_history_map|原始 0.h5 摘要来自构建回执，另核时标、位姿、原始与合成字段、S4b 和本颗 S0|没有重开 0.h5。MTR 用自己的 F0 约定，不套用 DenseTNT 视图。[C01]|
|FOLD|场景折|读取线|实际名单派生|逐 ID 加盐 SHA 模五，留逐颗同序证据|待真实输入绑定。[C01]|
|SOURCE|转换场景与注释|来源方|历史 241 仅作线索|核场景、目标唯一性、时刻、坐标系、有效掩码、解码身份|需新签发，未接触来源。[C01][N01]|
|SCALE|资格与尺度|读取线|正式 S0、历史 CV 及获准结果|按附录 W 第 305–312 行，尺度来自可用正式种子场景等权原生误差，固定后比较证书|待实际门与配对结果。少于两颗不出合并尺度。[C01]|
|TRAIN|训练侧校正与偏差|训练方|同颗训练 SDC 统计|另核分层、支持、切点、逐时中位数和均值|表和独立权限待给，按依赖项处理。[C01]|
|FIT|指定训练|训练方|各正式运行身份|按 CL211 实物映射、训练顺序、40 轮末、源与归档核|实耗谱系另核，不能从目录名推出。[C01]|
|O|正式顺序对照|MTR|CL1124 按种子分设的正式顺序账本|键为窗口、占用槽、原对象。对本装批 S0 算有符号、绝对值及窗内最大增益|各颗主读前须补正式账本及读回回执。末槽覆盖和动作数按该颗正式顺序验收计划核对。[C01][C02][C05]|
|O_CERT|顺序对照单动作证书孪生|MTR|06、07、08 分别对应下列计划位置|与同颗 O 逐键一一对应，无缺、无重，末槽处理一致。沿用同颗主证书的检查点、代码、配置和输入名单，每次前向一个动作。按主证书接入原始查询轨迹与概率、实际保留的六个编号及次序|待逐颗绑定实际位置、动作数、四件摘要和独立读回回执。仅按上列签字分支读取。[C02][C03][C04][C05][C06]|
|NOISE|搜索、重测与曲线|MTR|按 M0 表逐颗和幅度查段位置及回执|正幅和 V、R、K 单列。噪声按段绑定，不能沿用正式头或假定有 kept_traj|交付时正幅在算或排队。CL1123 甲已另派零幅与键往返。三闸及噪声齐备性约束噪声支路，不阻塞独立主读。次序在签发时写明。[C01]|

O_CERT 计划位置如下，供核对交付，未据此认定文件已生成。[C02][N01]

|种子|139 计划目录|133 的 NAS 留存目录|
|---|---|---|
|06|/mnt/wd/thsxw/thsxw_mtr_womd06_139_ordercert_20261214|/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_ordercert_20261214 [C02]|
|07|/mnt/wd/thsxw/thsxw_mtr_womd07_139_ordercert_20261214|/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_ordercert_20261214 [C02]|
|08|/mnt/wd/thsxw/thsxw_mtr_womd08_139_ordercert_20261214|/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_ordercert_20261214 [C02]|

V 为历史 /mnt/evo/thsxw/womd_eval/formal_v1。正式与证书分开签收，正式选择固定，证书不重拟合。以上未交项不作完成推断。[C01][N01]

SUPERSEDED-OK M6_MTR_INPUTS_r2.md 上一版交付快照，仅用于追溯原输入行。[C01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\M6_MTR_INPUTS_r2.md | 51f80c8395c69ecf45265ece64b395e8c85946b85572bf1ab42c20bc45427243
C02 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C03 | line | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | 69 | contains "正式先签收，选择与支持取自正式一侧，不重拟合"
C04 | line | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | 70 | contains "有签字就读，没有就跳过并在回执里写明未读"
C05 | line | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | 55 | contains "证书孪生与你在 CL1124 验收计划里为正式顺序账本定下的做法相同"
C06 | line | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | 49 | contains "与该颗按 CL1124 做的顺序对照正式账本逐一相同，无缺无重"
N01 | nocode | 本次工作范围、签字分支的回执措辞与未核实状态。
```
