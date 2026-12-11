# CL800 派发：植入信号对照的真实运行（v1.3 final2，冻结版 07）

级别 3 - 写错的代价是真实收益表被读了而读数不能用（解锁或配置绑错、恒等组在已读之后失败、阶段 3 前偷看了读数），这一轮只有一次；恢复途径是第 1 步与第 2 步都在读表之前、只读或只写新目录，任一核对不符即停，不花访问。
Action: truth-read [cl162.driver_planted，final2 包内]
写于 2026-11-30 11:06，审查方（CL739 线），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `D:\Codex\2026-10-23\task-5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP13_CL739.md` [C02] 的 Claude Code 会话；那个会话不在了就开新会话，先读本派发引的冻结记录与附页。

**发送条件**：负责人把本派发发出，即批准第 0–2 步与第 4–5 步。第 3 步（启动驱动、开始读真实表）另要负责人在执行会话里回一句“开始”，因为恒等组那一段要有人值守（附页 r6 第 4 节 [C06]）。

子代理与工作流可以用；子代理的结论不直接用，进交付的每一点由保存的脚本重算（观察值与期望值并列），交付附子代理工具调用的范围记录；子代理同样受核对纪律第 13 条与服务器安全约束。

## 0 本运行支撑的论文句子

固定流程在真实开发集收益上的位置（真实对零档）以及它能恢复多大的植入信号（kΔ 的最低恢复档），按补充说明 05 第 4 节的读数照报；07 第 3 节的恒等组读数照报。

## 1 依据（第 0 步：逐个按 SHA-256 核对，不符就停）

- 冻结与签字：07 冻结版 [C03]、设计页 r12 [C04]、冻结记录 r3 [C05]、审查方附页 r6 [C06]、负责人签字记录 [C07]、外部时间戳（CL798 推送，提交 66077c9525e50321e56360f8f3ed1b820bbe6d12）[C08]。补充说明 05 冻结版 [C09]。
- 部署包 final2 [C10] 与它的逐文件摘要 [C11]。
- 解锁文件 [C12]（审查方签发，原样复制到 241，复制后核 SHA）。
- 可行性记录 [C13]（两项策略第二族都“不可行”）。
- 走查 r8 [C14]、证据清单 r8 [C15]；05 的底表走查 [C16]。
- 首轮真实运行（CL231）的派发 [C17] 与报告 [C18]：启动方式、恒等参照目录都照它。
- 阶段 0 的签字输出 [C19]（`stage0.json`）。
- 先读冻结记录 r3 “真实运行的前提与必须遵守的事项”两节与附页 r6 全文，逐条照做。

## 2 科学约束（不可改）

1. 包、冻结的 07、冻结记录、解锁、可行性记录、配置里的科学参数，一个字节都不改。Δ 只用 3.1852250056378315。
2. 真实收益只经解锁进入；真实标签表、特征表、首轮输出不改、不覆盖。
3. 阶段 3 结束之前，不打开、不打印、不取回：驱动的 `driver/selection_record.json`、`driver/progress.log`、驱动的标准输出、`readout/`、任何组的 `out/`（含 `supp07_readings.json`、`report_P7.json`）与 `stdout.log`（补充说明 05 第 3 节 [C09]；冻结记录 r3 真实运行前提第 5 条 [C05]）。可以读的只有：进程列表、`/proc/uptime`、各组的 `STATUS.json`、恒等组的 `stderr.log`（只有步骤名与耗时）、`driver/state.json` 里各阶段有没有 `end` 键（用脚本只打印键是否存在，不打印其余字段）、驱动退出码文件、磁盘与显卡读数。
4. 驱动在跑时不改任何东西、不重启驱动、不手动补跑任何组；驱动对工程失败的重试由驱动自己按配置做（每组至多 3 次尝试，失败的尝试目录保留）。
5. 执行方不结束任何进程（SSH 包装器拒绝 kill [C20]，不得绕过）。附页 r6 第 4 节的情形只读发现、停下报告，由负责人手动结束组进程。

## 3 步骤

### 第 1 步：241 只读核对（一个只读脚本，经 SSH 包装器；不读任何标签数组）

把这些项的观察值与期望值并列打印，任一不符即停：
1. 首轮真实表 `/home/thsxw/cl131/cl183_seed1/table_real/HEADER.json` 的 SHA-256 等于解锁的 `label_header_sha256`；从 HEADER.json 的 `slices` 读出的三个 `header_sha256` 按顺序等于解锁的 `slice_header_sha256`（只读表头这一个 JSON 文件）。
2. 首轮恒等参照目录 `/home/thsxw/cl131/policy_real_cl231/runs/own/`：`actions/G_direct_s*.csv`、`actions/P_del_s*.csv`、`selection/G_direct_s*.json`、`selection/P_del_s*.json`（各 3 个，共 12 个）与 `report_P7.json`、`report_P8.json` 的 SHA-256，等于本机 `T5\cl231_policy_stage_real_run\results\runs\own\` 同名文件的 SHA-256（本机一侧由你的脚本算，不手抄）。
3. 对象编号表 `/home/thsxw/cl131/planted_signal_cl739/inputs/object_ids_cache.json` 的 SHA-256 等于补充 12 部署时 SSH #3259 stdout 里记的值 [C23]；留存门 `/home/thsxw/cl131/planted_signal_cl739/inputs/PUSH63_DONE.md` 的 SHA-256 等于演练配置 [C21] 的 `retention_gate_sha`（两个期望值都由你的脚本从原始文件读，不手抄）。特征表目录 `/home/thsxw/cl131/policy_pipeline_v1_0/features/` 存在。
4. 运行根目录 `/home/thsxw/cl131/planted_signal_cl739/real_v13/` 不存在；Python `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` 存在。
5. `df -h` 看根目录所在盘的空余（全部组约 70 组 × 每组约 59 MB，见底表走查 [C16]）；`nvidia-smi`；有无 MPS 守护进程（有即停）；本账号下有无 `cl162.run_planted`、`cl162.driver_planted`、`s07_watchdog` 进程（有即停）。

### 第 2 步：部署与配置（只写新目录 `real_v13/`；不读标签）

1. 建 `real_v13/`，传入 final2 包、解锁文件、冻结记录 r3；在 241 上核三者 SHA-256；把包解到 `real_v13/code/`，49 个文件逐个与 [C11] 相同。
2. 写真实配置 `real_v13/driver_real.json`。以补充 07 演练的配置 [C21] 为底，**只改**下列各项，其余键与值不变；改完把两份配置逐键差异打印出来交审查方：
   - `mode` = `real`；删去 `budgets` 与整个 `rehearsal`（驱动在真实模式下见到它们会拒绝）；
   - `root` = `/home/thsxw/cl131/planted_signal_cl739/real_v13/run`；`code_dir` = `.../real_v13/code`；`matched`、`stat_inference`、`feasibility_record`、`cost_levels_file`、`cost_sets_file` 指向 `real_v13/code/inputs/` 下同名文件；
   - `labels` = `/home/thsxw/cl131/cl183_seed1/table_real`；
   - 加 `unlock` = `.../real_v13/UNLOCK_CL739_PLANTED_v1.json`、`addendum05` = `.../real_v13/code/inputs/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md`、`freeze_record` = `.../real_v13/FREEZE_RECORD_v1_3_r3.md`；
   - `identity_reference` = `/home/thsxw/cl131/policy_real_cl231/runs/own`；`identity_reference_reports` 的 `P7`、`P8` 指向其中的 `report_P7.json`、`report_P8.json`；
   - 加 `stage0_expected_sha256` = 阶段 0 签字输出 [C19] 的 SHA-256（你的脚本从该文件算，不手抄）；
   - `parallel` 保持 2（三个阶段同一并排配置，补充说明 05 第 3 节 [C09]）。
3. 记下配置的 SHA-256。不另做合成预检（final2 已在 241 上按真实链方式验收，见冻结记录 r3）；用 `python -c` 读入配置、打印键清单，确认上面各键存在、`budgets` 与 `rehearsal` 不在。
4. 在本机开发集真值访问日志 [C22] 追加一条“开始前登记”：时间（读时钟）、任务 CL800、读取方 `cl162.run_planted`（经 `cl162.driver_planted`）、主机 241、运行根目录、解锁 SHA、表头 SHA、配置 SHA、目的“植入信号对照真实运行（补充说明 05、07）”，并写明每一组的每一次尝试各读一次真实表。

做完第 1、2 步停下报告，等负责人回“开始”。

### 第 3 步：启动（负责人回“开始”之后）

- 照首轮的方式脱离 SSH：`nohup setsid` 启动 `python -B -m cl162.driver_planted --config real_v13/driver_real.json`，工作目录 `real_v13/code`；外层用一个小包装把驱动的退出码写进 `real_v13/driver_rc.txt`，标准输出与标准错误写进 `real_v13/driver.stdout`、`real_v13/driver.stderr`（这两个文件阶段 3 前不读）。
- 启动脚本先定 SHA 再运行；启动后只读确认驱动进程在。

### 第 4 步：监视（只读）

- **恒等组那一段（附页 r6 第 4 节，有人值守）**：驱动先并排起两个恒等组（组名以 `F1_d00_` 开头，以 `STATUS.json` 为准；它们的 `stderr.log` 在 `run/groups/<组名>/try<NN>/` 下）。从启动到这两个组进程都退出为止，至多每 60 s 只读轮询一次，每次读 `/proc/uptime`、进程列表、两组的 `stderr.log`。若驱动在等卡、两组的 `STATUS.json` 迟迟不出现，告诉负责人，值守从两组真正启动时算起。照附页 r6 第 4 节的计时与两个触发条件判定；触发时停下报告（进程号、S 与报告时的读数、看门狗在不在、原始输出所在 SSH 记录），不结束任何进程。
- **其余时间**：至多每 30 分钟只读轮询一次：驱动进程在不在、`driver_rc.txt` 有没有、各组 `STATUS.json` 的 `outcome` 与尝试数、`state.json` 各阶段 `end` 键、磁盘空余。轮询的输出都留在 SSH 记录里。
- **访问日志**：每次轮询后，把新出现的组尝试（组名、尝试号、开始与结束时间、`outcome`）各记一行到 [C22]，标“读后登记”，并注明每次尝试读一次真实表。

### 第 5 步：驱动结束之后

- `driver_rc.txt` 为 0：把整个运行根目录里的 JSON、CSV、日志与文本（不含 `.npy` 数组）取回 `T5\cl800_cl739_real_run_dispatch\fetch\`，在 241 上与本机两边算 SHA-256 清单并比对。取回即是第一次读读数；在访问日志里记下第一次打开 `readout/readout.json` 与 `driver/selection_record.json` 的时间（补充说明 05 第 7 节要求保留）。
- 交付 `REPORT_CL800.md`：每一步的结果；全部组尝试的表（组名、尝试、`outcome`、时间、显卡）；`identity_check.json` 的 `all_same`；B 的决定（取自选择记录）；取回清单的 SHA。**不解读读数、不算任何新统计**，读数由审查方另读。

## 4 停下报告的情形

- 第 0–2 步任一核对不符；任一需要改包、改冻结文件、改解锁或改科学参数的情况。
- `driver_rc.txt` 出现且不为 0；驱动进程不在而没有 `driver_rc.txt`；某组 `outcome` 为 `oom`；磁盘空余低于 5 GB。
- 附页 r6 第 4 节的触发条件。
- 任何不确定是否碰到上面第 2 节约束的情形：停下问，不要猜。

## 5 授权

工程问题（SSH 断线重连、轮询脚本、取回脚本）在上面约束之内自己解决，事后列出；先 `nvidia-smi`；不碰其他用户的进程；不用 sudo；按核对纪律的停步类别停下。

## 6 核对纪律

原样适用 [C01]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP13_CL739.md | d82bf5018deeac27493ca019a3e1cb5a09d4c6bbed58d1e2e4d33aabe74f11de
C03 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r12.md | 31975e3d12aa1218f7ae6003f1b3bf8b338fd63e50d3ec0b5095cdb331284ecb
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C06 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C07 | sha | T5\cl798_cl739_v13_signature_push\SIGNATURE_2026-11-30_1050_CL739_V13_FREEZE.md | d5fbcda653169dc13adc5d3705ff835f1a45e01ece347bf9661cb8501fa9e152
C08 | sha | T5\cl798_cl739_v13_signature_push\REPORT_CL798_PUSH.md | 3794a23952025eb5196b07ab800cc1219a1ac60bbf65723ff669bc7e7251a8bf
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C10 | exec | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_FINAL2_FILE_SHA.txt | 1ee6babe824118bd815d90d90a2bfdb976490634cc3d9f80409963b7aa912d2a
C12 | sha | T5\cl800_cl739_real_run_dispatch\UNLOCK_CL739_PLANTED_v1.json | 30222c6c1f6d15d7956aa50f985ef2fc5bf89ec179814b90d9e5550ad1105ac8
C13 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
C14 | sha | T5\cl797_cl739_gate_cl796\WALK_ADDENDUM07_DELTA_20261130_r8.md | 2ad9e21121220e3aa339cc08ce134fcaf0373101172638b867b34e451bcee1a6
C15 | sha | T5\cl797_cl739_gate_cl796\EVIDENCE_ADDENDUM07_DELTA_20261130_r8.md | b0b8d91109cea959d905dab33bfc9adf6d0903b898f822d2f8eed76c785887a2
C16 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C17 | sha | T5\cl231_policy_stage_real_run\PROMPT_CL231_policy_stage_real_run.md | 2778cfc714ea0ff9780bb4bb3d6510f85784345b896f5407c9a6034cce8bd016
C18 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C19 | sha | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\stage0.json | cd3f2dae84e973ef4fe1f0deae4f6b541f0256d2c216f0e92381665304c3c60d
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 10 | contains "DENY = re.compile"
C21 | sha | T5\cl739_v1_3_and_stage0_dispatch\remote\driver_rehearsal_r3.json | cf06e7e23f85e0037847550d70b19208de3d977255382f63fecf7934a03bf61f
C22 | line | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md | 1 | contains "dev 真值访问记录"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\stdout.txt | 46 | contains "inputs/object_ids_cache.json"
```
