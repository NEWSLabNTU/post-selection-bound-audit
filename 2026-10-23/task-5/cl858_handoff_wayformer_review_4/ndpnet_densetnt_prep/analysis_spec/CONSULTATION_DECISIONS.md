# 双模型问询裁定与后续研究机会

Tier 1 - 科学主张的适用范围可以在评估前据原登记复核。
Action: none

本记录支持两种 WOMD 预测器的分析派发。先前的独立判断保存在 PRIOR.md。两家 API 收到相同的 COMMON_PACKET.md，输入摘要 d4d707b82ab2f10918d17c7f4bfee66e3762e1fb0fd6ced2b1851d018c305de3，6,509 字节。包内给了问题、设计、已有证据和原登记定义，未附我的主张、另一方回答、未来真值或新模型的表现。两次有效调用均允许 64,000 输出 token；Fable 返回 end_turn，Astra 返回 completed。输入全文均进入请求。Astra 第一次使用进程旧密钥，服务端拒绝鉴权，随后使用本机用户级密钥取得原答。两个回答在各自模型名的 Markdown 中，原始 JSON 和调用状态同目录。[C20][C21][C22][C24][C25][C26]

## 决定依据

台账的 H4 问事后可挑出的收益能兑现多少；H1 问多次前向能否改善决策所用的误差预测；H10 问一个已有方向先验可以怎样执行。研究日志说明采用这两个模型是检验既有现象是否延伸到 UniTraj 以外的两套预测器。主问题是相同物理干预在这些已训练实例上能否呈现相同的规律。比较系数、信心校准或哪家架构更好均超出这项识别能力。CL699 已决定后续模型带第二轮、噪声对照和机制分析；校准参照不能充当策略管线的灵敏度阳性对照。原文索引及版本见 SCIENTIFIC_SOURCES.md。

| 争点 | 双方给的判断 | 核算与决定 |
|---|---|---|
| 六个分数能否按概率使用 [C04][C10][C11][C12][C22][C24] | Fable 倾向保留依训练损失选择的 NDP 映射、Dense 的保留项条件权重，另跑排序口径。Astra 主张 NDP 的 sigmoid 按和归一、Dense 的保留 log 分数用 softmax，并保留去分数版本。 [C04][C10][C11][C12][C22][C24] | NDP 的中心分类对一热赢家做逐项分类，导出 sigmoid；Dense 的 log-softmax 定义在全候选集，NMS 留下若干点。用演练 S0 独立算得 NDP 六值之和 2.438729；Dense 六个 exp 值之和 0.002544。它们不能直接进入旧的单位和概率读数。即使不同动作的 Top-1 全相同，特征的非线性变换也会改变岭回归、门槛和选择。 [C04][C10][C11][C12][C22][C24] |
| 主分析用哪些列 [C05][C06][C08][C22][C24] | 两家均认可去掉分数是另一套规则；Astra 将 F0 说成 18 列，Fable 的表把 N6 和速度校准合并。 [C05][C06][C08][C22][C24] | CL279 与真正的 s0_summary 组成 18+3+15=36 列。N6 通过残差岭回归依赖 F0。选择 29 列为两新模型的主版本，保留方向、时域轨迹和菜单；同一先验特征分别给 N6 与 S。保留一个 36 列的权重类比版本，仅并列 W4、W2。这一对比辨别跨模型结论是否依赖让先验读取六个相对权重。它不识别校准质量。原登记的字面 F0 和概率终点单列适用性。 [C05][C06][C08][C22][C24] |
| 真实收益、上界与零 [C04][C14][C22][C24] | 两方都区分原生六模态、真实换人菜单和可执行策略。Fable 称 H 必为正、31 槽 H 必较大；Astra 指出菜单和基准都变了。 [C04][C14][C22][C24] | 当全部替换劣于 S0 时 H=0。同一固定 S0、嵌套菜单才有最大值单调性；K14 与 K31 不是这种嵌套对比。选择经校准的动作还可能超出原始菜单，原始 H 不能约束其 W1。 [C04][C14][C22][C24] |
| W2 能推论什么 [C02][C08][C22][C24] | 两方都关注方向信息与动作库的区别。Fable 认为 W2 预期非正并建议依 W4 通过才解读 W2；Astra 将 W2 限于策略组合，给出 W1=W4+W2。 [C02][C08][C22][C24] | N6 是受限步长和方向，S 在离散菜单上搜索，两个可选预测集合互不包含，W2 没有定号。严格相同人群、单位、基线时 W1 的恒等式适用于点估计，区间端点不可相加。采用原先各终点各自判读；选项轨迹是 S 的在线输入，额外前向没有进入残差先验。 [C02][C08][C22][C24] |
| 资格、并列、复现 [C01][C02][C19][C22][C24] | Fable 建议异常动作剔除、S0 参与 S 的并列、随机换折、改区间；Astra 强调场景配对与原规则。 [C01][C02][C19][C22][C24] | H 的菜单包含 S0；S 对替换项取首个最大，再用严格门槛决定，动作排序用物理登记序。5,858 是输入数；合法读真值以后才按 raw21–50 全有效定评分数。某动作坏掉不能按结果删掉。固定折与边际 95% W 带保留。两颗在范围内，另一个历史模板的第三颗不能当作失败种子。 [C01][C02][C19][C22][C24] |
| 什么是新证据 [C02][C03][C22][C24] | 两方都提出同槽换入与同槽移尾的配对。Fable 把跨种子转移作为潜在噪声对照；Astra 区分这两者。 [C02][C03][C22][C24] | 删后前缀完全一致，R−O 确实能从现有账本分开换入末位身份与相同成员的呈现顺序。两个种子二次选择相似，支持的是复现性；它不是同权重重复前向。供体残差、同输入重测、登记扰动、真实换序各有用途。安慰剂能产生高 H 不足以判定全部真实信号为噪声。 [C02][C03][C22][C24] |

## 新方向与采用时点

| 方向 | 能区分的解释、证据和工作量 | 安排 |
|---|---|---|
| 同槽位的替换、移尾、删除 [C04][C22][C24] | 对同一 (w,i,j) 做 J0−JR=(J0−JO)+(JO−JR)；亦有 JO−JR=(JD−JR)−(JD−JO)。固定选中的动作、配对后再汇总，避免各臂先取最大。没有额外模型前向。 [C04][C22][C24] | 本轮写入描述量。分别给原生榜首预测，不把末位差解释为现实交通的因果效应。 [C04][C22][C24] |
| 额外前向究竟提供信息还是执行空间 [C09][C16][C22][C24] | 用同一个 N6 执行器对相同历史/几何先验与额外的真实替换位移摘要作嵌套折比较。固定场景、菜单、预算、模型族及调参程序。能检验 H1；若两种先验还使用同一组冻结输出执行器，可另看信息与执行相互作用。 [C09][C16][C22][C24] | 本轮保留一个有名称、有信息预算的 H1 候选设计。优先复用既有 CL248 全时域均值/离散度，实施须另定。W2 不能代替这一比较。 [C09][C16][C22][C24] |
| 六模态换首位还是路径集合本身改变 [C13][C22][C24] | 相同原生下标在两次前向未必指同条路径。在相同动作上，用 30 步轨迹距离作集合匹配，观察 Top-1 大位移是否伴随整组都移位。它可区分两种模型响应。只看原生下标翻转无法区分。 [C13][C22][C24] | 保留为机制研究方向；当正文希望把响应归因于模态切换时，先定匹配代价、并列及分析总体，再做。无需新训练。 [C13][C22][C24] |
| 菜单几何和跨种子迁移 [C01][C02][C04][C24] | 按原注册的 D/U1/U32/Uall 看搜索规模。区分固定动作跨种子迁移与各自取最大；已注册的跨种子与安慰剂覆盖一部分。新的预算匹配、同一先验上的真实/供体执行对照能进一步定位机制。 [C01][C02][C04][C24] | 先复用既有项。只有论文需比较 K 的因果作用才考虑匹配基准名单和训练；仅抽掉若干替换无法恢复原 K14 的 S0。 [C01][C02][C04][C24] |
| 数值信心、NMS 与成本 [C06][C11][C22][C24] | 权重依赖的 W 对照直接回答置信表示会不会改变策略解释。格点吸引域质量、概率校准或 NMS 填充的成因则分别需要格点、预定事件或候选 ID。搜索一个完整菜单需 nL 个额外前向，离线账本的可用性不代表部署成本为零。 [C06][C11][C22][C24] | 保留成本与必要的数据依赖。仅当结论明确需要概率质量或模态生成机制时再考虑扩充账本。结果分歧首先报告分歧，不增设映射寻找有利结果。 [C06][C11][C22][C24] |

## 交付边界

所有新口径均以新两模型的**待签分析适配**标识。先生成文档，不读评估标签、生成预测或更改训练。后续真值时点、第三颗种子的适用条款和各模型训练侧校准表应在正式评估授权时核实。历史指标、阈值、预测和登记时间保持本来的适用范围。

```claims
C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C05 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C06 | sha | T5\cl248_forward_information\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C09 | sha | T5\cl248_forward_information\code\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\SCIENTIFIC_SOURCES.md | 31d08f7a11d93f4407e47beebc561df91c484c97f7f1c725da5b4b8fca3fa533
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\COMMON_PACKET.md | d4d707b82ab2f10918d17c7f4bfee66e3762e1fb0fd6ced2b1851d018c305de3
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\PRIOR.md | 76da3480ab0accc9825a4149164fd707c302bda67988d13de7ddb16c2288956e
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
C23 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
C25 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.user.receipt.json | 450753dbd2316fe7cd1393bd754dcf9a878c6a5feaca7f4c1fa9dd9e4c875be9
C26 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.receipt.json | 9a62cf8bafac3fbf2b8866c9449775b77eeb063e5e58eae3f7edcd51eee1f839
C27 | sha | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C28 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
N01 | nocode | Independent design judgement and candidate future questions.
```
