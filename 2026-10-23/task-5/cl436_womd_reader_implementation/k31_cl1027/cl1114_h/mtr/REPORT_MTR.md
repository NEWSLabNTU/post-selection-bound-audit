# CL1114 乙｜MTR WOMD 账本适配与签署范围 [C01]
Tier 1 - 两套输出混用会改变动作收益。合成结果可重做，保留首次证据。[C01][C11][N01]
Action: none

**结论。** 两种装批均通过生产写出段与候选的合成往返。请统筹优先核 M5 原文表，向 MTR 线收 M6 各件。未做正式读取、证书敏感性估计、噪声或曲线分析。[C06][C07][C09][C13][C14][N01]

## 第 0 步与计划

共同检查核了派发回执、正文和绑定声明。对甲段旧附表的资料缺口，现有签署 B 第 8 行与登记摘要一致。附录最后一个实质段落在第 355 行，补入 M4 与 M5。派发提及的证书进度按当时快照使用，本段没有新的现场判断。未发现与乙段理由相反的证据。[C01][C02][C03][C04][C08][C14][C20][C21][N01]

验收计划 PLAN_r2.md 在首次运行前通过。各行判据、反例和脚本摘要见计划，候选 adapter.py 见 C07，检查器 check.py 见 C06，首次输出 records/FIRST.txt 见 C13。输出逐项列源摘要、实测与预期。复核时从 T5 调用下式，用新的末参数保留原目录。[C06][C07][C11][C12][C13][C16]

```text
python -B -X utf8 cl436_womd_reader_implementation/k31_cl1027/cl1114_h/mtr/check.py independent01
```

## 结果与限制

|项目|证据与判定|
|---|---|
|M-1|生产程序06的 main 第81–110行原语法树执行写出，生产输入加载、entry.run_window、editor、散列与序列化照用，源行及两份代码比对见原始输出。上游仅给合成身份、历史和模型返回，未执行训练、GPU、真实NMS、签收和生产启动前检查。两窗各156及3动作。改一个槽、改摘要、交换名单各被对应检查拒绝。[C05][C06][C07][C13]|
|M-2|两套装批两窗均核所有动作。全量原始胜者1切到2，保留集错用会得9且无切换。合成编辑的全量加权ADE约13.85939米，六项原权重误算为0.9921875米；六内最小1米，全量误算为0。分别核过加权坐标与误差，未外推真实幅度。[C02][C06][C13]|
|M-3|正式窗内128加28，另窗3；证书每动作单行。将证书当主账送入读取或计分均拒绝。候选保留装批标志，尚未拟合或重选，不得用证书改正式选择。08模板另有两部合并身份，候选预留校验，合并实例未验。[C02][C06][C07][C13]|
|M-4|M4.tsv 含259至355内实质原文51行。逐删任一行均被检查发现。程序查行号顺序与完整性，算法翻译由人工对照附录，未逐篇复核引入的前身细则。具体敏感性先验界和阶段见待统筹定项。[C02][C06][C08][C13][N01]|
|M-5|records/first/M5.tsv 单列14段行号与完整原文，已逐字回比；重点见266、267、289、355。队列次序留统筹。[C02][C06][C13][C14][N01]|
|M-6|M6.tsv 照E-7六栏列15项，三颗正式目录逐项同清单，四件及检查点摘要逐颗抄录在原始输出。请补一份正式分片字段头，若版本异构则分版；发回字段名、类型和形状即可。清单没有随附本机分片，不判断其他目录存否。证书、顺序、噪声、训练表与使用许可各自列明。[C01][C04][C09][C10][C13][N01]|

## 前提与修复

自记 Codex 本支工具底单 records/scope.jsonl 和扫描输出 records/SCAN.txt 逐行列前提、背景和工具。前提 M-1 至 M-3 为生产写出、构建、编辑及合成输入；M-4 至 M-6 为登记、签字、清单、E-7与脚本验证。原始输出按 SOURCE 补列导入路径及摘要。扫描覆盖34条命令或补丁及三份脚本，关键字无命中。它不追踪第三方库内部系统调用。截止后仅留底单、运行扫描、生成本报告、读回摘要和送文档检查。无服务器命令，未打开真值、封存件及访问日志。无应有文件缺失断言，需收件项以M6为准。[C06][C09][C13][C16][C17][C18][N01]

计划初稿在替代检查处被标记，三行原输出照录于 records/plan_precheck.txt。续证书程序的入口限于检查、续写及核验证书，因此 PLAN_r2 第16行补旁系说明，其余判据和检查器不动。检查器仍抄录初稿哈希，生效计划及其回执另绑定在此。合成运行未返工。[C06][C11][C12][C13][C15][C16][C19]

SUPERSEDED-OK womd_production_s06.py 同目录的 womd_production_s06_nvme_resume.py 续写已开始的证书，本试验用派发 M2 对照所指的原生产写出段从零生成正式和证书。

## 离首颗还有多久

DenseTNT 由甲段并行处理，仍须正式输入绑定、正对照及放行，乙段未量这些等待时长；MTR 还须收全表件、落实噪声次序、接入正式资格与拟合、双账本授权读法和对照，尚无真实分片头及整库吞吐实测，两线首颗日期均不能由本次两窗合成估出。[C01][C08][C09][C10][C13][N01]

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
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\PLAN_r2.md | 45286c7c44f849fbb9d5159a7721d383edc9fc745b8db1810ffdad268d3d290c
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\CLAIMS_PLAN_r2.txt | bed6b5010a3f54fcb2feaf8ffd12bc31d758e698169257b2f748f1e6d5f1d8c9
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\FIRST.txt | 43e42aaa871590e058b27403376a218c9b3c94c15f35fc307732dce7d49ec6ef
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\first\M5.tsv | 7d6fe66b6be15861d7a3de02d8b77555311bdbb5479a6f05967a7c212b159ec5
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\plan_precheck.txt | 5fa1c190baa2c7ec746d66265c75dc48b7d5d8c590948580e31df218345f585b
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\scope.jsonl | d0e54159089cecc058cbac4381f381ccc1dff4f5b10f5d9c3d6923768ccaecfe
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\scan.py | 7dbb408a744e820b5e6a97652b58a5e7305f172aafee6f5ad35986d14eaf3e90
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\records\SCAN.txt | b9a9af0ff5b9b460e7b48612f9c7e7f9efb510230ebfb016ad59b8fb18995ff9
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06_nvme_resume.py | a5448a16160049919013f3f4cd275a5cde37e10443808c9b3b3876525e86c436
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\step0.py | deb3b7caa91db4273fa308c9d64fd52d565c8732f23adcfebbc82b4ad36df498
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\step0.txt | ef4dc70c86c599699dc43ee9ac4b798b076fd7971d89f6a1f4872bdffb408387
N01 | nocode | 判断、局限、边界与后续需求
```
