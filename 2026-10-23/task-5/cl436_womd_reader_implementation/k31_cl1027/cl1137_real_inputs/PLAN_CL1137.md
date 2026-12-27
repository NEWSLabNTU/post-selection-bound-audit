# CL1137｜241 CPU 无标签验收计划
Tier 1 - 错位会影响后续读取，当前可从原件重建。本计划不授权接触标签。[C01][N01]
Action: none
Kind: disclosure

第零步核派发与补充的回执和摘要。原件不支持 133、生成器缺依赖权限两项已由 CL1140 补足。未发现其他与启动理由相反的证据。甲乙运行前绑定如下，丙按此前单列的 PLAN_R9.txt 核算。每行检查器路径与完整摘要见对应 claims。原始记录与会话扫描随交付。[C01][C02][C03][C04][N01]

|性质|脚本|应通过的判据与来源|应拒绝的反例|
|---|---|---|---|
|R-1|[C05][C06]|CL1118 D-2、D-3 与构建器。全包、描述符、内外表及逐件摘要正确，5858 窗逐一解码，姿态、截止、对象原序和有效帧核齐。[C07][C08][C09]|换描述符或翻一个历史字节，各拒一次。[N01]|
|R-2|[C05]|仅绑定历史、描述符和索引，逐轨 21 帧，信号不越界，无目标注释。限制数据文件打开。[C08][C06]|合成轨道多一帧。[N01]|
|R-3|[C05]|两进程同输入同代码生成，同长同散列且读回逐字节相等，依登记原序。[C01][C09]|以距离重排对象。[N01]|
|R-4|[C05][C06]|按 PC 各列规则重建历史掩码、坐标、速度、航向、类别、填充及上下文。槽上限 31，3247 个可替换窗展开 2996460 行，逐项核排名、边界和 Hcv。S0 几何延期。[C10][C11][C12][C13]|翻一个有效位。[N01]|
|R-5|[C05]|每次实测墙钟、CPU、峰值 RSS、逻辑和分配字节。每颗增量未知，不以合成耗时填充。[C01]|自检缺 RSS。[N01]|
|R-6|[C14][C15]|CL1118 M1、M2 对 06 实际流，5858 片、55019428180 字节、3150786 动作、每片十二字段，原名单与片双向同序、逐片摘要、六编号回取与全 64 首最大一致性分开核。[C16][C17][C18]|交换两片，另删一片。[N01]|
|R-7|[C14]|D-4 的 5867 个全集序号去九项等于缓存，实核 MTR 键与 SDC，记录噪声序、缓存序、字节序关系。[C07][C19]|换入一个排除窗。[N01]|
|R-8|[C14]|D8 重算实际 ID 的盐化 SHA 模五。06 现场头和 07、08 已绑定头的 ID 与折逐项同序。全程测时与峰值。[C13][C16][C20][C21]|换一个同折异名 ID。[N01]|
|R-9|[C22]|按既存单项计划核两模型每行动作号、首最大编号及原始双精度切片字节，核整库参照。此前已单交。[C03][C23]|派发不要求运行反例。少一个分数即行长错误。[N01]|

启动脚本分别为 [C24][C25]。预估每项流式内存约 2 GiB，起跑检查至少 4 GiB。两表预留 6 GiB，保留另链 71 GiB，写入传输前另计输入及临时量。R-1、R-3、R-6 实质不符立即停，输入、线程和判据不随结果调整。[C01][N01]

```claims
C01 | sha | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | b00a70ea3e403f691b00ac30a70f4f1053068a00efc4f8cc6fb7a13cebde366b
C02 | sha | T5\cl1140_supp_cl1137_route_133_and_feature_file\SUPP01_CL1137_ROUTE_133_AND_FEATURE_FILE.md | d56670ab5f3d465306d7db4b43c37c9599fe8f8d4f0f1303d327978d116f30a7
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\PLAN_R9.txt | bd98e9cf1c1370c441afa876649502a9a9e863283450ddb5ea71d1922d179ce3
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\prep_inputs.py | c77bf69552b77f778b060db739318de25ea8bc4cf35ad5fc3a51ae4698a393c1
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ksrc\run_k31.py | b3951b2bf40021fc03e5d6bc7e6b007ded1be3e0617f31e9c29153f134fa06d9
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ksrc\history_k31.py | d43f1508311fba53cd8602b3e502a226a9cea3f110a343426336b479676d8531
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5832f19daa313c02c5951832237bfe1c0ef6cc197900dc6b00f38ee4e7f48ed9
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_stream.py | f04105c92e1f0969778e2111db50e30077b86103360e52d620610f460bb67af3
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\check_pc_r2.py | f90fcad2695bcbf17882e24191cd70dbe92c2a61c8293c46bef6b6a173274fbc
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\msrc\verify_mtr06.py | 6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M1_M5_FACTS_20261213.tsv | f342debe205d38cb7cf39d921c2db3927cacf02496efeeb1ced4103811ead0fa
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M2_SHARD_HEADERS_20261213.json | 6d2233f2ddda01016a41678a041b92bb313d55365579ebb98cda21760d93b53f
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 39bed2ab7f4a0e7b215d062f49474274071a878b2981705307be5fb83accf505
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__HEADER.json | 485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__HEADER.json | d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\r9_budget.py | cd1f286c3c079907ea99ca80bd660f92d4dff4324a3e37a3a10950b7a1029de5
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\start_k.sh | 052162f483f904ceb4b64dc850e20c9cd5362dbd2ca030e1d570278eb2cedbc8
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\start_m.sh | 2c2fd89878a20957fb59d79550f0ec53caf495dcb59d73bc1a423e0086d09d81
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
