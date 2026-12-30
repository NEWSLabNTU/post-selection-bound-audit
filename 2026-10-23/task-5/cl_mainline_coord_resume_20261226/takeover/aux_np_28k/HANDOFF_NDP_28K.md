# 28K NDPNet　单颗生产前编排已接通，现场仍停在 W15 [C01][C04][C06][C22][C27]

Tier 1 - 误把预排清单当成许可会越过原判。仅交本机接口与行政边界 [C01][C06]。
Action: none
2026-12-28 23:23 台北。仅在本机新目录使用行政原件、已准普通程序和虚构结构。未接站、开实物、查在用资源或运行真实任务 [C01][C03][C32]。

## 第 0 步 [C01][C02][C19][C20]

按第 07 版与纪律 v4 核本单、本人指示及点名的本岗前提，三对回执末行与正文填时后摘要核符。未见原审理由与本岗依据冲突。28J 原交件和补件已用，保留原结果，本单只续未接部分。既往单次不恢复 [C01][C02][C03][C08][C09][C19][C20]。

## 一　分颗实跑判断 [C04][C05][C06]

**没有可排重核发的现场步骤。** 唯一共同首缺是负责人对 W15 原判的适用处置。保留原判就继续停。原生准备审查第 6 行明确不授权计算预留、正式推理或真值访问。28K 仅批本机工程和已准普通核对，未见本岗可用于此用途的未耗现场令 [C01][C04][C06][C12]。

- W16。06 的 N1 原 R 通过，N2 未过 V。07 的 N1 原 R 通过，N2 未跑。08 的 N1 首选变化，N2 未跑。N1b 各颗仍需适用路径、门与配置凭据，不能借其他方法或其他颗的状态。保留本人的原判决定，不重追已办项 [C04][C05][C06][C07][C08]。
- W17。三颗均先缺各自 W16 适用证明。正式生产还需同颗主账生产已完、原生产许可及当时足够显存。此前主账交付不能代签。原正幅四臂清单不在本次实核范围，不等 T1、其他颗或大幅结果 [C01][C04][C08][C17]。
- W18。首次访问先缺三颗模型通过证明和十二件 W17 封存明细的同版核收，另须本颗 T1 成功可用、单独许可及登记。W19 只等同颗 W17 生产完成及相应许可、资源，不等 W18 读数。W20 先缺本颗 W18 成功及 W19 事前独立具名非空范围核封，还需三份模型证明、本颗 T1 通过和单独许可登记。中断不改记省略。不由未核推断未生产 [C04][C07][C17]。

## 二　新交接追到哪一步 [C07][C11][C12]

- A04。沿原生准备岗指引，原派发第 16、18、20 行规定先拼回 CL250 的完整候选序，再作 K31 切分。实际 r5 交付第 10、12、16 行记录全窗原生历史字段核对与归档端回读，独立审查第 10–11 行确认自车、锚点、基准及槽外名单，依登记序处理并列。可沿用历史全池覆盖和原顺序证明，不必重追原生全窗准备 [C11][C12][C13][C14]。
- 133 准备单第 10、12、44–45 行明确复用这套验收。调查第 16、26、48 行只证当时可读，完整摘要留到落地再核。由此不能确认现存副本、独立锚速列、同批主视图与实际资格。下一步只需原输入及主视图接收岗交同批落地、锚速来源及资格对应的已有行政索引。若需实际核件则另需原域具名用途和范围 [C04][C08][C11][C15][C16]。
- A05、A20。仅核本轮新增的共用输入交接、依赖表和收件。r5 第 6 行限定准备交付。未新增 K31 成表端同版等次数行与分母签收，也未见 T1 逐颗接收号和论文表实收号。统筹可分别向原成表岗及运行时两接收端核既有交接编号。无新版本可核，未重查旧源码或开启原锁 [C04][C07][C08][C11][C12][C14]。

## 三　新增生产前接口及首轮验收 [C09][C10][C21][C22]

- 在 [schedule.py](schedule.py) 调用 prepare 时按 [新手例](verify_batch.py) 引入相邻 28J 占位补件。输入一颗、一个阶段、原 arms 字符串及选窗前完整索引。可单臂准备，按需传选窗行及轮转选项。N2 另接原动作序列，同窗多档只消费一次。输出 steps 保留全局流编号、选后位置与逐臂计数，arms 对应原回执计数字段。compare_order 新核同窗跨臂次序。正式运行前件不从这些字段生成 [C10][C17][C18][C22][C23]。
- 全局编号须按完整索引的场景字节序给出，再按选后位置轮转。局部索引只能给局部模拟。full_dimensions 仅表示规模，不验成员、资格或摘要。没有下发命令、抽噪声、估算可用资源或生成签收 [C17][C18][C22][C23]。
- [计划](PLAN.md) 与脚本先固定。首轮新增 32 项观察符合预期，退出码 0，前后摘要一致。只跑新增工程手例，见 [首份输出](records/batch.txt) 与 [运行记录](records/run.txt) [C21][C22][C23][C24][C25][C26][C27]。

## 四　前提与命令 [C28][C29][C30][C31][C32]

[底单](records/register.txt) 对应 [扫描](records/scan.txt) 的前十五条内存命令。del 为交付文件变量名，其他命中为新建、输出和语法符号。打包尾段手工补入，文证工具按自身设计核绑定 [C28][C29][C30][C31][C32]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt | ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_status_28k.json | 4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_40_DEPENDENCIES_28J.html | c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28J_r2.md | e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\HANDOFF_NDP_28J.md | 244efe8f3919edb7c024d2a35f008d31b9b01ee74deb7d9ed1c1b8fe7d9861c4
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\HANDOFF_OCCUPANCY_28J.md | ed5f8ca0ccaab1dc42aa14976269160e62a99286b3ccee0ec3123efa91b9b9f1
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j_occupancy\bridge_occupancy.py | 7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\source_links_28j.json | 914ec328aa5debc96996385b3ca4150f373b28901a6f9dce2e5e1cc9fe277aa5
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md | 883e0fd2bc42f69150699f81d73669cdca3c9c997b7f0c7277219515e2c71080
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5.md | a6a7e9d1ede1890a8900fed7a9a053f5a69b9188296ff061c1de7a35b834f931
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md | b2ecc9026801fa31dab6b26f683447b47085ad769303094a3e8e0579054d2423
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PLACEMENT_133_SURVEY_r2.md | 09be2b791e11555918c42e7a923fa22255cfd503d171c2ba2992e9e1c72ff765
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\pre.ps1 | 124b02367fa016f85058fdcc4b12653ea20e52043526d6c888cee9acbba2dd47
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\pre.txt | a403c962a7cc88bc42e4950f1c8e0ee786115e2eaaa945244ae89247bc28f1fc
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\PLAN.md | a4181d6fe64bd4547f84cf71bd09b8991fd57f091a4322cbcdc3496781207547
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\schedule.py | cb273c3c1faf452a2296ab964ef911a9316cdb0057715710210a0ee31189f922
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\verify_batch.py | 85b85c6cf404c1d9562b2bd5f94e3b4b5c428ddfd383dd1a6b16eed73b7a3353
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\pins.txt | 717ca4bd5354a8a0a4c06096a78cf7cfa2694a48f316160b080c29d3077f0602
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\run.ps1 | 3f9d94bfb1efa39c4cd0cb74095321af617bbff22a3f5a6a9aef55c7eb533c92
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\run.txt | 3d5fb0214a5bfcaa40cfdcf1b117b950eb5136bf6a226ef8d662ed33ce26c61b
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\batch.txt | 7e29acfa27d5c696c0679f9853ac119adf68050d4916f22a7a53b7a402aca83d
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\scan.py | 3fdc2716e11313c21f2337edb38309a9931cfabecb220aa7f9dcd745211e2089
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\commands1.jsonl | 6e3b61391c3846e849a3bbc0ecfb09991c23f014b2372c5051789fcec02df272
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\commands2.jsonl | 149e81816e964e6df523db947cb99c7a18668c500b32c72b29a43ebf6186790d
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\scan.txt | 7353c431c4ebbe4d765b82decc4f4c05dfbfbdc654c67e9fd7a92068cc193502
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28k\records\register.txt | f2b106d930a9d31eaa4e6fe17f57c5299a9fd06dfeb91ccb9abc204088a28edd
```
