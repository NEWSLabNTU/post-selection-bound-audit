# CL770 落地停止把关、接口纠错与接续
Tier 1 - 已批准的有界 CPU 合成准备；失败保存现场，不消费真实用途。
Action: run cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/request_healthy.sh
写于 2026-12-02 11:10。收件：交付 DELIVERY_CL770_STAGE1_LANDING_STOP.md 的原 CL770 会话。[C01]

接受两根载荷落地及停止证据；生成仍未完成。沿负责人原第一段批准，允许先完成下述本机接口修复与离线验收，再从既有已落地根继续健康生成、故障生成、回取。不得重发 land，不得删根或换根。本件替代 C02 中“根必须不存在”的初次落地前提，仅用于已经本轮证据绑定的两个根；其他科学和阶段限制不变。[C01][C02][C03][N01]

本件采用当前 research-core、派发规则和纪律 v4。研究用途仍为取得可解释的目标原生合成验收输入，不产生科学效果量。输入为已有载荷、原始运输回执及已冻结请求；写入新本机修复目录、原两根的生成产物和运输日志。单线程 CPU、前台、有界，不占卡。后续生产故障、恢复、真实访问及发布仍另签。[C02][C11][C12][C13][N01]

## 三列把关

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 载荷落地与身份 | 报告:13；AUDIT_LANDING.json [C01][C03] | 62项独立核对通过，包括zip内容、事前保存摘要、请求/双流、双根72件摘要及落地标记。接受落地，不要求再次上传。 |
| 本地解析错误 | execute_stage1.py:80；ssh_log.py:58 [C04][C14] | 原字节正则排除了CR，但行尾锚点前留有CR；两个保存输出均复现不匹配，单改换行为LF即可匹配。错误发生在读取meta前；不是服务器失败。 |
| 应急读取误判 | execute_stage1.py:209；stage1_outcome.json [C04][C03] | 同一解析器令只读回执也被判unknown；保存原件仍可核，退出与摘要未丢失。停止正确，不应惩罚如实报错而鼓励绕过。 |
| 进程及生成状态 | site_stage1.py:308；5211原始回执 [C05][C03] | 记录的writer已退出，只有落地标记，所查生成文件缺席。已送请求为land/failure；证据限本任务，不作全机审计。 |
| 事前检查遗漏 | STAGE1_GENERATION_PLAN.md；execute_stage1.py:70 [C06][C04] | 计划有源/环境/数值/边界检查，没有新运输解析器的真实格式回放。现有证据未显示该接口曾事前通过。仅锁SHA不能证明代码正确。 |
| 接续可行性 | site_stage1.py:222、231；已冻结healthy/fault/readback请求 [C05][C07][C08][C09] | 生成模式本来就要求已落地package且未用；不用重写远端算法。旧本机main从land起步，不能原样重跑。 |

归因：本次属于执行方新增本机工具的可避免接口缺陷。前次排除项目环境是审查方派发遗漏，不能统称执行方总犯错。共同缺口是把大量下游检查当作新控制接口已验证；应把实际接口回放放在远端副作用之前。我此前没有要求这一新增控制接口的具体证据，也承担把关覆盖不足；不新增通用规则，按现有“真实生产者与消费者对照、重复错误转成脚本”落实。[C02][C04][C06][C11][C12][N01]

## 本轮必须落实的防复发性质

执行方自行选实现，改动限本机回执处理和已落地接续入口，原件全留；不要为此重构生产模块或运输包装器。优先使用已有结构化meta作为事实来源，打印尾行只用于定位；任何实现都须保持调用与请求、主机、回执编号、退出状态、双流摘要一致，不得只看包装器退出零就当远端成功。[C14][N01]

| 必须验证的性质 | 保护的边界 | 应拒绝的反例 |
|---|---|---|
| 原始CRLF成功记录和仅换行表示不同的LF记录得到相同判读 | 不把表示差异当远端失败 | 不能用删除所有空白或忽略字段来凑通过 [C04][N01] |
| 回执完整且绑定本次请求 | 不把错调用当成功 | 缺失、重复/歧义、错host/请求摘要/退出状态、截断或双流摘要损坏 [C14][N01] |
| 失败/超时/unknown保持失败或不确定 | 不放松科学和运行边界 | 用包装器rc0替代远端rc，或猜一个回执目录 [C14][N01] |
| 真实接续主控从既有落地状态开始 | 不重复写入或重复消费 | 假运输适配器记录到land重发；健康失败仍发故障；解析异常仍发下一写命令 [C02][C04][N01] |

在Windows本机用保存的原始字节回放，不需为测试解析器连服务器；覆盖实际修订后的决定函数和主控调用顺序，不能另写一个只在测试中使用的解析器。负例为保存记录副本的单项修改；保留观察、期望及来源。在一次主控离线演练中运输适配器只记录拟发送请求并返回保存/合成回执，证明预检失败不发送、正常顺序正确、非预期失败停止。此演练检验控制流，不冒充目标生成验收。[C04][C06][N01]

将这些回放保留为本链可复用回归入口；以后修改该接口必须先跑，未修改且相同摘要的已验收组件不反复重写或重跑整套验收。新增控制胶水需说明必要性和现有工具为何不足。重复缺陷由实际失败用例阻挡，不能以增加文档页数或“检查项总数”作为完成标准。[C11][C12][N01]

## 接续执行

第0步核本件PASS、C01与C02及C03证据，列反证。保存修订差异、修复原因、回放计划和修订入口摘要；上述本机检查全部成立后可在同一轮继续，不需要为相同第一段再向负责人请批。若要改已锁远端请求、生产载荷、科学条件或超出本件范围，停止交审。[C02][C07][C08][C09][C10][N01]

现场先执行 C10 已审只读failure请求，重新确认既有落地标记与本次已核原件一致、记录writer退出且未生成；另作原范围内有界空间/身份元数据检查。任一漂移或已有生成状态即停，不清空。实际生成入口自身重核package和环境身份。前件“先根缺席再落地”的步骤已经完成，本轮不得再走。[C03][C05][C10][N01]

顺序发送既有 C07 healthy、C08 fault、C09 readback，沿原请求超时和启动器限制；使用既有ssh_log包装器及认证机制，不打开凭据。每次只有当前请求完整成功且验收成立才发下一次。原四包绑定、生成数字、双支路比较及回取判据保持；本机记录放新目录，不能覆写旧records。允许工程封装，但请求字节和生成载荷不得改变。[C02][C05][C06][C07][C08][C09][C14][N01]

若再出现非预期失败或不确定返回，不重发写请求，只允许 C10 一次有界只读回取，保留现场、核本任务进程退出或明确unknown后停。修复只读的本机判据可以在原始记录上离线做，不因此重发远端操作。新的写后失败不由本件自动放行。生成与回取完即交付并停，原生故障/恢复段仍另签。[C02][C10][C12][N01]

交付：本机最小差异、锁定摘要、真实接口回放及反例原件、主控拟调用顺序证明、实际原始运输回执和原C02生成材料清单。读写范围及子代理调用一并记录；允许子代理/工作流，同受边界，结论须保存观察复核。不得安装环境、使用sudo、处理他人进程、读取真实数据/权重/日志或连接其他主机。[C02][N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_environment_fix_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_landing_stop
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_environment_fix01
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_continue_01
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /usr
READ | 241 | /proc
READ | 241 | /dev
READ | 241 | /tmp/cl770_production_recovery_acceptance_01
NOWRITE | 241 | /tmp/cl770_production_recovery_acceptance_01
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/numpy/__init__.py
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/omegaconf/__init__.py
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/__init__.py
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-healthy
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-fault
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01\request_healthy.sh
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01\request_fault.sh
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01\request_readback.sh
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01\request_failure.sh
FORBID | 118 | /
FORBID | 142 | /
FORBID | 243 | /
```

系统与进程读取限本任务所需；历史ssh_log限5210/5211和本轮新增回执。NOWRITE经site_stage1.py:222及308分支追踪：generate仅写子根，readback/failure只读，环境仅定位/取摘要且Python禁写字节码；嵌入的land函数本件不调用。父目录不写自身元数据或其他子树，两个已许可子根另列WRITE。[C05][N01]

SUPERSEDED-OK ssh_log.py 本件沿用已实测同摘要CL131包装器，其他任务的同名变体不替换本链。[C14][N01]

阅读：新报告/计划/主控/现场助手/生成请求构建器/离线核验器、原始回执及输出已读；嵌入请求按独立提取与已全文源码一致关闭，zip逐件摘要关闭；既有生成载荷沿同摘要旧审查关闭。背景为前件继续派发；工具主控/核验器/构建器全部全文覆盖最低摘要抽查。当前远端和真实保护材料未读；本轮不连接服务器。决定依据为保存证据，不冒称当前现场已复查。[C01][C02][C03][N01]

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/DELIVERY_CL770_STAGE1_LANDING_STOP.md | a5c46f46d96477762391822c70f022ccd42266292981bdc9f8785bd8e06ce5e7
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_environment_fix01/GATE_AND_RESUME_CL770_STAGE1_GENERATION_01.md | 61c049ce2fdb7418186fc08ce657689f9396842b61fcbacdccc671704ab9750e
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_landing_stop/AUDIT_LANDING.json | dc686367610ad45b4217341fbb5a692818c8899ba4f525ee155ada01c9158775
C04 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/execute_stage1.py | 57fd12bc08031505eba1787633ed41d1ec8b2599c8602cfd49342b31a892b7ce
C05 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/site_stage1.py | 6c369abef7e58618bee06de17a26970f789ae005076fafe9a30d4502834fa23d
C06 | sha | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/STAGE1_GENERATION_PLAN.md | 53007a90021711156fc7c0f58dfb4ff7972a1a079f47c2ee4b1d2931b675feba
C07 | exec | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/request_healthy.sh | 08195dfc51dd95bc9ec5e03e22bfcbd133ed2cc4e85da0f7cc04a961675d3532
C08 | exec | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/request_fault.sh | e78263ce7ab2f6db7f792c486109eabf49b43c5610ad09e3a42a27fa67026fe5
C09 | exec | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/request_readback.sh | dedf06d5492b1ee5109b88850d8cd85b2278361672116f9f9bb7527ea0817db0
C10 | exec | cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01/request_failure.sh | 7d7290d4df6a4a411dd3af0a6d4c59e5e60a1023ccc85fd2e9526fa5070f2de8
C11 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C12 | sha | cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C13 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 独立归因与授权内接续条件、未来验收性质，不宣称修订主控或现场生成已经通过。
```
