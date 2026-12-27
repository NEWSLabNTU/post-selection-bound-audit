# CL1137 乙｜MTR WOMD 06 无标签真实账本接入
Tier 1 - 正式接线错误会损失访问。当前核验可以按绑定输入复查，仅交无标签证据。[C01][N01]
Action: none
Kind: disclosure

**R-6 至 R-8 通过。** 241 原始记录 #7401，退出码 0。首颗正式主账逐片通过。另两颗只核 CL1118 留存的正式头，未接入其分片。没有读标签、拟合或评分，结果只支持本次输入接线。[C02][C03][C04][C05][N01]

本版仅将首稿被门当成文件摘要的折表内容摘要改列前缀并指明原行。原稿与回执均保留。[C02][N01]

## 1 观察和范围

|项目|实测与边界|
|---|---|
|R-6|实际 adapter.stream 从正式 06 读入 5858 片，共 55019428180 字节、3150786 动作。逐片核摘要、十二字段类型与形状、动作身份和批次，保留六编号互异且回取轨迹一致，top1 等于原 64 列首最大。未重演模型的模式筛选。删除一片、两片互换两个方向分别被拒。[C02][C04][C05][C06][C07][C08]|
|R-7|5867 个全集序号与位置一一对应，剔九项后缓存 5858 个，MTR 名单与缓存同序，按键双向相等。噪声序号与未作真值筛选的缓存名单 UTF-8 字节排名一致。映射摘要 d10f193d3422…，换入排除窗被拒。未回原始评估分片核九窗身份。[C02][C04][C09]|
|R-8|按 D8 对实际场景重算，三颗有序 ID 与折对摘要均为 71184cfe2de5…（全值见第 32–34 行）。折零到四分别为 1158、1261、1121、1154、1164。换一个同折异名 ID 仍被拒。[C02][C04][C10][C11][C12]|
|全程|台北时间见 #7401 首末行。Python 计时约 517 秒，含绑定、索引、折和反例，峰值 RSS 453904 KiB。准确秒数见第 48、49 行。传输、外层 SHA 检查和正式计分不在计时内。[C02][C03][C13][C14]|

读取线环境 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，版本、低优先级、起跑内存 98456563712 字节、负载三值及盘余量在原始记录第 1–12 行。只读主账 formal 和 inputs_full_s06_20261209 指定文件，工作根内只用已传副本，未占卡。[C02][C04][C15][C16]

## 2 首颗前剩余量及清单修订

**人力估计三至五人日。** 预计一至两日接证书、顺序对照和配对支持，一至两日做资格、拟合和联合输出，一日做全规模正对照与放行绑定。原 H 报告的真实字段头与主账接线已有本次证据，仍缺其余账本实际绑定。按独立主读准备，未含噪声、外部签收等待或正式读数。[C01][C02][C17][C18][N01]

**机时按账本扫描单列。** 按本次同机同吞吐，正式和主证书各扫一次约十七分钟。若正对照和正式各走一轮，仅这部分约三十四分钟。证书吞吐尚未实测，顺序账本、标签解码、拟合和重抽用时未知，不能把这个估计当作总时长。[C02][C13][C14][N01]

本段更新 M6 r3 的 O 和 O_CERT。三颗均按双算准备。每颗 O 签收时绑定 CL1133 H-1，O_CERT 绑定 H-2，均核 H-3 规定的同机、卡、环境包、权重及配置，收回执路径与摘要。正式先签收，证书固定正式选择与支持，不重拟合。仍须签署读取放行件，本次不接入这两本。[C01][C19][C20][N01]

## 3 第零步、前提与工程记录

派发和补充均先核相邻 PASS 与 SHA。原工具白名单、特征依赖缺项由 CL1140 解决。计划 PLAN_CL1137.md 在运行前过门，未改脚本和判据。原始结果、外部启动摘要、反例及前提分别绑定如下。[C01][C02][C03][C21][C22][N01]

- SSH #7389 沙箱连接受限，保留原错，获准后同一探测 #7391 成功。#7396 建根，#7397 传小件。PC 子会话读源码时修正 PowerShell 下标写法。R-9 首版缺 GiB 约数标签，删约数后过门。甲的传输编号冲突另记，未影响本次 06 原件。[C16][C23][C24][C25][C26][C27][N01]
- 133 共访问两次。首次依当时用户批准用任务目录 ssh_log.py，SHA-256 `b65f47c00cbc8ed79ba97c44599bf13769154e289af115e4ace399b166158332`，白名单仅改为 133 和 241，见本地 #0001。收到 CL1140 后副本停用，仅用 n0_133.py run 重取两份指定描述符，见 cl1137_descriptors_01.txt。两次均只读，采用第二次核过的副本。[C21][C23][C28][C29][C30][C31][C32]
- 本会话和两子会话的命令与改件底单见 records/calls_m.jsonl，扫描见 records/scope_m.txt。前提按编号归属，范围至乙段导出。脚本内读写按清单、入口、SSH 记录补齐，扫描自身、后续文档和甲段传输在总底单收尾。未将往期准入沿用为本次授权。[C03][C04][C15][C23][C24][C33][C34][N01]

```claims
C01 | sha | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | b00a70ea3e403f691b00ac30a70f4f1053068a00efc4f8cc6fb7a13cebde366b
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7401_10.4.42.241\stdout.txt | 6e3c927f97dd66ee6875043568c6054783415b7390b463b798e9f073dda7e001
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7401_10.4.42.241\meta.json | c7f0f2eb82c15f1346acbfea2ab7064ba5af1b85012a9494a69811b67578d791
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\msrc\verify_mtr06.py | 6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M1_M5_FACTS_20261213.tsv | f342debe205d38cb7cf39d921c2db3927cacf02496efeeb1ced4103811ead0fa
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M2_SHARD_HEADERS_20261213.json | 6d2233f2ddda01016a41678a041b92bb313d55365579ebb98cda21760d93b53f
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 39bed2ab7f4a0e7b215d062f49474274071a878b2981705307be5fb83accf505
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5832f19daa313c02c5951832237bfe1c0ef6cc197900dc6b00f38ee4e7f48ed9
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__HEADER.json | 485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__HEADER.json | d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7401_10.4.42.241\stdout.txt | 48 | contains "516.576281"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7401_10.4.42.241\stdout.txt | 49 | contains "517.29862"
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\start_m.sh | 2c2fd89878a20957fb59d79550f0ec53caf495dcb59d73bc1a423e0086d09d81
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\transfer_small.txt | f7deeddb4bf9bcf982d528ee41414db9119caa20043bc2667f83c21100269624
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\ANSWER_CL1123_CL1124_B_CL1131.md | 70ea1954163190c212cb1d63ad68cd589e6bdef915d7ddc3e8fde2574c7e21d4
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 57717d401aff8c34ddae0e63c95833b66a08ae7374d2b971827650c9e1b293c6
C20 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C21 | sha | T5\cl1140_supp_cl1137_route_133_and_feature_file\SUPP01_CL1137_ROUTE_133_AND_FEATURE_FILE.md | d56670ab5f3d465306d7db4b43c37c9599fe8f8d4f0f1303d327978d116f30a7
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\PLAN_CL1137.md | cb7cd679904919dbec4c9b10fd964019d1da08aa920c144fbc30b4c74a1dfa4f
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\scope_m.txt | 5ee2701858147e20a7524eea567cea99be26649ae41a9187eb04fa0f41cdc573
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\calls_m.jsonl | bf2da186399ad323a6be474927ae35eef8ff08877bd1933a6ffab2d9b7fa45e8
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7389_10.4.42.241\stderr.txt | 74d55c98ab6da1cbe2dda305535652925ee1e910995e6ed19f1ec5c3fb22bcfe
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\TRANSPORT_FIX.txt | 9b23f1b9b8f7826f38fb0600e69bacd9549e391f2f6cca303a1d5dfe59dbf25c
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log.py | b65f47c00cbc8ed79ba97c44599bf13769154e289af115e4ace399b166158332
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log\0001_10.4.42.133\meta.json | be1f313863d0054e771c4092ce125d0a0f4d295dd87a57761cfd61f947caa95f
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1137_descriptors_01.txt | 0041175e165d2a72f0e8446ddd81b98c59b3f92478d55c8d50e267b46e2f1720
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\prepare.txt | 070c6b7731d00dea88d3cb9132dfc6010a78aabb06eae1d949aa8755210a5762
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C33 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\inputs.json | 9e46f3b7ea9b894ef9fa05da1df9046c5c23489c98deb797f7d6e127315d3eb1
C34 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\audit_scope.py | 7c86e595b8521692aface992560d0999a88ae7f016cabfe7acc3ec04fa41b06d
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
