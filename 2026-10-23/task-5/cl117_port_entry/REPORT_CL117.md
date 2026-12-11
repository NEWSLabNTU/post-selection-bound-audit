# REPORT CL117：训练入口移植 rev11（本地实现 + 241 沙盒验证）

- PROMPT `PROMPT_CL117_port_entry_local.md` 1c9f61f18bc6a14869d5fad710e31f23f78625f5cd148ae7e080eed2851f677e（已核）；补充 `PROMPT_CL117_sandbox_addendum.md` 947f11e0eb209353d6264f1e184a823a3fe96574d296272c68c0660210ab4d1d（已核，冲突时以它为准）。
- 裁定：`RULINGS_2026-11-10_0100_port_choices.md` 05e5df10…（已核）；`RULINGS_2026-11-10_0109_sandbox.md` 实测 231f6f80d4a67d61d459450a1df79d6250bd58e7b8a4a8fb62476780cce58573。
- 批准语句：「批准 CL117：训练入口移植本地实现（rev11）」「批准 CL117 沙盒：自动执行（241 开发、243/139 只读）」。
- 自动执行期间的全部选择见 `DECISIONS.md`（D01–D08）。所有远程命令都经 `sandbox_tool\sandbox_ssh.py`（f4b5c649…，未改），记录在 `sandbox_log\`（#1–#33）。

## 1. 比对结论（只写事实）

**241 rev11 对 243 seed 1：第 1 步起不一致，字段为 loss_hex。**

- 123 步中：`loss_dtype` 123/123 相同，`lr_hex` 123/123 相同，每批样本下标 123/123 相同，每批样本身份 123/123 相同，`loss_hex` 0/123 相同（`COMPARE_SEG_a01.md`、`.json`）。
- 第 1 步：241 `bb2db945`（float32 小端 5925.71630859375），243 `6f2db945`（5925.67919921875）。第 123 步：`26c1f0c5` 对 `ffcdf3c5`。
- 曝光文件 123 行与 seed 1 逐字节相同（6e80e99d…）；241 的 sample_manifest 前 15,744 行与 seed 1 的前 15,744 行逐字节相同（60a5a8a6…）。
- 241 同机两次（a01、a02）：**前 123 步逐字节一致**（`COMPARE_SEG_a01_vs_a02.md`；两次步记录整文件 SHA 都是 99554fc0…，初始权重文件都是 d19ee90c…）。

## 2. 交付物

| 交付 | 文件 |
|---|---|
| P1 | `PORT_DESIGN.md`（由 `make_port_design.py` 生成：158 行逐行归类 a 28 / c 28 / d 2 / e 100；(b) 作用于 file_list.pkl 内 h5_path；0 行无法归类） |
| P2 | `rev11\src\`（13 个入口文件 + 5 个未改的辅助文件）、`rev11\RUN_CONFIG_TEMPLATE_v2.json`（由 rev11 `entry_config.py --write-template` 重新生成）、`REV11_CHANGES_FROM_REV10.md`、`DIFF_rev10_to_rev11.diff` |
| P3 | `make_payload_rev11.py` → `p_seg_241.json`（a01）、`p_seg_241_a02.json`（a02，同规则只换目录）、`formal_template_rev11.json` |
| P4 | `rev11\tests\test_cl117_port.py`、`rev11\tests\cl117_seed_driver.py`；测试记录在 `test_results\` |
| P5（按补充文件改为实际运行） | `sandbox\seg_tool.py`、`sandbox\make_sandbox_scripts.py`、`sandbox\scripts_a01\`、`sandbox\scripts_a02\`、`sandbox\diag_init.py`、`sandbox\scripts_diag\`；`compare_seg.py`；243 读取用包装器单条只读命令（第 6 节） |
| 证据 | `evidence\seed1_steps\`、`evidence\seg241_a01\`、`evidence\seg241_a02\`、`COMPARE_SEG_a01.*`、`COMPARE_SEG_a01_vs_a02.*`、`evidence\cl118_status.txt` |
| 记录 | `DECISIONS.md`、`sandbox_log\`（完整）、`DELIVERY_MANIFEST_CL117.sha256` |

### rev11 最终入口文件 SHA256（13 个，即 241 上运行的字节）

| 文件 | SHA256 | 相对 rev10 |
|---|---|---|
| entry_budget.py | 98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219 | 改 |
| entry_checkpoint.py | c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400 | 同 |
| entry_config.py | b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d | 改 |
| entry_determinism.py | 62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e | 同 |
| entry_env.py | 9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9 | 同 |
| entry_launcher.py | efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884 | 同 |
| entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c | 同 |
| entry_lr_adapter.py | eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0 | 同 |
| entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd | 改 |
| entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9 | 同 |
| entry_verification.py | 69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be | 同 |
| lineage_check.py | 71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66 | 同 |
| train_entry.py | a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592 | 改 |

沙盒运行中没有修改 rev11（REV11_CHANGES 第 4 节）。

## 3. 测试结果（本地，Windows，Python 3.9.13 / numpy 2.0.2 / torch 2.8.0+cpu；scratchpad 镜像运行，见 D02）

| 测试 | 结果 | 记录 |
|---|---|---|
| 改动前：rev10 原套件跑 rev10 | 643 项 OK，跳过 12 | `test_results\baseline_rev10.txt` |
| rev10 原套件 + 新测试跑 rev11（第一次，测试未调整） | 666 项，4 项失败（全为版本钉子测试，D05） | `test_results\full_rev11_run1.txt` |
| rev10 原套件 + 新测试跑 rev11（4 项测试按 D05 调整后） | 666 项 OK，跳过 12（与 rev10 基线相同的 12 项跳过） | `test_results\full_rev11_run2.txt` |
| 其中 P4 新测试 `test_cl117_port`（1 映射 6 项、2 本地预算 8 项、3 data_order_seed 3 项、4 环境例外 3 项、GPU bus 3 项） | 23 项 OK | `test_results\cl117_port_tests.txt` |

P4 第 3 项用 `cl117_seed_driver.py` 在同一夹具上分别跑 rev10 入口（只读引用 rev10 原目录）与 rev11 入口：data_order_seed = seed 时 manifest、shuffle 记录、步记录、曝光、事件种类、`np.random.seed` 调用序列全部相同；= 20261007 时 manifest 顺序不同、两次运行彼此相同、`np.random.seed` 多一次且只多 20261007；缺字段 → 退出码 2 / `required field missing`。

## 4. 241 沙盒执行记录

| 步 | sandbox_log | 结果 |
|---|---|---|
| 部署 a01（13 个入口文件、seg_tool、payload） | #5 | 远端 sha256sum 与本地一致 |
| 冻结输入 | #6 | 0001 根 15,772 键；file_list.pkl SHA 与绑定值一致；行内 h5_path 全是 243 原路径；生成的 manifest 与 241 上 CL107 冻结 manifest 的 0001 行逐字节相同 |
| 环境检查（目标解释器、正常 site、PYTHONPATH） | #7 | 例外表 5/5 匹配，0 未匹配，0 未用，0 SHA 问题；路由文件 SHA 全同 |
| 运行 a01（GPU1 `00000000:04:00.0`，used 19 MiB、0 计算进程） | #8–#11 | 入口 PID 3095228，退出码 0，`finished`，123 步；`gpu_bus_checked` 一致；`h5_path_map` 15,772 条全映射，0 剩旧前缀；本地预算 `LOCAL_SETTLED`，用 27,750,400 B |
| 取回 a01 文件 | #12–#20 | `evidence\seg241_a01\`，本地 SHA 与远端一致 |
| 初始权重诊断 | #21 | 见第 5 节 |
| a02（同代码，重复） | #22–#31 | 入口 PID 3279264，退出码 0，与 a01 逐字节一致 |
| 写入清单 | #32 | 见下 |

241 上写入过的全部路径：只在 `/mnt/evo/thsxw/cl117_dev/` 下（`code/rev11_a01`、`code/rev11_a02`、`payload/`、`runtime/seg_a01`、`runtime/seg_a02`、`diag/init_01`），共 79 个文件、28 个目录，`du -sb` 87,447,346 B（完整清单 `sandbox_log\0032_10.4.42.241\stdout.txt`）。没有删除任何东西；两个入口进程均已自行结束；没有碰其他进程；GPU0 上他人的进程（PID 605225）未触碰；运行期间 /mnt/evo 可用空间 511.8 GB → 471.2 GB（他人写入），始终高于 50 GB。

## 5. 只读诊断（不改任何数值设置）

1. 相同：三个 RNG 的 seeded 哈希（numpy 6bf926f1…、python 13250fd3…、torch 6df337fc…）、shuffle 前后 numpy 状态（6bf926f1… → 8dc12bea…）、样本下标与身份、cuDNN 91900、torch CUDA 12.8、Lightning 解析出的 trainer/optimizer/sampler 记录，都与 seed 1 的 run_events 相同。
2. 不同：GPU 驱动（243：CL107 证据中 nvidia-smi 为 580.105.08 / CUDA 13.0；241：610.57.04 / 13.3）；CPU（241：Intel Core Ultra 7 270K Plus，torch 分派 AVX2；243 的 CPU 型号本地证据中没有，未去 243 读，D06）。
3. 初始权重：243 上此前全部 segment 运行（T7、T8、r5w、wk_r2）保存的 `initial_model_state.pt` 都是 `85e6b420…`；241 a01、a02 都是 `d19ee90c…`。241 上按入口顺序单独重建模型：有/无 CUDA 初始化、`ATEN_CPU_CAPABILITY=avx2` 都得 `d19ee90c…`；`ATEN_CPU_CAPABILITY=default` 得 `8ee995c7…`。即同一种子、同一代码下初始权重随 CPU 指令集分派而变；241 上没有任何一种分派得到 `85e6b420…`。
4. 因此本次 241 运行与 seed 1 不是从同一组初始权重开始的；"GPU 前向/反向在两台机器上是否逐位相同"这一问，本次比对**无法回答**。seed 1 本身的初始权重文件不存在（formal 流程不保存），`85e6b420…` 是同代码路径下 243 其他运行的值。

## 6. 243 只读读取（seed 1）

- 路径出处：本地 `cl107_formal_v3\evidence\formal\status_read_01\attempt_01\files\FILE_NAME_MAP.json`（run 目录 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/runs/067089d59cd14d7d871774d6019af63a`）。
- sandbox_log #1：`ls -la`、三个 `head | sha256sum`、`sha256sum sample_manifest.jsonl`（3ffda6be…，= seed 1 `dataset_built` 事件的 manifest SHA）、`stat`。#2–#4：`head -n 123 step_log_rank0.jsonl`、`head -n 123 exposure_rank0.jsonl`、`head -n 15744 sample_manifest.jsonl`。只用 ls/head/sha256sum/stat/date；没碰进程，没写入。
- 存为 `evidence\seed1_steps\`：步记录 123 行 edcfaa4e…、曝光 123 行 6e80e99d…、manifest 15,744 行 60a5a8a6…；三者与服务器端 `sha256sum` 输出一致，前两者也与本地 CL107 状态读取 #1 的副本前 123 行一致。

## 7. 139 只读读取（CL118 状态）

sandbox_log #33（只读：`date`、`cat STATUS`、`tail -n 30 events.log`、`df -B1 /mnt/wd`），原文存 `evidence\cl118_status.txt`。139 时钟 2026-11-10T01:36:20+08:00：

- `STATUS`：`RUNNING`。
- `events.log`：START pid=1865359（00:23:49）；env 00:23:49 → 01:22:17 rc=0；repos/MetaDrive → 01:24:01 rc=0；repos/ScenarioNet → 01:24:28 rc=0；UniTraj 源码 → 01:25:43 rc=0；code/task_CL107_formal_v3 → 01:26:07 rc=0；01:26:07 BEGIN `data/h5_trainorder/train-s02-batch-0001-autobot-full`（尚无 END）。
- `/mnt/wd`：可用 3,323,705,544,704 B（44% 已用）。

## 8. 归入 (d) 的偏离清单（供登记）

1. 账本端点 `ledger_endpoint` 与测试申请 `test_application`：本地预算模式下显式 null，不连账本、不做阶段/申请算术（PORT_DESIGN 第 1 节第 4、12 类行；第 4 节）。
2. 全局 4 TB 地板 → 本地 `free_floor_bytes`：241 取 50,000,000,000 B（依据：CL116 在同一 /mnt/evo 的守护阈值；补充文件也以 50 GB 为停写线）；配额 `quota_bytes` = 4,294,967,296 B（= seed 1 正式运行的预占）。
3. 他人在途写入不计（`inflight` = 0），没有跨进程的预占记录。
4. 失败时不留 HELD：`LOCAL_FAILED`，根原样保留，无 close_held 流程。
5. `formal_stage_cap_bytes` 与 formal 申请中的阶段额度只做文件一致性核对，目标机上无账本执行。
6. 恢复流程的父根账本状态核对（`load_parents` → `backend.status`）在本地模式下跳过。
7. job 侧 `ledger_problems`、`ledger_after`、`remote_formal_start.check_ledger` 在目标机无对应物（formal 作业需另做，未决）。

另：241 分段运行配置自身的偏离（不属 P1 的 243 绑定）：`run_phase` 用 `server_test`（formal 分支只跑 train/resume）；`output_dir`/`write_domain` 用相对路径（D03）；`segment.max_epochs` 1、样本下标 0–15,743。

## 9. 未决事项

1. 跨机初始权重：要在另一台机器上逐位复现 seed 1（或让种子 2、3 与 seed 1 可比），需要先裁定初始权重的来源（例如在同指令集的 CPU 上生成，或由文件加载并绑定 SHA）；本任务不做选择。243 的 CPU 型号未读。
2. GPU 部分的跨机逐位可复现性：需在初始权重相同的前提下另测。
3. D2（种子 2、3 是否共用 seed 1 的数据顺序）未裁定；`formal_template_rev11.json` 中 `data_order_seed`、`host`、GPU 字段为 null。
4. 目标机 formal 作业：`job_formal.py` 的账本核对与"seeded 与 shuffle 前 numpy 状态相等"核对需要无账本、随 D2 的版本。
5. formal 目标机目录名不得含 `dev`/`val`/`validation` 路径段（D03）。
6. rev11 的 `binding_config_sha256` 覆盖新字段，与 rev10 不同；跨入口恢复需另批。
7. `check_gpu_bus` 依赖 torch 设备属性中的 PCI id：241（torch 2.11.0+cu128）实测可读并一致；其他主机未测。
8. 补充文件取代了原 P5 的"用会读空 stdin 的假命令做本地测试"：工具改为在沙盒真实运行，远端每个解释器调用都读 `/dev/null` 或显式 here-document。
