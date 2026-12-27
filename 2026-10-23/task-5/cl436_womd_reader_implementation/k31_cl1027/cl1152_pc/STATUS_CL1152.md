# CL1152｜12 月 14 日读取线现状

Tier 1 - 合成接线与真实到站验收分列，以免误排正式读取。本页只报准备进度，无运行授权。[C01][N01]
Action: none
Kind: disclosure

**两条线已并行接线，PC 合成测试均首次通过。目前无需另加读取会话。** 真实输入沿用 CL1137 已核范围。共用表选 241 的 k31_a.jsonl，MTR 06 正式主账已逐片核过，07、08 仅核头。[C01][C02][C03][C04][C05][N01]

|线别|本次跑到哪里|还缺什么、等谁|
|---|---|---|
|DenseTNT|三颗各四个合成窗、225 个动作，按键核原库与派生件的坐标、分数、首最大、两套 F0 和替换轨迹。错序、整块截半、单精度改写均拒绝。[C04][C06][C07]|等 **CL1153 账本线**三份派生件、源库与签收回执、实际键编码及逐窗和全流摘要。等**统筹**另派传输和到站验收。**读取线**将合成接口换接实际清单，核三颗 S0 几何及全量输入。[C08][C09][C10][N01]|
|MTR|正式、证书各两个合成窗，每侧 159 主动作、33 顺序动作。正式先签收，证书沿用正式选择与支持。顺序账和同机凭据用合成接口。[C05][C11][C12]|等 **MTR 执行线**交 07、08 主分片及三颗主证书的可读位置与回执、08 合并覆盖证据、逐颗 O 与 O_CERT 及 CL1133 同机核验。**读取线**再接实物、F0、配对拟合与联合输出。噪声单列。[C03][C13][C14][N01]|

**共同待办。** 训练线补校正及偏差统计，依赖项单列。统筹安排九窗来源核对签字单，来源方提供受保护来源与权限绑定。读取线补最终入口、逐模型正对照和全规模演练，负责人另签正式放行。[C01][C09][C13][C15][N01]

**NDPNet 人力估计。** DenseTNT 共用路径稳定后，额外一至两人日。按半至一日核三颗实用适配器、sigmoid 分数与输入身份，半至一日接独立正对照、配置和交签估算。若从共用路径尚未完成算起，合计约三至六人日，含 DenseTNT 共用工作，不重复相加。等账本线三颗主账签收及另派导出，未计等待、正式计算或签字用时。[C01][C02][C15][C16][N01]

**盘与分数。** 六件共 58,060,271,892 字节，接收根 `/home/thsxw/womd_recv_v1`，先派 DenseTNT。执行方写前实测 241 的 `/home`，少于 460,000,000,000 字节即停报，不改放 `/mnt/evo`。本轮只测边界，未连服务器、读真值或写访问日志。[C01][C04][C08][C10][C17][N01]

R-9 第 17 行的「核概率和」有误，按勘误执行。DenseTNT 原生对数分数逐字节保留，核有限性与首最大，仅权重敏感性视图归一。派生布局不变。[C10][C15][C18]

第零步核 CL1152 回执及所引三份摘要相符。测试预案与原始输出在 dense、mtr 子目录。前提与操作底单见 records，统计至制文前，含并行子会话。[C01][C04][C05][C19][C20][C21][C22][C23][N01]

```claims
C01 | sha | T5\cl1152_gate_reader_cl1137_real_inputs_and_dates\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md | 7931cc4774dbaec9883ee19115b847d1ca6104c305f4344ea92f081e8ab83f97
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_MTR06_r2.md | 3022eda2bb808d975a5498d8a8ca4f71a272f66099a20195c5b3b37e001ad030
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\dense\records\run_01.txt | e8da61730ca57250a01ec3e89dec4b8039a8d45c7756a42718d1e33942bea953
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\records\TEST.txt | bda7f1bf9cf32650b120663c25376bb5eae31b384430306b87eb520c73c6ab5b
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\dense\derived.py | 8638eca40cfbed13115ee37fa9f970e82543ee354697a589f307c87bc9bf1b14
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\dense\check.py | ab9853738984a9627ae60f6d7e9941cf5c6adc82862d54e2ffa0b8ed3bafb71b
C08 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\test_paired.py | 6143136248d2ffb02a07c47ab898f6a46bd28fa18dc69e4decca7d8febc0b096
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 57717d401aff8c34ddae0e63c95833b66a08ae7374d2b971827650c9e1b293c6
C14 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\records\scope.txt | 88aea12b9a74cc4134553ad452985384e306f0206878268233ecaf8f7c404268
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\ERRATUM_CL1152_R9_DENSE_SCORES.md | 7abf6f9cf7c07a1e4d7131c5962858ffa4da28ac191f391ef80aa593ee987fb7
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\dense\PLAN.txt | 9c0323b19fea0da81e9a932311c5a81510837542f492fb91dda5df8bb24fb5ce
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\PLAN.txt | 321fd3f3984603691afe206503e6ec79a62d7bf65b37cd179d2ce32db0cd6830
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\records\access.jsonl | 2d9833fbbff1f4de2f5c08f51efe7dbd2eb77141fba32b65583e784cab3abdf5
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\audit.py | 1fae5c8977ea67c2c9a1065f50e113eef0c6a656634243c29ff423f342ed898e
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\records\PRE.txt | 3da59679fba354690a5da4105e3819c639f4d449ca3e14196f3443bd186080cf
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
