# MTR nuPlan 开发集 07　原生三种装批的无标签定位结果

Tier 3 - 诊断仅解释已有差异。原全部查询判据仍有效〔[C01][C02][C03]〕。
Action: none
Kind: supplement

**结论。** 原 A01 仍在 K7 停止。原生输入单条与同批两种位置相比，差异超过查因线的 11 个窗各有一条查询，其中 1 条也超过 1 mm。它们全部在首选和六条保留查询之外。批内首末两种位置全字段数值相等，同一批窗只计一次。两种运行的首选和保留顺序相同，全部 2915 个窗的首选均在保留六路内〔[C01][C02][C07][C08][C11]–[C14]〕。

| 原生查询范围 | 单帧最大欧氏差，mm | 同一路平均位移误差的变化上界，mm |
|---|---:|---:|
| 首选 | 0.03053247564999031000 [C15] | 0.006809628212067764 [C16] |
| 保留六路 | 0.06628040278332718000 [C17] | 0.03131933626718819 [C18] |
| 全部查询 | 5.83565667503709000 [C19] | 3.004276507241836 [C20] |

查因线为 0.1 mm，原全查询最大差限为 1 mm〔[N01][C01][C02]〕。仅保留六路的单帧上界也已由原比较的最大坐标差独立约束。本件报告的是同查询直接量出的峰值，平均位移列是与任意同一目标比较的上界。没有读取目标，不能据此报告实测评分差、编辑后赢家或下游收益。批内位置相同的结果也不足以定位具体算子〔[C01][C02][C06]–[C08][C11]–[C14]〕。

**概率加权。** 2912 窗的原始概率和在两次计算中不相等。沿用全部 64 路原概率。以 b 表示该窗单条首选轨迹，d(b,y) 为它到实际目标的平均位移误差，单位 mm。对每窗先取两个方向常数项的较小者，再分别跨窗取常数与质量差的最大值，得到下式。两项峰值不必同窗。〔[C07][C08][C12]–[C14]〕

加权平均位移误差的绝对变化 ≤ 0.009600279386542844 mm ＋ 0.00000023747962945089296 × d(b,y)〔[C21][C22][C08][C12]〕。

第一项控制坐标变化与围绕 b 的权重再分配。各窗 d(b,y) 未知，故不能只报第一项作完整上界，也不改动概率归一方式〔[C08][C12]–[C14]〕。

**权限与证据。** 旧请求在创建进程前遭自动审批拒绝，缺少对本次读取私有输出的本人直接授权。原岗取得本人原答后，按 MT07NU118_20261222_A01_LOC_K7_02 一次使用原 S004 的无标签输出。双岗核验、原回执、三组原比较和本地复核一致。本件不恢复 A01，不启动任何新作业〔[C03]–[C14]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md | 4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5
C02 | sha | T5\cl_mainline_operations_20261222\MTR07_K7_OBSERVED_20261222_r3.md | f1382317a88a9b1e8102e720e914e282d7bb2a3146b4266a9c550b88fdade5f5
C03 | sha | T5\cl_mainline_operations_20261222\MTR07_LOC_K7_02.md | 0b330b280db1cc9e42d86eef93d087af6b7548143dc8f6318f29f7fd0dfa00b8
C04 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MTR07_LOC_K7_02.txt | 72be0a3ab653c67688043f576dc656d42017895c6b30d7e0955d4aa307b58ccb
C05 | sha | T5\cl_mainline_operations_20261222\OWNER_K7_S004_20261222.json | 97e5b5444974834c58de4d210b3a65f0346a2da06ba82215ebac39b4cc02f2f5
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh | 908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\audit.py | 0b9c87e5efbb42f95837d050cd3fce6293e8f6f330156e6a58497fd04d38da98
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\s0_bounds.py | 547568a19bf54bcb8192aaf07c0418acba59ae758a804cfdbc9f1b61c6836f25
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\pre_loc02.txt | 62b717f517a3960fdc86eef4d5ff87524d1d55beab0c66d7cdab2206c7e8d94e
C10 | sha | T5\cl1330_keyan10\mt\loc_k7_review01\records\check_loc02.txt | f2e4ae19dff650f2165ada8f4364bcd9577fd2b5bb2004762f6f377698c0f4ea
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_LOC_K7_02.txt | 930431b0a7c882faaf05e9209f12344f1f4b421dffbc1e8b1bb97f3036d116b4
C13 | sha | T5\cl_mainline_operations_20261222\audit_loc_k7_02.py | 3590f36c0a013438376a0c484b95b9d929d3c44e1965a2fb7234ac1933cb5536
C14 | sha | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 6078e64ad7a55ef4598edb8b3f109a64c29a3d271058c908fca3c81cad9d367a
C15 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 4 | top point_peak_mm (\d+\.\d+) | 0.03053247564999031000 | exact | single
C16 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 5 | top ADE_bound_mm (\d+\.\d+) | 0.006809628212067764 | exact | single
C17 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 6 | six point_peak_mm (\d+\.\d+) | 0.06628040278332718000 | exact | single
C18 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 7 | six ADE_bound_mm (\d+\.\d+) | 0.03131933626718819 | exact | single
C19 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 8 | all point_peak_mm (\d+\.\d+) | 5.83565667503709000 | exact | single
C20 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 9 | all ADE_bound_mm (\d+\.\d+) | 3.004276507241836 | exact | single
C21 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 10 | A_mm (\d+\.\d+) | 0.009600279386542844 | exact | single
C22 | value | T5\cl_mainline_operations_20261222\records\audit_loc_k7_02.txt | 11 | B (\d+\.\d+) | 0.00000023747962945089296 | exact | single
N01 | nonvalue | 0.1 | 原查因线，见原单和定位程序
```
