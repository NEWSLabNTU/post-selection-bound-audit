# P12　29H 首批两岗共用内存接口 [C3020][C3021]

Tier 1 - 键序或单位错会改变三颗共用目标。按原序逐窗对齐后在本机合成例核对 [C3020][C2924][C2955]。
Action: none

## 1　第零步和来源 [C3020][C3021][C3026][C3027][C3029]

派单旁证存在、末行通过、摘要和填后绑定相符。原 canonical 第 397–401 行还调用旧首读。本次彻底断开，分别取本格独立无标签名单顺序。原 29G 只核小块，未见与本次补接理由相反的证据。两格各自作业，无跨格配对或求交 [C3018][C3020][C3022][C3024][C3027][C3029]。

## 2　交付约定，均为 Python 内存值 [C2924][C2955][C3020][C3024][C3029]

这是接口选择。每次一个格，先独立绑定原有序名单 axis，再逐颗逐窗提供。可以边读边组行。共用侧只接明确列集合。来源证明、逐件许可和开件前无标签证据留在原岗，不能用投影后字段冒充。无证明时仅报缺项 [C3020][C3022]。

- 顶层 dict 仅含 cell, axis, columns, seeds。cell 取 AutoBot 或 Wayformer。axis 是唯一非空字符串元组，保留原始窗键和原名单顺序，含无替换窗。AutoBot 用 scenario_id，Wayformer 用 vehicle_day，分片名不当窗键。columns 为非空有序元组，每项为二元组（原特征列名字符串，原单位字符串），F0 全宽，单位沿原写端。seeds 是三元组，每项为二元组（颗标签字符串，行元组），依次为 06、07、08，实际写端颗号与三位置的对应由原岗单独举证 [C2924][C2955][C3020][C3024]。
- 每行 dict 仅含 key, fold, slots, outside, actions, top_m, x。key 与 axis 同位相等，fold 是原折 Python 整数零至四，三颗同窗同折。原折程序或同序依据不明时留缺，不用人工折或重新排序代替。slots 是从焦点槽零开始的对象号元组，尾部空槽用 None。outside 是槽外对象号元组，原序无填充。对象号保留原 int 或 str，不能把字符串别名和数字当两车 [C2924][C3020][C3024]。
- actions 是原物理行序的三元组元组。每项为 (kind, outgoing_id, incoming_id)。首行为 ('S0',None,None)，删除为 ('D',出槽对象号,None)，替换为 ('R',出槽对象号,入槽对象号)。列表位置即从零开始的物理行号，全部行与 top_m 对齐。只把 R 投影成可替换菜单。AB 保留身份件原序，核槽与候选索引后映射对象号。WF 先 S0 再按槽 D，再按出槽在外、外池在内的次序枚举 R，有外池时非焦点有效槽为三十一个。两岗均须核实际行与原身份，不按分数重排 [C2924][C3024][C3029]。
- top_m 为有限 numpy.float64 数组，形状 (A,30,2)，A 含原生、删除、替换。逐行动作按六模式首个最大取首选。AB 取原三十帧 xy，WF 取前三十帧前两坐标。沿原坐标系交米，原岗另证尺度与方向。共用侧原生乘一千，位移先用米减同窗原生再乘一千，只换算一次。x 是同窗未标准化的原 F0 特征，有限 numpy.float64 数组，形状 (len(columns),)，原单位和列序。如原程序另有缺失编码，先报原定义，不擅自填零。禁止交旧校准、评分、增益、门、赢家或目标 [C2924][C3020][C3024][C3029]。

## 3　验收计划与前提 [C2902][C3026][C3027][C3028][C3029]

先交接口。仅核普通源码定义，未运行两岗程序。合成验收前另定计划、脚本和单错反例。第零步和源段见 records/zero_29h.txt、records/schema_sources.txt，旧投影及共享目标仅为单位和键序的前提。文证由 gate_k.py 处理。底单和命令扫描随同单终交 [C2902][C2924][C2955][C3026][C3027][C3028][C3029][C3030]。

SUPERSEDED-OK deep_02.py 只作指定的无标签字段和旧入口依赖出处，原文件不导入 [C3020][C3024]。

```claims
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C3018 | sha | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633
C3020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C3021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C3022 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_PRIMARY29_20261229.md | 06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4
C3024 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C3026 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\zero_29h.py | c61ec7df756a4c6f4f051d49d7566f3df52ee6580263c4bb649af78ce4bcc78e
C3027 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\zero_29h.txt | 0b68dfe159daa3c05761eb84793fd3274e010d028459ed1b1e49b099ab4fd4a8
C3028 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\schema_sources.py | b239c77d5d28b3fbf215b264a4f872ccfbe9c0e12ab385827002c92fad125daa
C3029 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\schema_sources.txt | 88d2c41b0a1b5950b373b675971823f6830d97e6b68a73dc7d5dfe21550d64e9
C3030 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
```
