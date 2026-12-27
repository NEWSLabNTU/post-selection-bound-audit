# H-6 · NDPNet WOMD 第一颗之前的一次收件清单
Tier 1 - 本地来源核对。位置来自启动文件，只表示当时的安排。请以签收的回执确定实际落点。[C01][C02][C03][C04][C05][N01]
Action: none
Kind: disclosure

**建议另取三颗无标签 S0。** 两个模型共用表结构，但 NDPNet 的原生列是 sigmoid 分数。DenseTNT 的 S0 抽取件不能证明 NDPNet 实际写出了同一约定。首颗与另两颗的适配器摘要不同，三颗分别绑定。只需现有 S0 行和身份回执，不新增前向，不给评价标签。本段没有执行抽取。[C01][C02][C03][C04][C06][C07][C08][N01]

W 为 243 上 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203。P 为 PC 上 T5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work。V 为历史 241 上 /mnt/evo/thsxw/womd_eval/formal_v1。各主账目录收 predictions.sqlite、receipt.json 及独立签收，权重只绑身份。下表与 INPUTS_NDP.psv 对照使用。[C01][C02][C03][C04][C05][C06][C08]

|项|输入|生产者|位置及来源|绑定方式|现状与需补件|
|---|---|---|---|---|---|
|L06|20261006 主账|NDPNet|243 W/ledger_ndpnet_20261006。权重在 /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/private_ndpnet_s06_20261209/epoch32.ckpt|acf53529…，适配器 0c6702b5…，启动脚本与启动回执一致|启动依据已定位。需终态库大小、预测数、库和回执全摘要及签收。[C01][C02][C05]|
|L07|20261007 主账|同上|243 $HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007，同级 weights/epoch32.ckpt|6bfadb03…，适配器 c223049d…|同上。确认实际落点与启动稿一致。[C01][C03]|
|L08|20261008 主账|同上|243 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008，同级 weights/epoch32.ckpt|91260117…，适配器 c223049d…|同上。须逐颗签收。[C01][C04]|
|MENU|SDC、锚点、pose、槽及候选顺序|原生动作生产方|逐颗 native_v1/windows.jsonl 对 PC P/final_evidence_r4/native/windows.jsonl|核动作表及 shared_actions.py，逐行核 consumed_ids、进出对象与物理键|需实用表与完整摘要，勿用路径相似替代。[C02][C03][C04][C06][C08]|
|CACHE|初始、排除及缓存名单|缓存生产方|P/indexes/stage0/windows.jsonl 与 P/indexes/cache/WINDOWS.jsonl|按 ID 对全集位置，另算未筛字节序号及终窗顺序|补排除表、输入映射和签收，不用原十四槽计数。[C06][C07][C08]|
|HIST|raw0–20、掩码、顺序、速度和上下文|历史生产方与读取线|逐颗 native_v1 历史包及描述符|核 payload_sha256、槽次序和真实 K31 特征生成器。派生 CL162、F0 所需列|需绑定后的历史与上下文。合成夹具不验证历史生产端。[C06][C07][C09]|
|FOLD|折和顺序|读取线|V/cl279_port/FOLDS_WOMD.csv 为历史线索|D8 逐场景加盐散列模五，三颗同序|需冻结名单折表和终窗重抽身份。[C06][C07][C09]|
|SOURCE|转换来源、定位、标注与解码|来源方|241 历史 V 和 CL436 旧配置为线索|重核逐场景摘要、SDC 唯一、轨迹计数、标注和 proto|需现场证据及新授权。此处不确认任何受保护来源的现状。[C06][N01]|
|GATE|S0、CV、有效位|读取线|历史末两有效位置及获准 T1 内 raw21–50|保留全三十帧有效窗，原生减 CV 的成对区间上端严格小于零|只能在获准后形成实际门。[C07][C09]|
|TRAIN|C-train 与训练侧 12b|训练方|有效位置待给|训练 SDC、同颗检查点、九切点、十层支持数和中位数，另列训练统计|缺表时 W3 待定，W4、W2 和 E9 独立。[C07][C09]|
|RELEASE|代码、控制器及许可|读取线、统筹、负责人|根及机器待定|签收三库、来源、读前正对照、预算、复测证据与一次性权限|需逐模型 K6、同输入复测及正式签发。噪声与曲线另列。[C07][C09][N01]|
|S0|每颗全部 S0|账本线|从各自主账无标签抽取|原表十三列见下。另收 DDL、metadata、脚本摘要、源库与回执摘要、抽取行数、压缩及裸流摘要和传输回执|建议连同上述材料一次收齐。无真实动作评分请求。[C01][C08][C10][N01]|

原列为 model、seed、checkpoint_sha256、window_id、sdc_id、anchor、action、consumed_ids、outgoing、incoming、top_index、xy60、scores。保留六路六十帧二维双精度小端原块和六个分数。核格式、有限性、首个最大值及 NDPNet 的原生取值范围，不要求和为一。只在敏感性视图内按合同使用归一权重。[C07][C08][C10]

SUPERSEDED-OK RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh Source for seed 06.
SUPERSEDED-OK RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh Source for seed 07.


```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\integration02.txt | 1031d8b744fa2bbb54eef85683a2578406dcfa1255abf8ccdc8de6c0fc4cf67b
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP08_243_FORMAL_CL1017.sh | 1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\NDP06_243_FORMAL_LAUNCH_RECEIPT_20261209.json | 932fe1394b12b19d3341922f918b71c77446cc6ab2c3169dd9ea16e58709188b
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_NDP.psv | 1db8ceee749afc41406ba8e307ec2aca6790f954610bfbba2045622588181321
N01 | nocode | Scope, planned checks, estimates or limitations.
```
