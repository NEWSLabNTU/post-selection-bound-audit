# CL1114 乙 MTR 合成适配验收计划 [C01]
Tier 1 - 错判会把错误输出口径带进后续读取。仅在本机合成，保留首次输出。[C01][N01]
Action: none

派发第 2 节及签署 B 管辖。下表各行均用本目录 check.py，完整路径和 SHA 见 C06，候选见 C07，表件见 C08、C09。[C01][C02][C03][C06][C07][C08][C09]

|项|正例与依据|单一变化的反例|
|---|---|---|
|M-1|用生产06写出段及原编辑器写两窗。31名非目标加4候选得156行，另窗2名无候选得3行。按原序、身份和摘要读回。[C01][C05][C06]|分别改一个o_slot、一行分片摘要、一份名单的两窗顺序，各被相应守卫拒绝。[C06]|
|M-2|按附录263、293及§3.1。合成横坐标为原ID减10，目标零，1或2与9同最高且在六外，认1切2。原概率含可表示的舍入余量，全量加权损失与坐标分开用标量和核对；六内9和11同误差取9，最小误差1。[C02][C06]|交换查询与保留两套视图，维数拒绝；分别改用另一集合算胜者、切换、加权和最小误差，各应异于基准。[C06]|
|M-3|附录266、267。正式分组128加28和3，证书均单行并标敏感性。[C02][C06]|把证书身份送主入口及主计分各拒绝。[C06]|
|M-4|从259至355去标题、表头、分隔及空行，按序逐条比原文行号及四格齐备；含来源映射。[C02][C06][C08]|逐次删一行，无一通过。[C06]|
|M-5|单表摘录261、266、267、269、283、289、305、309、310、312、343、345、353、355整行，回读逐字同源。[C02][C06]|派发未列反例。[C01]|
|M-6|照E-7六栏清点分类并逐颗核主机和目录；不推定在线。[C04][C06][C09][C10]|派发未列反例。[C01]|

SUPERSEDED-OK womd_production_s06.py 同目录的 womd_production_s06_nvme_resume.py 续写已开始的证书，本试验用派发 M2 对照所指的原生产写出段从零生成正式和证书。

```claims
C01 | sha | T5\cl1114_dispatch_reader_stage_h_main_read_rest_and_mtr\DISPATCH_CL1114_READER_STAGE_H_MAIN_READ_REST_AND_MTR.md | 77f5344c9f938e386d2a2ea9dc39f5229ab8eb5a88682289a7d43a2ff7593845
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C03 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\check.py | 9f4eced096ed0f2f99afce9b23d5ac1afd3c8c21444009ba92cac4d3d506bd51
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M4.tsv | 643e4278eddbb443123812a704c61b3cbb30077ed7c5aefb466c531b339461b5
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\M6.tsv | 6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
N01 | nocode | 本轮边界和合成设计
```
