# NDPNet 本地纯合成验证：固定自车的一换一动作与评分
Tier 1 - 错把操作或评分等价会影响第三模型选择，用独立构造的身份和手算轨迹复核。[C01][C03][C07]
Action: run commit_gate.py

给原会话 01a210e2-8b7a-7592-a229-253d1e4aed62。CL635 active / v4。只批准本机 CPU、纯合成、单一小场景的适配验证和报告门禁。开始前记录输入、版本、运行命令、验收计划与脚本 SHA；自行实现适配，预期从注册原文和独立手算得到，不能从被测函数生成预期。产物只写 T5/ndpnet_local_synthetic_one_swap/ 新目录，新修订不覆盖旧件。零 SSH、网络、GPU、付费、训练、权重下载或反序列化、真实场景或留出读取；不得触及正式访问日志。不得调用 C04 的正式程序入口，它只作为计分代码文本证据。[C01][C03][C04][C07][C08][C09]

## 科学依据与第一步
核验前只读消息所列四件。核验后只读 C01–C09 和本会话已点名的 NDPNet 公开源码本地副本（从原会话已知确切路径进入，记版本/摘要）；本次不扫项目、下载目录、会话库或数据目录，列名也受约束。没有本地源码/依赖时，在授权输出目录完成合成数据、适配契约及独立评分的可行部分，标注真实 NDPNet 入口未测；禁止用替身通过声称模型通过。区分真实源码入口、适配器、桩输出三种证据。run 前检查入口只接受内存合成数据，若必需加载外部资料则停该层。新写脚本只在本地对合成样本执行。[C06][C07][C08]

统筹已精读[研究日志](https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit)中 CL131、CL137 与 CL176：压紧后末槽换入是既定动作；既往骨干上两种写法的数值接近仅作稳健性证据。删除与补入的拆解依路径。[假设台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit)区分换入侧相对效应与正向收益。上述为统筹溯源，执行方无需访问云文档。WOMD 冻结登记第 4 节第 3 项、顺序对照及 C03 行 009–016、029、051–053决定本次操作。C06 的集合差条件须加有序序列，取代 C07 删除即足以进入锁定讨论的说法。[C01][C02][C03][C06][C07]

## 同一场景的正例、反例与对照
1. 构造有顺序且可逐一辨认的 14 个占用非自车槽，另有至少两个不同合法外部候选 b、c。选中间槽 a，指定非默认首候选 b，使 c 成为可能误回填的干扰项。自车不在默认 tracks_to_predict 中；给自车非零平移与航向。S0 的原始 14 个、候选顺序和各自轨迹/有效掩码预先固化，槽位号与轨迹 ID 分开记录。[C01][C02][C03][C07]
2. 替换：删除指定 a，余下 13 个依原相对顺序压紧，在最后占用槽追加 b；精确有序数组、双向 ID 差、历史与掩码均要核。删除对照：只去 a，余 13 个压紧，若固定容量则尾槽为空且不参与；禁止自动取 c。顺序对照：去 a、压紧、把同一个 a 放最后，集合相同而顺序改变。对图实现，从送入模型前的节点、有效掩码和 ID 到张量索引作证；允许按输入重算边，核不在输入的外部节点不参与消息传递。不要要求动作后预测相等。[C01][C02][C03][C06]
3. 反例最少覆盖两类独立错误：指定 b 却换入 c（人数、删除对象都正确仍应拒绝）；正确 b 写在 a 原槽（集合正确仍应拒绝）。删除对照若自动补位也应被拒绝。失败必须由被违反的验收断言捕获。区分预置负例和执行错误，后者依 v4 留原回执。[C01][C02][C06][C08]

## 同一自车、信息与计分
每臂按同一原始 SDC 身份取预测，保留自车和其余对象的相同原始历史帧、地图/信号、锚点、坐标变换、预测模式规则与评分真值；对象重新编号后仍须取对 SDC。锁定模型实际可见历史到物理时刻，明列 NDPNet 11 步历史/80 步未来与本项目时窗的对应；截历史或时间网格不等价的地方列差，不能冒充已证跨模型相同信息。WOMD 项目锚帧 20，以相同合成自车未来帧 21–50 全部有效为评分窗。每臂各自用概率最高模式，平局按存储顺序，逐帧二维欧氏距离平均，换算 mm。J(S0)−J(编辑) 是有符号配对增益；保留负数，仅对已定义的事后上界 H 含弃权取零。本小验证不估计真实 H 或效应。用独立手算输入核对旋转/平移、时间点、符号与单位；使至少一组动作最高概率模式改变，可区分错用 native 模式或 minADE。交代如何避免默认导出筛模态、NMS 或降采样改变口径。替身模式若为手工构造，明标“评分器验证”。[C01][C03][C04][C05][C07]

## 交件与边界
交付报告、冻结计划与 SHA、可复现的本地命令、合成夹具及检查脚本、正反例原始输出和清单。逐项列期望/实见、有序对象列表、SDC 行、时窗与手算值、PASS/FAIL/UNKNOWN；图/模型层若缺前提写具体缺项。文末列科学结论边界、实际读取路径和未读项，按 C09 为报告出具相邻 CLAIMS，回传报告路径、SHA 与回执。不扩展为模型性能测试、真实权重验证或第三模型锁定。已有独立材料能完成即交，技术缺件无需等待服务器。[C01][C03][C07][C08][C09]

```claims
C01 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C02 | sha | cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
C03 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C04 | sha | cl197_womd_probe_stage1/score_and_analyze.py | 6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589
C05 | sha | cl436_results_table_design/WOMD_METHODS_AND_TABLE_LEGENDS.md | e7973ef67892c8dcd17b8bbdaf11d48fcb4fa24079e6d8d2289542ecce02624e
C06 | sha | RULING_THIRD_MODEL_ONE_SWAP_SCOPE.md | 10b04029d6a71eea4333dc4d50b64f66bd75dd1981dfcbe7ac73cb89bdb81763
C07 | sha | THIRD_MODEL_CANDIDATE_REVIEW_20261125_r2.md | 22444d3adad48c5c13ce7adcdd4050ec5a3f868472aeaacbe8c8af62f4fa4a39
C08 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C09 | exec | cl637_reviewer_tools_v4/commit_gate.py | 0a15c9ddda3055962f1b7ccd6771c8f0f96061fa189d3b576ec188ebd8c2b0b6
```
