# CL417｜首次前向与无标签复现证据清单

Tier 2 - 首次前向、停止时的进程或卡上状态无法事后重采；补救须在新身份的正式运行前完成。
Action: none

本地审查，CL635。下表中的“由运行保存”指已核实的写入分支，现场观测值待运行产生。下游为 v3 与 M_Y 的比较，v2 永不进入分析。[C01][C02]

| 用途 | 对象及字段 | 写入位置与触发条件 | 最迟采集时点 | 消费者与接受条件 | 状态 |
|---|---|---|---|---|---|
| 安装身份、复核请求 | 包装器记录的请求 SHA、stdout、stderr、远端 rc；watch5 六个文件的 SHA、watch.pid 与 watch_start | 专用包装器 main 与安装器末段；watcher main 首次 log | 安装请求、进程启动时 | 安装回执对照本次版本与主机，同一 PID 的进程路径、watch_start 和状态相符；包装器终端退出码不足以取代远端 rc | 请求与结果由包装器保存，活进程身份待现场核验。[C03][C04][C05] |
| 两臂开始的条件 | 前序 job.pid、terminal.json 的 state 和 result.terminal_state、gate_blockers、release 时间和摘要行 | watcher 的 gate、wait_release、save 和 log，在状态转换处 | 前序退出及授权生效时；state.json 会替换 | mx 看 mx_r2；my 看 mx_r3，并另查全轮比较。部分 token 及正在写的终态不能算通过 | 当前状态由 watcher 写，转换历史由 watch.log 保留。[C05][C06] |
| 同配置与源码身份 | 四份 start 的嵌入 payload、train_entry 和 launcher；部署摘要、frozen_h_manifest、显卡快照 | start 第 13–132 行及末尾部署自检；launcher 核对 payload 绑定 | 每个身份启动前，真实运行时绑定在启动记录中核对 | 两个正式入口字节一致；b2、b3 用原入口。在允许的身份、路径与入口摘要差异外，任何数值配置变化须停止 | 原件和配置差异报告已保存，真实启动回执待产生。[C07][C08][C09][C10][C11] |
| I1、I2：首批位置和模型身份 | initial_state_record.json，schema、position、objects、training_mode 和 enforced | train_entry.py:549–605、722–725，首次正式 train 批次 | 首次 training_step 前 | r3 读入单一 run_start 对应的目录；判定器查 epoch 1、batch 0、global_step 0 以及四项身份/模式条件 | 由正式入口捕获。[C12][C13][C14] |
| I3：模型值与文件完整性 | initial_model_state.pt、逐项名称/类型/形状/设备/内容 SHA、聚合摘要、记录文件摘要、budget_log 与 initial_state_recorded 事件 | 首批钩子逐项复制到 CPU，before_save → 有界写入 → after_save，之后写记录和事件 | 参数更新前；不能从首个 epoch 检查点反推 | reader 从条目再算聚合摘要、从文件再算文件 SHA；judge 核查记录一致、事件唯一、两条预算记录及文件上限 | 由运行保存；CPU 排演覆核逻辑。[C12][C13][C14][C15] |
| I4：随机态 | Python、NumPy、torch、CUDA、loader generator 的前后摘要 | rng_digests 与 record_initial_state，在拷贝、写入前后采集 | 首批现场 | 五项齐全且记录前后相等。写记录过程扰动会停止；记录到首个前向之间的差异保留供判定 | 由运行保存，CUDA 部分尚无真实路径排演。[C12][C14][C06] |
| I5、I6：构建时与重建基准 | build_point 的 CPU 设备、条目摘要；各臂实测 param_bytes_sha256；11 月 22 日 verdict_AB.txt | fit 前构建摘要与首批记录一同保存；CL526 基准已存且由 judge 内部固定 SHA | 构建完至 fit 之前及首次前向前 | I5 核对 CPU 构建值；I6 用各臂参数摘要对重建。归档文件对重建的 SHA 差异仅记载，不进入 I6 | 构建点由运行保存，历史两条重建记录已核对。[C12][C16][C14][C17] |
| I7：首个前向 | initial_state_first_forward.json 与同名语义事件；模块名、位置、逐项和非持久缓冲区差异、与首批摘要的一致性 | train_entry.py:608–668 注册在实际子模块上的一次性 pre-hook；on_train_batch_end 检查已触发 | 第一次命中子模块、更新之前 | 核对 schema、位置、模块、两组差异为空、摘要、RNG 与事件中的记录 SHA；钩子缺失会令首批失败 | 由入口捕获；真实模型、GPU 上的同序排演缺口见 WALK W6。[C12][C14][C15] |
| I8、I9 及 X1 | CUDA allocator 计数；参数、持久和非持久缓冲区；两臂初始文件 SHA、条目及设备 | train_entry.py:501–549、549–668 的计数与两处状态快照；reader 分臂读 | 首批拷贝、保存和首个前向 | I8 各采样点为相等的非负计数；I9 同一 CUDA 设备；X1 跨臂比参数、条目、非持久缓冲区和状态文件 SHA。X1 仍要求文件 SHA 相等 | 由运行保存；两臂首批均存在后可完成 X1。[C12][C13][C14][C17] |
| E1、E2：初始化与数据次序 | run_events.jsonl 的 seeded、dataset_built、shuffle_trace；sample_manifest.jsonl | train_entry.py:771–794、916、1018 附近的数据构建、记录与冻结清单写入 | 播种、打乱与建集时 | v3/v2 与 smoke/M_Y 各自比对随机态、清单 SHA、样本数、shuffle 调用 | 由运行保存；区分字段缺失与实际值不同，查原始 B_EVENT。[C12][C18][C19][C20][C21] |
| E3、E4：每步数值与暴露 | step_log_rank0.jsonl、exposure_rank0.jsonl；K、首个差异行、最后 epoch 的 global_step | 正式 entry 的批次末记录及 entry_samples.py:194、198 起的样本索引写入 | 每个 batch；并发读只计换行结尾的完整行 | 同一前缀逐行比较；最终覆盖到末轮 global_step。M_Y 对至少一个成功 smoke 的首 64 行；未比较的备用身份查 watcher 的实际卡停原因 | 由运行保存；半行不算完成。[C12][C22][C18][C19][C20][C21][C05] |
| E5：所有 epoch 及发布身份 | checkpoint_complete 的 epoch、global_step、checkpoint_path 与 SHA，两侧文件内容、B_CK_SHA、B_CK、B_CK_DIFF_PATHS | entry_checkpoint.py:308–317 成功发布时登记；比较器逐轮按 lineage 取文件、验两侧 SHA，再逐项比较 | 每次 v3 发布后比对并留原输出；最终核验 1–100 | 核对两侧各轮各一条、身份正确、文件存在、两条 SHA match、路径符合登记、无 skip；显式核对已比较集合等于 1–100。单次阶段性 ALL_HOLD 不足以放行 M_Y | 由运行及外部只读比较保存；超过预算或内存不足记缺证。[C23][C18][C20][C02][C24][C06] |
| 启动检查、峰值及最终处置 | 成功 smoke 的完整步数、job.out 峰值、timing、停剩进程、终态、ALERT、watch_end；正式两臂各自 terminal | watcher stop_smoke、peak_and_steps、do_arm 和 main；正式作业自身完成后写 terminal | 进程退出之前或紧随其后；watch_end 时 M_Y 可仍在训练 | 峰值不存在、超过 16384 MiB 或进程未清空均阻止 M_Y；正式 job 最终状态单独采信。失败保留原身份和原始证据 | watcher 与 job 保存已有观测；真实进程停止顺序和超时分支的原位排演仍缺。[C05][C25][C26][C11] |

未决证据为 WALK 的 A–C 原位演练记录，以及未来各次现场观测。后者按运行顺序产生，不能作为今天已完成的检查。现有记录支持比较判决逻辑，不能据此报告模型结果。[C27][C15][C28][C29][C11]

```claims
C01 | sha | cl635_skills_release_active/ENVIRONMENT.md | 436ba76f569da16f8abee9f131e26aa4ca2516977e27e06d9ab05dad26da9d5f
C02 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C03 | sha | cl613_cl417_cl612_gate/ssh_log_pinned_cl613.py | fcafe586af381a24ddb8488fafdf40580b01eb95a52dfc9f5b0e2e609a028b8b
C04 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/installer_r2/install_watch5_241.sh | ce2a93552f3dedf067f68e9b48a58aa2a01645d716d06ea2efcbef1f9dc3fa6d
C05 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/watch_241_v5r2.py | 8708529e0483717c9a7a682f39553545a9abc59c6be83a96208c6ac1c9910f69
C06 | sha | cl613_cl417_cl612_gate/ANSWERS_CL417_CL612_QUESTIONS.md | fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d
C07 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 5d9d2904715733fe7f026404f9267a680c652263a573e868434e90aa7137687b
C08 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-my-s20261007-v3/start_241.sh | 3eaec84f11dc6d4c16799fba007cb0d05f101ef425e51bb56362072f38e4ad98
C09 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v3/start_241.sh | 18d8429f0a9b0e9f2a37e50ec9684a988d976706d3ef6f9299e8459699db7de3
C10 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v3/start_241.sh | 8f624b88818bd309617bebeea5ddff16b569f01eaca3f158487dd6d305ab4772
C11 | sha | cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C12 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C13 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/read_init_records_cl612_r3_241.sh | 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0
C14 | sha | cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
C15 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt | e12aa9297329d3ce3c5a8e566952f32d1176f24a4d1784543b307bf055cbd6cc
C16 | sha | cl417_exposure_retraining/checks/20261122_cl526/records/rebuild_01/verdict_AB.txt | 8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85
C17 | sha | cl613_cl417_cl612_gate/GATE_CL613_INIT_JUDGE_R3.md | 1bbcb7d5f3db077705d0ba225625087089017314ba78b2d44aa65e25882d4bfd
C18 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_v3v2_cl612_241.sh | b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393
C19 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_smoke_cl612_241.sh | d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972
C20 | sha | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py | f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196
C21 | sha | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_smoke_cl612_r2.py | 53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775
C22 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C23 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_checkpoint.py | c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400
C24 | sha | cl612_cl417_measured_init_refit/SUPPLEMENT_01_TO_CL612.md | 52c5c14ce4a468ecde99224322569163cf8e8b0a6468c558916febfcfb440643
C25 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C26 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/review_01/review_packages.md | 8084f64ef863261a271a2a0ce7080a950921329842636cb020bf31a9db7c5815
C27 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/watch5_local_03_check_output.txt | eb9d347c62bbe443d4e25d5a38c5e14d598daf0ccc74195e06a7d2af399a8260
C28 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/cmp_local_02_judge_output.txt | 1e8a0effd4a59160db959a0f09b2e3307a206aa1b31e88d371faeb5ef1b6e1ca
C29 | sha | cl417_exposure_retraining/checks/20261123_cl613/records/init_local_03_judge_output.txt | 2a777c48ed471ac211eae4f5506e27a18574a24c136824b92f97a14e20674a0b
```
