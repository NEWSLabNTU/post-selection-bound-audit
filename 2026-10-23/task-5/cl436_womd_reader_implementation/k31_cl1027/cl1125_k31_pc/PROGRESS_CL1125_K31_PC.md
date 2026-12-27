# CL1125｜DenseTNT、NDPNet 的 K31 历史特征生成进度
Tier 1 - 错用历史上下文会影响策略与校正的输入。正式接入前可从历史投影重算。本次仅 PC 合成开发，未产出正式表。[C01][C02][N01]
Action: none
Kind: disclosure

**已跑通 PC 合成路径。** 生成器从带摘要的历史归档和有序窗口索引出发，逐窗解压，核身份与截止帧，按给定槽序转到 SDC 坐标系。历史表在三颗间共用，几何和权重按本颗 S0 算。正式表以 241 CPU 原地产物为准，其他机器的表须与之逐位相同才可替代。当前没有跨机一致性证据。[C01][C02][C03][C04][C05][C06][C07][N01]

## 一、已经实测的范围

|环节|结果与限制|
|---|---|
|历史入口|按 build_stream.py 的 native_v1、窗口表与 gzip 成员布局造合成 tar。PC Python 环境缺 google.protobuf，测试用合成 JSON 对象替代消息解码。已写真实描述符解码接口，未执行。未开真实历史包、真实 S0、标签或服务器。[C03][C04][C05][C08][C19][N01]|
|输入列|按名册原序，不按距离重排。取 CL162 消费的局部位置、类型、航向正余弦与锚点速度分量。只填消费列，余列占位，不作完整原生张量。主表保存折、有效位、上下文、速度、物理身份和数量。没有候选的窗保留元数据，eligible_context 为假，18 列占位不属于可替换窗设计矩阵。[C03][C06][C07][C09][C10][C11][C12]|
|合成验收|60 窗含 33 个可替换窗、27 个不可替换窗，含仅有 SDC 的窗。调用现有策略特征函数核 30690 行替换，含排名、边界、H_cv 和上下文。另核三颗合成 S0 的 29 列、36 列视图，未拟合、未评分。两次同机输出摘要一致。错锚点、位姿、动作数、对象、额外帧及错包摘要六例均拒绝。[C04][C05][C06][C07]|
|工程修正|首轮测试把旋转后的双精度范数与数学整数作精确比较。九十度旋转的单精度余弦有舍入尾数。按 cache_build.py 第 131–133 行，复核两轴旋转值及转双精度后的范数，零角仍精确核 7。生成器、夹具输入和其余阈值不变。原输出、诊断与说明留在 records。[C03][C04][C05][C11][C13][C14][C15][C16]|

## 二、241 CPU 的时间和容量

**241 的实际小时数还不能给出。** 目前只有 PC 计算参照。若仅作同吞吐情景推算，5858 窗共用表一次约 38–39 秒，按同样 JSON 行长约 1086 MB。含合成解码、转换、写出和文件散列。另把 33 个可换窗的动作特征展开时间按 3247 窗外推，约 24 秒一次。现有策略调用每次在内存展开，未把这笔时间算进历史表，也未假设已能跨进程复用。[C03][C05][C06][C08][C17][C18][N01]

|颗|共享历史生成|该颗两视图增量的 PC 外推|该颗新增落盘|
|---|---|---|---|
|20261006|共用一次|约 351 毫秒|当前在内存生成，无独立文件。[C17][C18]|
|20261007|同一份|约 349 毫秒|同上。[C17][C18]|
|20261008|同一份|约 345 毫秒|同上。[C17][C18]|

逐颗参照是五次取中位，按 60 窗等比例放到 5858 窗，仅测已在内存的 S0 生成两套 F0。两套双精度矩阵按筛前 3247 个可替换窗净载荷为每颗 1688440 字节。没有计入主库传输和扫描、实际解码、拟合、访问或读数。实际列值精度、地图字段和磁盘环境会改变耗时与文本大小。无法用这组数证明正式链路能在一分钟内结束。[C17][C18][N01]

## 三、下次真实无标签阶段

获准后用 241 CPU 和绑定的描述符、完整历史包与窗口表核实际解码、列值、资格掩码、排序及吞吐。按已接入的主读取入口做字段交接，实报共享耗时、每颗增量、峰值与字节数。仍需完成九个排除窗的原始身份核对，范围另按授权。既有 bind 使用按 ID 对齐的输入，当前只试到特征消费函数，未用实际归档做全链验证。[C01][C02][C03][C06][C07][C12][N01]

**记录。** PC 计划见 PLAN_PC.txt，生成器 history_k31.py，验收 check_pc_r2.py，独立计时 measure_features.py，原始输出为 records/PC_02.txt 和 records/PC_ESTIMATE.txt。PC_SCOPE.jsonl 为共享工具底单，主要涉及第 6–16、22–26、32–39、43–45 条。程序按自身设计导入既有特征与读取函数，未动原输入代码。MTR 乙节仅走读和文档处理。[C03][C04][C05][C16][C17][C18][C19][C20][N01]

SUPERSEDED-OK check_pc.py 首轮诊断依据。正式记录使用 check_pc_r2.py。
SUPERSEDED-OK reader_r2.py 沿用戊段已绑定的特征函数。


```claims
C01 | sha | T5\cl1125_gate_densetnt_inputs_and_k31_feature_table\GATE_CL1125_DENSETNT_INPUTS_AND_K31_FEATURE_TABLE.md | aa1f10ed6475c4e16026306742c00e54bbc40b4eddd41a079af0af93bfdae4a1
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\history_k31.py | 94fa553a13d6c77bdb374ca62bf2021608e4ef6edd9ddeb778c75e2218d392df
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\check_pc_r2.py | f90fcad2695bcbf17882e24191cd70dbe92c2a61c8293c46bef6b6a173274fbc
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\records\PC_02.txt | 134bd65784580905b598a4d260e4e286f5b94173417876870b558750acd8c064
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_stream.py | f04105c92e1f0969778e2111db50e30077b86103360e52d620610f460bb67af3
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\candidate\main_r3.py | 6a02f070ca261b45586775913f5e44e12a9c830ce783f8d2a40624506700136c
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\check_pc.py | 7cb1e5f4840c4d782464181cf0d2f8c3fc358d24d9b570a00d68cac78a3f282f
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\records\PC_01.txt | cea5f200912c3438b7c747824ecdd5350ed139b38809084557ea348481f2a55d
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\records\diagnosis.txt | 968bd9cbb28d2f911720e1df8577a1635c8b34ede540e592b7b3859a5b055e40
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\records\FIX_02.txt | e43c2c491a7987de019a6a1c49b913bd746787dc44554d7e2231e66cbe71dec2
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\measure_features.py | 77cb8c98e1ffaa39b8cc07ea58b870b27cdfaf88903ed01d0c80614b9b4131e5
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\records\PC_ESTIMATE.txt | fcbf3e42e7e69da6045b9e120293d2ec1c594ff2c35871bae58e29c241f8d74b
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PLAN_PC.txt | b2c9d4fb56e2be24c8afa3329ff80c1f641cea31ded526b85376bfbdccd13001
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\PC_SCOPE.jsonl | 40d91d6952211765d43d6df7e7cea35383b405e82ebfb0acb8127ec42aa98a33
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\inspect_pc.py | 5e96cf48df6df079423bca6cee04e72ff183d4795f31cb5f0c1c97efa1d49ebb
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
