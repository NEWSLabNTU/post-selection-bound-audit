# MTR nuPlan 07 开发 K7 原生 S0 单次只读定位申请 [C01][C10][C18]
Tier 2 - 重复读取或带出明细会越过原批准范围。本文仅供另案审定，未授权执行。[C02][C10][N01]
Action: none
Kind: supplement

## 待定事项 [C01][C10][C11][N01]
申请另号 MT07NU118_20261222_A01_LOC_K7_01，仅在需要判断首选轨迹是否超线、全查询概率加权误差界时使用。原批 A01 维持中止，不接续其余检查。既有三组计数和六路上界可直接引用 C10、C20，无须为这些数再次读取。[C10][C11][C18][C19][C20][N01]

拟由原岗在独占时窗内用 C25 和 C26 送 C01 一次。只用原用户与原机 CPU，首条只取命令帮助，禁用设备、进程转储及字节码缓存。原站不写文件。授权、时窗、无在途和原岗归属在发前外核，C25 的本机独占记录名拟为 mt07_MT07NU118_20261222_A01_LOC_K7_01.txt。建议超时一小时，属待批预算。C01 不验签也不替代撤回检查。断链、空响应、非零退出、疑点或不匹配均保留原记录停报，不补发。仅原口完整正常退出且匹配的汇总可交回。[C01][C21][C22][C25][C26][N01]

## 对象与读法 [C01][C17][C18][C21]
只读 C21 的 out 所指 gpu1_originals_s07。按 C01 第 259–342 行，先取 HEADER.json 原字节和 C18 的 HEAD 投影，对齐作业、种子、权重、派生配置、代码和实测精度标志。再核 LEDGER.jsonl 的原摘要与头内顺序、唯一性、每窗份数，依 C24 的分片命名核清单。仅取清单绑定的 w 下普通分片，逐件一次、同一缓冲核摘要和解包。路径逐级拒跟链接，文件拒多链接。不得读别的现场件、原输入、权重、标签或既有比较文件。[C01][C04][C17][C18][C20][C21][C22][C23][C24][N01]

按 C17 第 131–142 行，单独、自然批首、同批轮转至末是同一原生查询的三种排法。C01 第 223–233 行用旁注中已占槽数和候选数核批长及三份张量摘要一致性，只能确认存档旁注与源码相符。无原输入重建，也不能凭此判定数值差的根因。[C01][C17][N01]

## 只交汇总 [C01][C10][C16][C20]
C01 第 79–199、238–314 行采用原五字段核验、原逐数相等和两档严格超线。沿用 bitwise_equal_actions 字段名，其含义按 C16 第 46 行理解为数值相等。批首批末须逐数相等，首选及保留顺序须一致。三组计数和最大差须与 C20 逐项相符。每个超线查询的所有并列最大帧只在原域内存使用。每档按窗去重，同时计查询数、命中首选与保留的数量，单列首选同分落在六路之外的情形。两档有包含关系，不相加。[C01][C10][C12][C13][C15][C16][C20]

只对原生 S0 给出首选、保留六路及全查询逐帧最大距离观测值（米）和 ADE 变化界（毫米）。不重归一。按 C10 第 18–24 行保留双向常数、逐窗较小常数和质量差系数的各自上界，并计质量不同的窗口。未知参考误差仍乘质量差系数，不能把常数项当完整界。失败只给匹配标志和错项类别，解释器或通信异常可能无有效回执。任何情况下均不外传主键、逐项、路径或轨迹。[C01][C10][C13][C14][N01]

## 模拟及限制 [C02][C06][C09]
C02 为先定范围。C05 和 C08 记录运行前摘要。C06 为本机装配记录。C07 取 C01 同一核验函数喂入合成缓冲，C09 第 4–23 行覆盖并列帧、每件一次、嵌套超线、首选在六外、质量差和故障分类。模拟未接站、未校验实际文件系统、挂载、权限或耗时。原域实查仍待决定，未观察实际超线首选归属或实际概率系数。[C01][C02][C03][C04][C05][C06][C07][C08][C09][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh | 908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PLAN.txt | 578abf3a885c1b08f3b75d62f5e99f5b3c83a133b1357906a1b78d0062eeac54
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\audit.py | 0b9c87e5efbb42f95837d050cd3fce6293e8f6f330156e6a58497fd04d38da98
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\build.py | 099b626bff4223e806c7f9ca8d2421eecd0902d9eed306403891b454f282f9cc
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_BUILD.sha256 | 641b0cb3c82eea43292513c56ba61e78e59f0c8c142490ceaf6239a88415ebeb
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\build01.txt | 2d3252d08e9e8d528d2e659d7fc02feb93eec58bd32ff446d472f4d253c00506
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\simulate.py | eab22c7e39bfb9cff85e0750e3bc7a811203716f619d509831612be5bfcd649b
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\PRE_SIM.sha256 | 98b609e7f8ab5861baa38b1ffcc1beefb8ed883f46e62a532ed9c7f2cc4e0ff4
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\simulate01.txt | de5bf63bc4344e78927e3338716ec3b34f1b41173002912984f85464771898f6
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\K7_S0_PC_r2.md | 0ffb6240b11b814d6d013d225a4326395052706db9a55b5947d71c77aab97ba9
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\CLAIMS_K7_S0_PC_r2.txt | ccf5ba0d8bb0ba306277ab3bcc9170b93450d92286d7c19b021b21d0657b75d7
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\PRE.sha256 | 923a7e566358ee236dd12aa5f7fd5e71c7ffbd6672c30e587bbe044a5164b65e
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\s0_bounds.py | 547568a19bf54bcb8192aaf07c0418acba59ae758a804cfdbc9f1b61c6836f25
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S005.txt | 767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
C22 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE.json | 963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9
C23 | sha | T5\cl1330_keyan10\mt\nuplan07_case\case07.py | 894f4ecff6c050a9ff1b861c11d79e986cbbf74b92302df26f9aef7c06ac9f71
C24 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C26 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
```
