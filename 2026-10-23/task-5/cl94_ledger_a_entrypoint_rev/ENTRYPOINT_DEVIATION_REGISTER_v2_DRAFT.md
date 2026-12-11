# 入口偏离登记 v2（CL v0.94；DRAFT_NOT_FROZEN）

基础：`cl89_training_entrypoint\ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md`（153c3cd77614d2568a9920336b86257906e6945f40b2983f06d3c2795fa79b34）。**v1 中未在下面提到的条目保持不变，原件保留。** 登记不等于批准。上游基准仍是 `train.py`（服务器 0deb418f…，CL92 L61），没有修改任何上游文件。

## 1. 对 v1 的修改

| # | 项目 | v1 | v2 | 依据 |
|---|---|---|---|---|
| 2 | 数据加载分支 | 读路径前置检查 | 增加 `check_read_binding`：打开的文件、产物身份、验收依据、字节 SHA 连起来；实际哈希 H5（每根一次全文件读取，正式规模下有时间代价） | 23:14 第 5 点 |
| 4 | 日志 | `none` / `csv` | **只接受 `none`。** Lightning 的 `CSVLogger` 不走受控写路径。这收窄了待裁定字段的选项，见 §3 问题 2 | 23:14 第 2 点 |
| 5 | checkpoint | 理由写「`ModelCheckpoint` 要覆盖私有方法」 | 理由收窄：为把这些步骤放在同一受控流程内而选用，**不主张 `ModelCheckpoint` 做不到**；构建后核 `trainer.checkpoint_callbacks` 只含发布器 | 23:14 第 4 点 |
| 7 | 输出目录 | 多次运行共用 `output_dir` | 一个运行身份一个新根；根已存在即拒绝 | 23:14 第 1 点 |
| 11 | 运行时配置覆盖 | — | 增加 `accumulate_grad_batches`、`default_root_dir`（在根内） | 13:38 第 3 点；4.1 |
| 12 | 每 epoch 批数上限 | `segment` 用样本子集 | 测试阶段的 `resume` 同样用样本子集与段长，否则恢复运行会跑满 100 epoch | T5、T6 |
| D-20 | 恢复绑定 | 除输出路径外全部 | 再排除运行身份、预算字段、测试申请、父根、核验根、规则版本、覆盖声明、入口代码 SHA、段长与比对点。恢复本来就要换这些。**排除段长是为 T5 能「停在 k、再恢复」；hash 组成仍待裁定** | 23:20；T5 |
| D-21 | 写入硬限 | 限 checkpoint | `initial_model_state.pt` 同样过闸 | 23:14 第 2 点 |
| D-22 | 调度器对齐 | 「丢了调度器步」口径 | 实际状态与入口预期不符即停并查原因，不预设哪边错，不预批补 step。步日志新增完整调度器状态 | 23:14 第 3 点 |
| D-26 | 额外输出 | 走普通文件 | 全部走受控路径。新增 `reservation.json`、`verification_records.jsonl`；步日志每步增加调度器状态，体积随之增加 | 4.1、4.3 |

## 2. 新增

| # | 项目 | 机制 | 依据 | 仍待裁定 |
|---|---|---|---|---|
| D-27 | 启动器 | `entry_launcher.py`：解释器启动前设置或校验点名变量；校验解释器、入口代码、四个 `.pth`；`-B`、正常 site；POSIX 用 `execve` | 13:20 第 4 点；13:38 第 2 点 | `required_process_env` 名单与取值；解释器路径 |
| D-28 | 入口首行登记 | `train_entry.py` 第一条语句 `entry_env`；与启动器记录比对，不符退出码 8 | 同上 | — |
| D-29 | 实际导入登记 | `entry_env.py` `import_report` | 13:20 第 1 点 | `bound_import_sha256` |
| D-30 | 运行阶段字段 | `run_phase`：`server_test` 要 L、S 且 F 字段须保持待定；`formal` 一律拒绝 | 13:38；§2 | 正式阶段何时开放 |
| D-31 | 测试申请绑定 | `test_application`：入口核身份、根、预占、四项子预留、硬限、GPU ID 与申请行一致 | 13:38 第 1 点；附言一 | 申请内容 |
| D-32 | 账本接口 | `entry_ledger.py`，无 `extend` | 23:14 第 1 点；13:38 第 1 点 | 部署 |
| D-33 | 核验记录 | `entry_verification.py`；恢复运行在新根内对父链逐行核验并追加 | 23:20、23:24、23:36 | 规则版本 `cl94-crossroot-v1` 的批准；见 §3 问题 3 |
| D-34 | 停止点 | `--stop-after imports / trainer / data`，只限 segment | T1、T2、T3 | 提示未列名，为测试组可执行而加，见 §3 问题 1 |
| D-35 | `precision` 回读 | `trainer.precision` 与申请值不符即停 | §2 | 取值；解析链证据 |
| D-36 | 第四项子预留 | `budget_verification_reserve_bytes` | 提示 §2「四项子预留」；见 §3 问题 4 | 数值 |
| D-37 | 调用签名 | `load_checkpoint` 接受 `weights_only` 且总是完整加载，因为 RNG 状态需要。同 SHA `trainer.py` 第 1046 行传这个参数；实际传递路径未读（`checkpoint_connector.py` 无同 SHA 副本） | T5 | 由 T5 判定 |

## 3. 实现中作出、请审阅的决定

1. **`--stop-after`（D-34）。** 提示没有列，但计划的 T1「无数据读取」、T2「走到 fit 之前」在 CL89 入口上没有停止点，不加就无法按计划执行。T1 不写、不预占；T2、T3 各走一次正常预占与结算。
2. **`logger` 只留 `none`（#4）。** 不是替用户取值，字段仍待写；但现在只有一个可选值。若要日志器，须另写走受控路径的实现。
3. **核验记录由恢复运行自己写入新根。** 裁定也允许独立的核验任务（须有自己的写域与预算），本实现只提供恢复运行这一条路径；已有记录时不再写新记录，避免自造分叉。父链有 k 行就写 k 条、哈希 k 个文件。
4. **「四项子预留」取 日志、恢复副本、失败留存、核验记录。** CL89 只有前三项加硬限，提示写「四项子预留与 `budget_save_hard_limit_bytes`」，第四项原文未点名。按提示 §3 的覆盖清单选核验记录。若原意是别的，只改字段名与一处计算。
5. **版本字符串冲突只登记、不自动停。** SHA 与绑定不符才停（退出码 2）。版本属性与元数据的缺失或冲突写入 `import_report`，由 T1 判据「如实记录并停」在执行时判断。
6. **进程外的 `hold` / `close_held` 工具未写。** 属于服务器操作，提示要求不写可执行部署脚本；计划写明步骤。D0 / T-pack 申请前要补。

## 4. 未满足或未覆盖（如实登记）

- **`.pth` 先于入口首行执行。** 13:38 已接受。启动器的环境约束先于它们生效，但入口首行的登记晚于它们，这部分改不掉。首行记录 `heavy_modules_at_first_line` 与 `pth_modules_at_first_line`，不声称副作用安全。
- **`load_runtime` 前的 import。** 入口文件本身与 `entry_*` 模块在首行之后 import，均为标准库或本任务文件；静态测试只覆盖启动器、`entry_env`、`entry_determinism` 的 import 清单，其余由 `test_entry_alone_refuses_where_launcher_required` 以进程结果核对（拒绝时 torch、numpy、Lightning 均未载入）。
- **其他写入者。** 同盘其他进程只能靠全局复查发现。
- **stdout / stderr。** 不在预占内，由启动方捕获。
- **多卡。** 受控文件未按 rank 分流；测试阶段单 GPU。正式若用 DDP 须另核（F）。
- **`RESUME_STATE_PLAN.md`（CL89）。** 仍引用 2.1.4 行号，未随本任务改写；代码注释已改引同 SHA 2.6.6（`trainer.py` 第 1046 行、`fit_loop.py` 第 276、482–491 行）。恢复状态的逐项方式未变，跨根部分以本登记与 `LEDGER_ADAPTATION_PLAN_A.md` 为准。
