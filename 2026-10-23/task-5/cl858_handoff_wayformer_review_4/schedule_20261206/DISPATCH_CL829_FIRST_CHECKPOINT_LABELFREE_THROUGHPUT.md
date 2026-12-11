# CL829：两条06终态后的无标签账本吞吐实测与交卡
Tier 1 - 有限无标签前向用于卡时排程；错误可据保存的计数和计时修正。无标签读取、无长训练启动、无科学得分。
Action: run cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py
Kind: supplement

写于 2026-12-06 16:19。收件：CL829 WOMD和nuPlan原执行会话；两会话各执行自己的主机段，复用同一评估入口。由负责人转发本件及相邻PASS即授权准备、目标部署和以下有限实测，不再等另一份工程候选许可。CL635纪律v4、v6提交检查及当前research-core适用。[C01][C02][C03][N01]

负责人要求：“MTR WOMD 06 训完后在 241 上、07 开训前，MTR nuPlan 06 训完后在 142 GPU1 上、交给 Wayformer WOMD 之前，各做一次无标签账本吞吐实测”。[C01]

## 1 此次测量要改变的决定

用真实指定权重和实际读入/编辑/前向/写出的输入每秒数，估主账本、证书和噪声各占多少卡时，再排训练后工作。它不回答模型精度、收益或策略效果，不产生新的科学通过线。两颗07/08不必先训完；不读取评估标签、不按预测结果挑窗口。[C02][N01]

收到后先做所有不依赖最终权重的工作，目标为12-07 15:38前就绪。这个时刻是准备截止，不是命令提前截断06；开测触发为实际完成40轮的指定checkpoint和终态/归档回执齐备。WOMD和nuPlan任一线先具备条件就先执行，不互等。[C01][C02][N01]

## 2 资源接续与总时间

| 线 | 指定资源和位置 | 接续 |
|---|---|---|
| WOMD | 241 GPU1，沿该线现有5090环境和sm_120算子，实际UUID从06运行绑定读回 | 06完整结束后插入本次有限短测，测完按已有正式队列权限继续07；不得在短测未交卡时让07自动抢先。 |
| nuPlan | 142 GPU1整卡A100，沿06环境、算子和实际设备绑定 | 06完整结束后测一次，随后交给S2的Wayformer WOMD；不启动MTR07，不等待本报告审查才交卡。 |

授权在06下一颗尚未启动前，对本任务的串行控制入口做这一次“先短测再交卡/续队列”的必要接续调整，保存差异；不改06训练进程或checkpoint。若收到时下一任务已开，不能停它来补短测，回报真实状态，不追抢卡。S2的MIG次序完全不动。[C01][C03][N01]

**nuPlan总占卡上限45分钟（2700秒）**，从获得GPU1交接并开始本任务GPU初始化算，到本任务GPU进程及子进程退出为止。有效测量目标24分钟，允许20–30分钟；模型加载、必要的既有S4/合成未来字段核对、预热、写出收尾均另列耗时，但全部计入45分钟。45分钟是本派发为兑现交卡设置的调度预算，不是硬件速度实测或数值判据。[C20][N01]

到总预算第40分钟停止接收新测量批次，保存已有计数并收尾；第45分钟不继续修补、重试或补足样本。使用现有系统有限运行/终止机制结束该短测进程组，必要时结束仅属本短测的子进程，确认释放后交卡。[C20]不能对训练/别人的进程发信号，不能用GPU reset、sudo或重启驱动来交卡；驱动异常导致实际不能释放时立即报告真实占用，不伪称交卡。报告、CPU外推和PC回传在交卡后完成。[C20][N01]

WOMD同样预排45分钟总占卡以保护07队列，采用相同收尾办法。无有效速率的路径标记未测/估不了，不为补齐报告延长卡期。普通工程问题在准备阶段和本次预算内自行修正记录，不新增测试套件、长基准或守护框架。[C20][N01]

## 3 准备、输入与真实前向

复用C04的predict入口及C05适配器、既有编辑器和账本读回；不要使用demo或CPU替身来报告真实吞吐。C04目前按完整窗口写出，C05需要实际模型配置与checkpoint；允许为正式checkpoint容器字段、环境/源码定位、固定窗口循环、噪声构造、计时和总时限做最小目标适配。先保存实际派生文件、调用参数、config及代码摘要和相对C04/C05的差异，直接在本授权范围实施，结束一并交付，不新增“待审工程包”停点。[C04][C05][N01]

两线使用各自种子20261006指定运行完成第40轮的checkpoint；读取它的实际终态/谱系、文件/张量摘要及源/NAS回执，不从文件名或ETA推断完成，不选中间或最好权重。解析正式训练的模型参数、意图点与精度到评估配置；保持FP32、现行矩阵乘法精度、32对象/64原查询/实际NMS六路及既定坐标语义。评估态只到预测出口，未来参数是合成占位，不跑真实标签损失。[C02][C05][N01]

输入只用已授权的历史/地图/身份载荷。nuPlan已有完整真实窗口包位于C06所绑定的raw_run_01/input及raw_history_route，允许把这个本机包部署到142，不为短测重开原始混合场景。WOMD复用241的/home/thsxw/cl722_supp06_20261129/eval_history_map及原无标签cache中的历史/身份，按MTR既有预处理/坐标定义接入；两线均不得拿别模型已裁剪地图冒充完整MTR地图。[C05][C06][N01]

准备时先核实际输入具有该窗口的native和outside候选耦合字段。WOMD原eval_history_map是native产物，不自动证明outside候选已齐；可从点名的历史cache按原物理身份接续，不能从混合pickle或原始含未来TFRecord整包反序列化后再删未来。缺少历史候选或完整地图时，在开卡前报告具体缺项并交审查方接续，不用伪造候选、另一场景行或裁剪输入来凑正式替换速率；已就绪的本数据集路径仍可在预算内测量并单列限制。[C06][C07][N01]

按既有输入清单次序预先固定连续窗口前缀与动作顺序。只根据历史/身份和动作数确定覆盖真实尾批的名单，开测前落盘其摘要；不依据预测值或误差选择。若当前只有已验收的单窗包，可固定该包循环计时，但明确这是单窗热缓存估计，不冒充全量供数测速。循环重复数量、冷启动耗时与有效计时分开报告。不能把一条线的输入借给另一条线后称其数据集实测。[C02][C06][C20][N01]

沿既有S4与未来字段处理要求完成本次实际入口所必需的核对，计入初始化预算；已有同字节同配置证据可以引用。一次短测不替代以后全量科学账本的资格或标签访问放行，不借本次增加S1训练验收。[C02][N01]

## 4 24分钟有效测量的安排

| 段 | 目标时间 | 做法与输出 |
|---|---|---|
| 正式主账本 | 8分钟 | 窗内连续128动作，包含真实末尾不足128批；不填伴随行、不为测速拆成小批。走实际编辑、供数、传输、前向和计划账本写出，报完成输入行数及输入/秒。 |
| 单动作证书 | 8分钟 | 相同预定窗口/动作语义，一次一个输入；独立计时，不从128装批速率换算。 |
| 噪声代表段 | 共8分钟 | 用既定N1、N1b、N2各一路的无标签实际构造、批量和输出路径，预先固定各160秒与既有随机编号/幅度。保持实际31槽、尾批与输出需求；逐路报输入/秒。未接通的路写未测，不能把另一条路改名充数。 |

段长是调度目标，不以凑满时长为理由越过总45分钟。CPU写出与实际输入编辑包括在各段墙钟分母内；测前预热与加载单列，异步CUDA工作在计时边界同步。按已完成并按既定路径保存的动作输入行数计，不用batch数量、查询数或重复次数冒充输入数；读回/最终索引收尾另列。若窗口未完整保存，只给该部分forward速率，并将落盘端到端速率列为未完成，不把它混进正式账本r。[C04][C20][N01]

主账本保留64路前30帧xy、概率和实际六路身份，按现行合同读回。噪声采用计划生产的实际输出字段，不能因为“无标签”就悄悄改成只forward不写盘；也不强迫噪声使用主账本的双份存储。记录实际I/O量、同机负载、CUDA设备和运行开始/结束时刻；这些用于解释工期，不另设负载过线条件。[C02][C04][C20][N01]

## 5 卡时换算和交付

每路径r=完成输入行数/该路径墙钟秒数，H=N/(3600r)。分别列正式H_f、证书H_c、两者合计、各噪声H_i和噪声合计；再给每颗与三颗同速假设的卡时。初始化、段间切换、读回收尾分别报告，不把未知开销记成零。[C20][N01]

文档基准数量：nuPlan主账本2563170动作/颗、WOMD3150786动作/颗，正式/证书各一份；噪声分别30051639、36420498输入/颗。实际已冻结名单若产生不同计数，列清来源与差异，不能凭测速重定科学总体。总噪声N不能自动按三条测速段均分；优先使用现有计划中各路实际N_i求和。各路数量未齐但都有速率时，先给N/(3600×最快r)至N/(3600×最慢r)的条件区间并声明未分配数量；未测速路径可能更慢时，这个区间不称全噪声上界。只给测到一路的粗同速估算必须点名假设。[C02][C08][C20][N01]

两线各一份交付至T5/cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/{womd,nuplan}：原始计时/计数、输入名单与摘要、实际权重/配置/入口身份、各路径r与H、实际总占卡起止、退出/交卡证据、未测项与外推限制。先交卡再整理报告；完成后按第2节接续，不把分析报告等待放在卡上。不要删除已有checkpoint或短测原件，不启动全量账本或噪声生产。[C20][N01]

验收性质只有四项：T1正确权重与无标签输入；T2装批/动作和真实输出路径；T3计数单位及包含写出的墙钟；T4总时限和正确交卡。任何一项不成立就不能把相关读数当作该项实测，保留原始材料如实交付；工程计划和证据用这些性质及既有验证，不新增反例测试矩阵。[C20][N01]

## 6 访问和实施边界

首条目标命令nvidia-smi；沿142/241已有连接、环境例外和正常运行时资源授权。只修改本件新建任务根及本任务队列的“06后插入一次短测”接续位置，保留旧文件与diff；不改06训练源码、共享系统或别线的控制文件。PC输入打包/部署可先做；正式GPU启动等本线06终态。本地脚本/路径/容器适配错误由执行方自行闭环并披露，不要求为普通工程故障重开科学裁定。[C01][C09][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl131_post_seed2_tools\tools
READ | pc | T5\cl131_post_seed2_tools\phase_b
READ | pc | T5\cl471_wayformer_training\remote
READ | pc | T5\cl649_three_model_tech_survey\repos\UniTraj
READ | pc | T5\cl992_wayformer_womd_training_package
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py
RUN | 241 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py
READ | 142 | /tmp3/thsxw_mtr_formal
READ | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
READ | 142 | /home/thsxw/cl464/venv310
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128
WRITE | 142 | /tmp3/thsxw_mtr_formal/throughput06_20261206
READ | 241 | /home/thsxw/mtr_formal_241
READ | 241 | /home/thsxw/cl722_supp06_20261129/eval_history_map
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache
READ | 241 | /home/thsxw/labdrive_home/mtr_formal
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos
WRITE | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```

队列位置的有限修改授权以第2/6节为准，执行方在记录中点名实际文件及摘要；其他已有运行根只读。正常系统库/驱动只读、私有缓存/临时文件放新根。本件不允许检索或打开任何未点名评估标签/评分表、留出输入、混合场景；不允许重跑会反序列化完整场景的旧eval_history_map构建器。缺字段先用已有选择性历史生产路径处理，超出点名数据来源则报具体缺口，不以“先读后删除”扩权。[C07][N01]

第0步核本件PASS及摘要、当前运行/队列是否矛盾；源文件已读角色：签字v2是科学边界，S2是交卡次序，entry/adapter是前向与存储路径，真实窗口交付是已知可用输入，旧WOMD构建代码只用于确认历史字段与native范围。未读评估标签、未运行目标GPU、未声称后续派生程序已通过。研究核心摘要2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2。[N01]

```claims
C01 | ruling | cl858_handoff_wayformer_review_4/schedule_20261206/OWNER_MESSAGE.txt | 3 | contains "MTR WOMD 06 训完后在 241 上、07 开训前，MTR nuPlan 06 训完后在 142 GPU1 上、交给 Wayformer WOMD 之前，各做一次无标签账本吞吐实测"
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C03 | sha | cl992_wayformer_womd_training_package/S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C04 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/mtr_source_readback/HANDOFF_RAW_LEDGER.md | 323441135d0c64c72cc5a3ba65126e257951a47037792b9f8696fd49693b6e3e
C07 | sha | cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py | 24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486
C08 | line | cl686_design_r8/ledger_volume_cl686_run1.txt | 2 | contains "NUPLAN_DEV actions=2563170 queries=64"
C09 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | plan | THROUGHPUT.T1-T4-identity-packing-wall-count-and-handoff
N01 | nocode | 本件给出已授权的有限测量、交卡预算与派生适配要求；不把未实现的计时/期限处理说成现有脚本行为，不承诺吞吐或科学结果。
```
