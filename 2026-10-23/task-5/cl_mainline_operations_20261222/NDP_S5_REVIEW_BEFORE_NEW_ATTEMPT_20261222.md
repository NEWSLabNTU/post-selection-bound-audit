# NDPNet S5 正控　重新安排前的工程评估

Tier 3 - 只评估已停止的 E9-S5-125705-a01-r3。现有授权只覆盖原号一次，失败后不得重试。本页只作本机分析，不构成执行许可，未接触研究输入或数值。规范版本见 [C18]〔[C01]–[C06][C19]–[C23][C31]〕。
Action: none
Kind: supplement

## 建议

保留失败原件，保持原号停止，不把进程内曾经越过的组记为已交付。若决定再做，应另用新号完整执行同一 107 组无标签正控。冻结原有 125705 随机流、三颗双视图、动作与拟合、组和桶的先后、独立复核与原阈值。不得按先前进度跳过组、挑选种子或拿开发结果补组。需要先解决下面的工程风险，实际执行另批。T1 范围不变〔[C01][C04][C19] 124–140 [C20]–[C25][C28]〕。

## 调度器的两个时间差

1. **采样后写入。** 原程序先给样本记时，再写入并同步文件。在实际采样之后模拟同步超过 10 秒，第一次时效检查抛出 ValueError。在第一次检查后才越过时限，第二次也会抛出同类错误。模拟读写忙但样本新鲜时则等待。两种情况应分开记录，不能把这项测试当成原机根因诊断〔[C07][C08][C24] 69–85、137–143、162–171 [C26] 239–269 [C27] 60–67〕。
2. **放行前登记。** 从原函数中单独取出 check_start，以合成的第二路只模拟等待、时钟与登记。四例中，读写忙不会登记，读写正常时若写入登记本身耗时 10000000001 ns，原程序仍会调用 open。此项只说明登记动作可能令原本有效的样本过期，未证明原机有这种耗时，更不证明实际开过未批输入。首组后的决定也有先保存再发出信号的次序，未用本测试推断该处的实际运行〔[C09][C10][C24] 135–171、172–200 [C25] 67–99〕。

**后续候选应保持的行为。** 对过期但来源、时钟与身份无异常的样本，不得据此放行。只允许在原时限内等待新采样。已写入登记的号仍算已使用，不能按未占号再发。首次 open、组间放行和首组后决定实际传出之前要复核时效。若决定与正式证据无法一致，安全停下。时间倒退、身份不符、数据不符等错误继续停止。不得用宽泛捕获 ValueError 来继续运算。只记录首先观测到的错误类别、代码位置、阶段和时差，保留并发错误可能性，分记各路回收时间。不得记录窗口、输入、预测、参数和异常消息全文。以上为工程建议，并非新版本已通过验收〔[C01][C04][C07]–[C10][C24]–[C30]〕。

## 工期估算

原任务外层经历约 19.26 小时。按原首组与装配的真实时长、原放大系数及尾段预留计算一次完整新任务。先按实际原决策复核单路预测，再以独立排队算式核三种并发。假定首组后并发稳定，不计额外拥塞及等待。仅用于比较方案〔[C05][C06][C11][C12][C19] 132–134 [C20]–[C24][C31]〕。

|首组后并行路数|完整一次预计墙钟小时|原预测式的预计子进程核时|
|---|---:|---:|
|1|263.76|263.76〔[C11][C12]〕|
|2|141.01|263.76〔[C11][C12]〕|
|3|102.17|263.76〔[C11][C12]〕|

若仅用于规划，前一次从头到尾均按三路扣算约 57.79 核时，原 576 核时减去该估量约为 518.21 核时。实际消耗未知，估量不授予任何剩余额度。没有新的现场容量和可用并发证明。实际能否复用原预算需另核，旧票不可复用〔[C05][C06][C11][C12][C19]–[C24]〕。

**复核记录。** 初版估时工具只提取了排序和估时函数，漏掉其依赖的 need，调用首个算例时即停止。已单独保留初次输出、原文定位和改动记录。第二版仅绑定该原函数，按同一份已存行政记录核算。原计划、程序、阈值和执行端未改变〔[C11]–[C17][C24][C29]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MEETING_EIGHT_UPDATE_S5_STOP_20261222.txt | 6218ae5a8859ba18a363da8330fe9140a26e16c879c0cfa82017b699c5203340
C03 | sha | T5\cl_mainline_operations_20261222\ndp_s5_admin_stop01.py | 528960aceb39e9f3f421bee10173f158037483b1ac566765b6cdadea89df4106
C04 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_admin_stop01.txt | 5274023b9669e158da6cff1acb8793491734d3da476a42fecee9a50cc2cd465b
C05 | sha | T5\cl_mainline_operations_20261222\ndp_s5_origin01.py | d86b7bc0e94bd4ac6a5218914cf9aeb0735d5336ab7598653beba011ca6f73b3
C06 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_origin01.txt | b564a00af85d63852dfb0cd402403b17082bceee16012e9a8a2b0d8795316f3f
C07 | sha | T5\cl_mainline_operations_20261222\ndp_s5_clock_probe01.py | 127a2b7ce09cbace7bd3e9b051004223aad46e81a9de55a25ef07c3d220e782f
C08 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_clock_probe01.txt | d2658fa633088605bbcc38dfddad543bdcd122c272413df2c84d8285c77a40db
C09 | sha | T5\cl_mainline_operations_20261222\ndp_s5_postcheck_delay01.py | aa6dc961ff592c027cf0928585f47d8ccd468932aa4ec38aea346f5ca1495d73
C10 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_postcheck_delay01.txt | bf474f83c8a096f2f2ef53bc860d78cb3a4e116733a96c5e64ea82199298ef04
C11 | sha | T5\cl_mainline_operations_20261222\ndp_s5_cost_model02.py | 7c2e2a52226476033d9f845810bf767c9ed2f3a4c3e197aa2e6140c5f73993f3
C12 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_cost_model02.txt | 96764cfccdbf574c0112566783aa43335fc4c6607fea1edd237ec6492e37084b
C13 | sha | T5\cl_mainline_operations_20261222\ndp_s5_cost_model01.py | 81d54c296b6d3b27f20556206bf86f4c6a8e9a60ed245ed7d2cef9554806fc2a
C14 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_cost_model01.txt | bfa632e6e1d11dd268930e24784d66c9a05aa7f199e5d25ecc3200f8571f7d2a
C15 | sha | T5\cl_mainline_operations_20261222\ndp_s5_cost_scope01.py | 05ba23f7c7f47f8bb08cd8bbf350795ca2bcf310d623728ca17a2446a4c6e0df
C16 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_cost_scope01.txt | 6ef1d54bc1e32e8532386b3af87be196e585c64e0cab0f3097b3e0e7f86cd672
C17 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_cost_model02.diff | da085be9e15364a84e3220c35d0afd32b4c2f766fab60d2542ddeb1d6e40bf00
C18 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C19 | sha | T5\cl1330_keyan10\ndp\START_S5.md | feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3
C20 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_EXECUTE.txt | d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b
C21 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_STAGED.txt | 1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b
C22 | sha | T5\cl1330_keyan10\ndp\s5_staged\E9-S5-125705-a01-r3\grant.json | c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819
C23 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\FILES.json | b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604
C24 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\parent.py | 1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9
C25 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\lane.py | 8233c5f12419e99cc61910d28a7bc43e42f3d812c88a194f12ec6661b4dc60c3
C26 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_resources.py | d2f3950250a3ba5896dc42a17553b5af52163f02986f143c4eae61d12022367b
C27 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\admission.py | f396686acedeace6aeab85945385b4609e67dd3457d541a4c1132ae8ba7a4038
C28 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_entry.py | 49759465dd84893996c6fff62bd18cbf3928ed90bd8c2438d4443fba2d485489
C29 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\first_bucket.py | 883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\site_final_pc\receive_241\remote.py | 6dbbba0676c5c1e4a7248581db1432ad2df7c43e1ff9e412d72919ba848de083
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\stdout.txt | 8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c
```
