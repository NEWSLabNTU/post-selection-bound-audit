# CL197 WOMD 包装绑定

补充 02 的 SHA-256 为 `b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b`。H 沿用 H_swap；Hdel、Hcomb 都调用原 `cl152_desc.window_row`，Hcomb 及其与 E 的比值不进判读线。停止报告 01 和其时点的包装状态、SHA 清单分别保留。

**实际执行状态（2026-11-15）**：仅 prepare_inputs.py 已部署运行；完成 484 个窗口后在原生地图处理停止。其余总控、模型、评分、统计包装器均为本机准备文件，未部署运行。输入全场景反序列化涉及的未来字段/访问日志边界另见 REPORT_CL197_STOP_02.md 与 WOMD_TRUTH_ACCESS_LOG.md。

**补充 03 续跑**：SHA `2911b6b054b9df493ea9fd60a8479d5086f08d4c61c3dd2c44e2590656b51380` 已核对。2026-11-15 00:32:02 启动 prepare_inputs_supp03.py，PID197645，保留已完成484窗口，从原始序号484续跑。原 STOP 标记原字节移至 stage1/stop02_archive/；旧脚本、日志、缓存不改。实际完成数量以本次 INPUT_SUMMARY 或 STOP 为准。

补充03允许的捕获仅包住 `dataset.process(dataset.preprocess(scene))`。过滤函数要求异常精确为 IndexError、消息为空掩码下标0越界、绑定 common_utils.py 的 find_true_segments 栈帧中 mask.shape==(0,)，最终抛出文件也必须相同；否则重抛停止。排除日志仅记窗口序号、异常类型/消息及文件行号，超过59例停止。最终集合为5954减排除数；下游评分、分析、标注分母、重抽均按 INCLUDED_WINDOW_INDICES，随机流仍使用原始零起始窗口序号。

输入阶段按进程记录 INPUT_PROCESS_ACCESS.jsonl，启动先记时间/文件集合/用途，退出记录读取场景数；先前485次单独事后补记。此方式依补充03不算取用未来真值；评分取用仍逐次先记后读。

## 原工具与调用边界

| 工具 | SHA-256 / 绑定 | 使用方式 |
|---|---|---|
| CL165 的 CL131 工具包 | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` | 原路径只读导入；不改源文件 |
| cl152_desc.py | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` | 原文件复制，直接调用 window_row，保留其逐动作对账与 H/Hdel/Hcomb/W 计算 |
| cl155_posthoc.py | `4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640` | 原文件复制；SEED_HEAD 从 (20261113,155) 包装为 (20261114,155)，sample_curve 显式传入 reps=100 |
| cl172_analysis.py | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` | 原文件复制；直接调用 full_fit、sample_fit（sum_to_zero） |
| cl172_sampler.py | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` | 原文件复制供原模块导入；不替换本任务另有登记的随机数流 |
| ego_scorer.py | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` | 原样调用 multimodal_metrics 和 ade |
| reference_predictors.py | `c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb` | 原样调用 references；最新连续有效历史帧对的常速度参照 |

## 输入与模型绑定的取值替换

- 数据由 nuPlan 缓存换成绑定的 WOMD `stage0/windows.jsonl`，窗口顺序严格使用文件行序，索引从 0 开始；上下文与截断外候选均沿该文件次序，不按 ID 另排。
- UniTraj 使用 CL165 的原副本与 bound_seed2.json；启动时核对其中全部源文件。只读两颗指定最终权重，加载、前向调用原 LabelFreeAutoBot，highest、确定性、CUBLAS_WORKSPACE_CONFIG=:4096:8；最大批大小 128，批次不跨窗口。
- 输入配置复用 autobot_read_config.json（`c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103`）；only_train_on_ego 改为 True。max_num_agents=15、past_len=21、future_len=60、remove_outliers=False、starting_frame=0。
- 原生输出来自 CL196 已使用的 AutoBotDataset 包装类（不构造全数据缓存、不调用 postprocess）。候选行通过原 native_rows.recompute 及其已绑定 provenance 类取得；仅为取得所有候选，把该次提取的 max_num_agents 提高到对象数。用原 rebuild_s0、t1_compare 与 collate_fn 逐位核对全部原生字段和张量；不修改变换、排序、数值或地图函数。
- 输入读取沿用 CL131/CL196 的盲化边界：反序列化转换场景后，立即对全部轨迹的帧 21 以后赋零，动态交通灯只留历史，再交给原生预处理。未来值不参与输入计算，不作为真值输出或记录。原场景文件只读，输入缓存不含未来标签。
- 元数据中的 recording_id 与 vehicle_day 均填为场景 ID，一场景一窗口；不读取 nuPlan 的日期/城市表、783 名单或 dev 真值。

## 主派发新增项目

- 原生/删除/替换账本调用原 ledger.run_window；顺序对照另存于同一窗口块。先调用原 build_actions 的压紧删除，再将删除的同一行放到最后一个占用槽；不改原工具的动作类别或身份检查。普通账本和顺序对照分批前向，均不跨窗口且批大小不超过 128。
- 每颗种子对全部窗口的同一 S0 输入重复前向，轨迹 xy 差 <=1e-5 m、概率差 <=1e-6、Top-1 相同。两颗全部通过后才开始账本；两颗账本全部完成后才读真值。
- 账本按窗口原子落盘，包含全部模态 60 帧 5 参数、概率、Top-1 和动作身份。中断续跑核对已完成块的输入/权重绑定并跳过，不重算、不覆盖；残留临时块保留。
- 评分前先写时间、文件、用途、种子、窗口序号并 fsync；再打开该场景，经原生 dataset.process 得到 center_gt_trajs/mask，评分帧为 21–50。全部真值依赖计算在评分阶段完成，统计阶段只读已存损失。
- 可加性留出规则、U1 精确候选等权均值、U32 不含弃权版本、顺序对照与标注对照是主派发第 3 节明确新增的统计；完整表和子样本最小二乘调用原 CL172 函数。U32 含弃权版本调用原 CL155 sample_curve，并与同一随机流对账。
- 历史有效帧数的三分位切点由全部合法非自车候选取得，模型前向之前保存；沿 CL155 左闭右开的分层约定，重合切点保留空层。
- 标注主量严格按全部跨类对子、窗口等权；距离匹配为每个被选中对象找同集合最近名次的未选中者，并列取前名次。类型/历史层仅比较层内对子。距离名次概率基线与最近换入/最远换出的端点基线分别报告。
- 重抽改为主派发要求的场景等权百分位区间：PCG64(20261114)、2,000 次；按补充03只对排除后的完整窗口集合生成同一批索引，供两颗种子及全部配对差使用；不调用 nuPlan 的城市分层日级学生化区间。缺失量在每次重抽中仅对有定义场景求均值。

## 执行与本机验证

`cl197_runtime.py` 检查阶段 DONE 标记与产物 SHA；STOP 标记使控制器及工作进程停止向后推进。每颗种子独立进程；长步骤 setsid/nohup 脱离 SSH。输入生成使用一个共享 CPU 进程。只读进度查询间隔至少 20 分钟。

合成数据九项检查见 `test_wrappers.py` 和 TEST_WRAPPERS_SUPP03.log：语法、并列与距离匹配、可加表留出预测、候选数 raw/含弃权、0/1/4/14 个占用槽的顺序操作、同一重抽索引上的比例及配对差、补充02的 H/Hdel/Hcomb 动作域（含L=0）、精确异常过滤、原账本 full/xy30 两种保存方式的评分一致性。检查不打开实验数据；本机 NumPy2.0.2。

存储预检：stage1实际占用370839552B，缓存370663424B/484窗口，外推4559772782.016529B；全部5954窗口元数据估算两颗完整账本36644796892B。按00:30余量估算缓存及账本完成后剩149165836725.98346B，保留原缓存格式、不删旧缓存。总控启动时重新核算：完整账本加10GB评分/统计预留后仍>=50GB就用full，否则尝试原工具已有xy30，仍不足则停止。选择记录在 STORAGE_POLICY.json；不改变分数、Top-1 或任何评分函数。

当前后续运行包绑定见 `RUNTIME_BINDINGS_SUPP03.json`，旧未部署清单保留。具体是否已经部署/运行以 SSH 记录和最终报告为准；本说明不把未执行的核对记为通过。

用户运行时选卡指示（2026-11-15，前向前）：按启动时空闲情况选卡，也允许原来每种子一张卡。最终保留原运行包（RUNTIME_BINDINGS_SUPP03.json）；GPU0 串行草稿仅本机保存为 *_GPU0_NOT_DEPLOYED.py，未部署、未运行。正式 cl197_runtime.py / seed_worker.py 已恢复并与清单 SHA 完全一致。

00:52:15 实测 GPU1 仅余约5034MiB，GPU0约余19534MiB。依用户允许的单卡顺序安排，最终改用 RUNTIME_BINDINGS_SUPP03_GPU0.json；前述保留并行包的安排由此更新。每阶段依次运行20261007、20261008，gate两颗完成→ledger两颗完成→score两颗完成→stats两颗完成。每阶段每颗种子独立进程，上一进程完全退出后启动下一进程；gate与ledger各自只读重载同一权重，数值配置不变。GPU阶段固定GPU0，每次启动重新检查至少8192MiB空闲；评分与统计仅CPU。评分/统计两源文件及所有原计算模块SHA不变。调度两项合成检查见TEST_SCHEDULE_GPU0_FINAL.log，原九项见TEST_WRAPPERS_GPU0.log。初次调度测试仅本机临时日志句柄未关闭导致Windows清理失败，已关闭父进程日志句柄后通过；不涉及任何模型或数据。

用户随后更新进度查询频率（2026-11-15，运行启动后）：启动初期每10分钟一次，稳定后每1小时一次，覆盖补充01的本机只读SSH间隔要求；不改变服务器内部阶段门、存储与STOP检查频率。控制器00:53:31启动，初次查询安排不早于01:03:31。

01:03:42 的第10次SSH只读检查：DONE_all_gate_shared存在，两颗gate均完成，seed20261007账本已到原始序号100，未见STOP。0号卡本任务账本PID2334221占用4408MiB。按用户新频率认定运行稳定，下一次常规查询不早于02:03:42；此前不做常规远端进度查询。

最终状态（停止报告03）：两颗gate与ledger均完成；首颗评分于02:32在CV直接调用的60帧掩码接口失败；order直接调用也遗漏30帧截取。当前运行源文件未改，待审补丁未应用。输入5955次反序列化、评分取用1次、完整评分块0。全部任务进程退出，详见REPORT_CL197_STOP_03.md与aggregate_results。

补充04（c313a5cf5940c89b93891632692f0a86ab90b9b2f44e1e520847460db96af390）批准补丁并授权评分续跑。仅新增m30并修正两处直接评分调用，逐行审计见SUPP04_INTERFACE_AUDIT.json，所有ES调用实际合成执行测试见TEST_SUPP04_WRAPPER_INTERFACES.log。运行包绑定RUNTIME_BINDINGS_SUPP04.json；原STOP03包和报告保留。09:11:16在241归档两份STOP、旧score_and_analyze.py和旧RUNTIME_BINDINGS.json至stop03_archive，部署前后SHA核对一致，缓存/账本/DONE均未变。新总控PID3669986按已有DONE跳过gate和ledger，继续score(20261007→20261008)再stats；首次失败读取保留。初次进度查询不早于09:21:16，稳定后每小时。

09:21:33（SSH#17）首查：未见新STOP；score_20261007_resume_3669986已输出SCORE4700；gate与ledger均复用原DONE，没有新GPU前向进程。运行稳定，按用户要求下一次常规查询不早于10:21:33。

补充04最终状态：09:38:54完成全部评分/统计；运行绑定RUNTIME_BINDINGS_SUPP04.json，评分源SHA6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589，其余9源不变。最终缓存/账本索引/DONE哈希未变，无新增前向；两颗各5949完整评分块。评分取用11899次，含原失败1次；总含未来字段反序列化17854次。全部进程已退出，详细数字及逐条判读见REPORT_CL197.md。
