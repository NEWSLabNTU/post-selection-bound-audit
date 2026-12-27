# CL1137 R-9｜DenseTNT 与 NDPNet 送达 241 的格式
Tier 1 - 错序或精度变化会破坏配对，可在开标签前由原库重新导出。仅供统筹派发传输。[C01][N01]
Action: none
Kind: disclosure

**两模型均收前三十帧无损派生件。** 合同 P1、P2 只计 raw21–50，读取入口取六路三十帧。逐模态切原字节，分数、顺序和动作不变时，登记计算的数值输入与整库相同。派生件不能独立核后半轨迹或复原整库，源库须保留。如源端不能逐行证明等价，停传该派生件，改报整库容量。[C02][C03][C04][C05][N01]

|模型|每颗净字节|三颗净字节|整库参照|
|---|---:|---:|---|
|DenseTNT|9,676,711,982|29,030,135,946|三库实报合计 86,883,606,528 字节。[C03][C06][C07]|
|NDPNet|9,676,711,982|29,030,135,946|按相同菜单及布局计算，未核实际库大小和签收。[C04][C07][N01]|

**源端。** 每模型每颗独立一个无头文件，按绑定的 windows.jsonl 原序及动作生成器原序写 S0、D、R、O 全部动作，以生成器实际枚举为准。每颗 3,299,254 行，每行 2,933 字节，无填充，依次为全库从零起连续动作序号 u4 小端、原 top_index u1、原 xy60 各模态前 30 帧的 (6,30,2) 小端 f8、原六分数小端 f8。逐模态各取前 480 字节，不能直接取整块前半。禁止转精度、重排、重新归一化和坐标变换。[C02][C03][C04][C07][N01]

核整库及回执摘要、全六十帧有限性、分数范围和首个最大值。逐行核模型、种子、权重、窗口、SDC、锚点、动作、消耗对象原序和进出对象。由原库独立生成逐窗物理键及切片字节摘要，与导出件读回逐窗相符。随附原回执、签收、源库身份、脚本与配置摘要、窗口表及动作代码身份、每窗起始序号和行数、键编码约定与摘要、逐窗及全流 SHA-256，压缩时另报传输摘要。[C02][C03][C04][N01]

**241 接收。** 先核绑定和散列，逐窗重建键与序号双向核对，无缺重，逐行核形状、有限性、首个最大值与分数，DenseTNT 核概率和，NDPNet 核 sigmoid 范围和正总量。六件合计 58,060,271,892 字节。建议另划 60 GiB 供直接流写、原地核验和清单，不同时保留压缩包和展开副本。另留其他链 71 GiB 及本线历史工作空间。写前按实况复点，落点另派。[C01][C05][C07][N01]

**核对范围。** 本版删去首稿未标注的 GiB 约数，精确字节与判据不变，原回执保留。[N01]  派发摘要、相邻 PASS 相符。第零步发现原包装器不含 133，已获负责人窄补充，与本页计量无关。计划 PLAN_R9.txt、脚本 r9_budget.py、输出 records/R9.txt。本页为布局计算，未传输或验收账本。前提为合同、两表、入口及 CL1118，依据依次见下。会话范围底单随甲乙合交。[C01][C02][C03][C04][C05][C06][C07][C08][C09][N01]

```claims
C01 | sha | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | b00a70ea3e403f691b00ac30a70f4f1053068a00efc4f8cc6fb7a13cebde366b
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5832f19daa313c02c5951832237bfe1c0ef6cc197900dc6b00f38ee4e7f48ed9
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\records\R9.txt | 9adc13d8935b07d0649366c5e80e5bb75dca4685d4c6167faa565f7594f5e4c6
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\PLAN_R9.txt | bd98e9cf1c1370c441afa876649502a9a9e863283450ddb5ea71d1922d179ce3
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\r9_budget.py | cd1f286c3c079907ea99ca80bd660f92d4dff4324a3e37a3a10950b7a1029de5
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
