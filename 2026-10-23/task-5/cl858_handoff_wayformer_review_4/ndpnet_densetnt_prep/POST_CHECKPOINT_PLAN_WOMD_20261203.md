# NDPNet 与 DenseTNT 的 WOMD 训练后工作计划

Tier 1 - 误解比较对象会使数日的前向计算回答另一个问题。按研究记录与实际推理接口确定可复用的输入、逐种子产物和结果读法。
Action: none

## 论文需要的证据

在同一个已训练模型、同一颗种子、同一自车和同一决策时刻，改变模型看到的邻居名单，模型自己排第一的轨迹会怎样变化？知道真实未来以后，在一组动作里挑选能得到多大收益？如果动作由决策时可见的信息选定，还能兑现多少？前者是可供选择的空间，后者才是策略收益。比较的基本单位是同一窗口内的两次预测。物理道路、车辆运动和评估真值都保持相同。[C01][C02][C04]

| 台账中的假设 | 应该比较的证据 | 结果的解释范围 |
|---|---|---|
| H4，事后空间能否代表可兑现价值 | 事后最佳且允许保留原名单的收益，与预定规则的兑现收益并列，再读已登记的噪声搜索与重测参照。 | 大量候选本身可产生较高的事后最大值。若收益空间大而兑现小，可写这套选择规则在这些窗口兑现有限。若噪声也产生相近空间，要写出这一点。既有安慰剂结果来自 AutoBot 的 nuPlan 开发集。[C01][C03][C13][C14] |
| H1，额外前向是否提供可用的增量信息 | 对照规则使用一次原名单前向的信息与加入额外前向信息时的表现，沿用适用的登记构造。 | 一次换人后输出变化，只说明模型响应于输入。要主张额外信息有用，需要相应的信息对照；无分辨率时保留不确定性。[C01][C04] |
| H10，换人作为执行动作是否另有价值 | 固定决策信息，比较直接作一次前向修正，与从模型实际能给出的换人轨迹中选择。WOMD 既有参照 W4 为 N6 − C-eval，W2 为 S(F0) − N6。 | 前者量化一次前向规则相对校准的增量，后者量化已有一次前向规则后再使用选择执行器的增量。W2 单独不能证明 H1。W1 为 S(F0) − C-eval，W3 为 C-train − S0，角色沿用来源。[C01][C13][C14] |

NDPNet 用原生异构图及多模态打分；DenseTNT 用 M2I 的 WOMD 纯向量实现，对候选终点打分并解码轨迹。两者都从本研究的数据自训。它们有针对性地检验“现象来自 UniTraj 预测模型实现”这一竞争解释。共同的物理窗口、名单规则和评分方法仍可能贡献共同效应。新两线的训练中心相同，与原三模型的训练人群有差别；架构、表征和目标函数也同时改变。发现一致、相反或不确定的结果都逐模型、逐种子列出。结论限于所测 WOMD 窗口与已完成的训练实例。[C01][C02][C04][C15]

## 现在能定下来的输入和输出

1. **窗口从哪里来。** CL250 转换器列出 20 个 validation 分片，历史源路径为 241 的 `/mnt/evo/thsxw/womd_eval/raw/validation`。用既有窗口索引关联原始 Scenario、SDC 物理 ID 和 raw20，复用相同历史与地图。CL667 的 5,858 个保留窗口中，K=31 时有 3,247 个窗口有槽外候选，其余 2,611 个仍保留在全窗口分母。两新模型的 387,903 个 raw80 有效中心属于训练；评估资格沿用登记的自车窗口。CL722 的 MTR 产物可佐证窗口身份，但已截成 32 个对象与固定地图张量，缺少完整槽外对象池和两种原生输入。本次核对了来源与索引，评估原片在计划执行机器上的当前落点尚未实查。[C04][C05][C06][C18]
2. **做哪些前向。** 每窗先做原名单 S0，自车固定，最多 31 个邻居。删除明确的槽内物理 ID 后保留其他对象的次序；替换明确的槽内与槽外 ID；换序复用 CL250 对每个被选槽位移至末位的动作，其余成员相对次序保持。换序单列作参照，事后菜单按各登记项定义。每个动作留下有序名单或可回溯到名单的动作键，同一个窗口的模型、时刻、地图和坐标原点一致。原名单的六条轨迹也要保留，一次前向规则需要这些模态。[C02][C04][C05][C07][C14]
3. **共同的预测账本。** 每行能定位模型、种子、末轮检查点摘要、窗口、中心、动作和物理对象，恢复六条原生轨迹、对应分数与 Top-1。两模型训练预测 60 帧，论文主评分取 raw21–50 的 30 个位置、以米计。各动作按该动作输出的原生排序选第一条；收益为原名单 ADE 减动作 ADE。按窗口与本模型对应的 S0 配对。保留登记分析需要的六模态和历史特征；凡需概率质量的旧特征，先对照该特征与原生分数的定义。截取六个目标后的分数强行归一会改变 DenseTNT 打分语义。[C02][C04][C07][C08][C10][C11][C14]

| 模型 | 最终权重 | 已有推理入口和还需接的一步 |
|---|---|---|
| NDPNet | 每颗种子的 `epoch32.ckpt`，取 Lightning 的模型状态；滚动恢复文件不参与选择。 | 沿用 `build_model`、`target_graph(record, sdc, roster, training=False)` 与 `center_prediction`。后者按中心读取六条 refined 轨迹及打分，产出前 30 帧 Top-1。将中心坐标下的预测按同一 raw20 位姿对到评分坐标。上游 `native_scene` 是训练构建器，会经特征提取接触完整场景；正式评估应从该窗口已有的历史和原生地图构图。[C04][C08][C09] |
| DenseTNT | 每颗种子的 `last.pt`，终态 epoch 30，取 `model` 字段。 | 复用 `vector_input(scene, roster, 20, 60, args, False)`，同时设原生 `do_train=False, do_eval=True` 并进入模型评估模式。已有真实训练场景单样本前向可复用。建议每个名单单独前向，消除同批样本的补齐影响。原生 Waymo 解码已逆变换回世界坐标，按同一世界系评分或统一转成登记的自车系一次。保留目标抑制后的分数和顺序。[C04][C10][C11][C12][C16] |

## 每颗 checkpoint 到手后的顺序

| 时点 | 交付及用途 |
|---|---|
| 等权重时 | 两线共用一份“既有窗口 → 原始场景/SDC → K=31 物理动作”映射设计，分别接原生输入与输出。先落实目标机器能取得相应原生历史及地图，再把两个模型的复现条款对应到既有 WOMD 读数。优先解决六模态分数特征、坐标和动作身份这三处会改变答案的差异。既有单场景删除前向支持技术可行性，正式 checkpoint 的效应仍待实测。[C04][C05][C06][C07][C08][C09][C10][C11][C16][C18] |
| 任一颗到手 | 采用该颗末轮与种子顺序的完成记录。先在已有训练样例上接通最终权重、原名单与一个明确的物理动作，读回该颗真实预测。如果这一步已经由同一最终入口交付，直接复用。随后按对应模型的评估计划生成登记窗口的无标签预测账本；先完成的模型和种子可独立前进。正式评估的首个标签、开发与报告数据使用各按适用登记安排。[C04][C07][C08][C09][C10][C11][C12][C14][C16] |
| 预测账本可用 | 同窗计原生 Top-1 ADE、换人收益与事后空间；并列噪声搜索、重测及换序参照。先报告全窗口与适用动作的分母，再读第一轮各项注册策略的兑现收益、区间相对零及本模型 Δ 的位置。可加性、投影–符号等机制读数按适用登记逐项列，区间过宽或阳性对照未通过时保留相应解释限制。[C01][C03][C04][C05][C13][C14] |
| 第二轮与成文 | 使用对应登记的拟合/报告划分、单次前向规则、校准参照和选择规则，对照 W4、W2 及次要读数，报告各自区间和参照。CL699 要求后续模型包含第二轮与噪声对照；原 WOMD 条文是模板，两份模型的复现范围、机制及概率依赖项仍需明确。前两颗逐颗列，三种子汇总等待第三颗实际完成。若只见事后空间，句子止于事后空间；若在相同信息下仍见执行收益，另报该模型和这些种子的 W2；若两模型不同，写出不同与分辨率。事前性只按实际签字与揭示时间陈述。[C01][C02][C03][C04][C13][C14][C15] |

**来源。** 本次直接查阅在线《假设与推理台账》段落起点 531、17518、20961、29325、29357、220348、277722、286301，以及《research journal》580875、582546、583384、588447，并与本地裁定、模型代码、窗口生产与登记原文交叉核对。台账版本 `AHj4eMRAMqWzL3Za_DX38G5xpYu90RwM1FF8SVUTVYCHzj7wJLhEGL6q-u78PqY0M4T6LD0CnH4ebMrUDD2vxfwH1CIktm5OV2xcT93Wy5U`，日志版本 `AHj4eMTp11YC-5FixgsILW2PrBygCXCTSdj6Tpxod0goqVnrzNT-gLQo38mqO_aFiXh6iWN3WhDSPJX8hXkpuX0HIoW7gjkijb6ORtVoLlA`。本计划是对等待期间及交接顺序的建议，未运行训练或评估，未打开评估真值。当前 research-core 发布依据见 C17。[C01][C17][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\LEDGER_JOURNAL_EXCERPTS.md | 992b4609437ce7c201ab3dbbf5824d590e95dcd71f2ea9b832886010bc0f605e
C02 | sha | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 77404f5f2ee6085c3138213a5b32621ab8f6584bd30855fe6b794c4b7a3ac4ba
C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C05 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 3124ddd3295212262eb0440154497057aac69c328d443f22c63ae45d934fc5b2
C06 | sha | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | c8a74f2954d0fb950b0958fed2063312a72b48402bacb9fa5841cdc1d1f48e46
C07 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 5475241cff196f3000a56a6cb337624ea92f460b1dd5d99919387604995b9aa9
C13 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
C14 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C15 | sha | T5\cl659_supplement_to_cl656\SUPPLEMENT_01_TO_CL656_HANDOFF.md | b4869794a7d147ee801e9ee84a2e3d1cfba900a9629fc082ce878376e500c223
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\native_step.py | 9b07f2a095b800b3237cf4c150418b02a37c789333612d1b2586466b281e9a6a
C17 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C18 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 3e4b6d3f7b6a544eb9feea0bbaedf54fb94863521be9db93bb226c16742aa18e
N01 | nocode | 本轮在线原账阅读范围与审查方的准备计划。
```
