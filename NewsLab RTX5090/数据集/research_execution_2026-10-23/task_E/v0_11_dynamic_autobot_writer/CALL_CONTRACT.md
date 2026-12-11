# E 动态 AutoBot 样本 writer 调用契约 v0.11

入口：`code/run_dynamic_autobot_sample.py`。只供 D 的隔离集成调用；正式续跑、Wayformer、全量 H5、训练均未授权。服务器真实测试尚未运行。

```text
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B DEPLOYED_E/code/run_dynamic_autobot_sample.py --plan ACTUAL_PLAN.json --plan-sha256 FULL_SHA256 --batch-id FROZEN_BATCH_ID --reservation-token TOKEN
```

这是实际 writer 的唯一入口；隔离验收也调用同一部署文件。没有 mock writer 参数、自动重试、自动选样或自动追加额度。D 必须捕获真实进程退出码和最后一行 JSON；不能只检查 JSON 内的 PASS。D 在任何服务器工作前完成 nvidia-smi 预检，总体协调 C/D/writer 并发，writer 单进程、单 worker、内部线程 1，GPU 屏蔽。

## 输入与代码绑定

从 `config/runtime_plan.template.json` 生成具体计划，D 指定要运行的既定 batch。`formal_plan` 必须是字节不变的 D v0.24 MACHINE_PLAN_V0_24.json，SHA256 `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`。运行计划的 `sample`、`a_targets`、`identities` 和 `models.autobot` 的 SHA 必须与该 batch 的正式绑定一致；只允许重定位路径。

每个 batch 保留上述四个绑定，补充以下真实运行结果：

- `model_window_frames=81`、`writer_output_root`（全新输出目录，父目录已存在）。
- `scene_manifest={path,sha256}`：完整批次的场景 manifest；每行含 recording_id、actual_anchor_timestamp_us、物理场景 path 和 sha256。
- `conversion_binding={path,sha256}`：样本无 start_token 时必填，沿用 D `task-d-train-c-bound-v0.1` 的完整 rows。检查 anchor token、model timestamp hash 和 A 目标列表。
- `scenario_root`、`dataset_mapping={path,sha256}`：原生 ScenarioNet 根目录及 dataset_mapping.pkl。映射必须实际指向 manifest 的相同文件。writer 仅将冻结样本场景交给原生预处理，不改变场景、目标或名单。
- `logical_limit_bytes` 和 `reservation_bytes`：使用下述公式计算并登记。writer 会重算核对。

`read_config` 绑定本包 `config/autobot_read_config.json`，SHA256 `c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103`；全部字段必须与实际 CONFIG 相等。`code_sha256` 从 HANDOFF 的完整六文件对象复制。部署 UniTraj 沿用 D v0.12 的路径、commit 与显式 worker patch；D 填入并绑定实际 AutoBot 源文件 SHA，禁止换成测试实现。

隔离根必须位于 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation`；预算账路径、Unix socket、输出目录必须在本次隔离根内。计划仅接受 `REAL_SNAPSHOT_ISOLATION`，全部生产授权字段保持 false。D 负责启动已有 C 隔离服务、预占 `autobot_h5` 阶段，并保证 token 归属该新输出根。E 不直接写 SQLite。

## 逻辑上限与预占

N 为 A 完整目标 ID 的精确数量；训练 ego 预期也由 A 定义，可以为 0。默认运行上限：

```text
H5_limit = N * 1,048,576 + 65,536
auxiliary_limit = 67,108,864
logical_limit = H5_limit + auxiliary_limit <= 2,147,483,648
reservation = ceil(logical_limit / 4,096) * 4,096 + 65,536
```

这些是本次隔离写入的工程额度，不是每目标成本估计或 pilot 上界。固定 numeric tensor 为每目标 666,867 B；其余字符串、HDF5 metadata、文件列表、日志和缓存会变化。若这些额度不足，真实运行失败并交 D/主会话处理，不削减样本、改变预处理或擅自提高额度。D 如需另设额度，须重新形成可核验计划和预占，不在本进程自动修改。

写前只把 **logical_limit** 传入 C `before_chunk`；其内部调用共享函数加一次块舍入与 64 KiB margin。不能把 reservation 再当 logical 传进去。

所有本次 H5、`.work/tmp/0.pkl`、临时目录、字体/XDG 缓存、native.log、file_list.pkl、checker 计划与证据、writer identity、gate_report 均位于同一个预占输出根，并由 C 的 tree_allocated_bytes 一并计费。原生 `process_data_chunk(0)` 未修改；唯一 I/O 接入改变是 HDF5 fileobj driver 使用限额包装器，逐次检查 seek 后写入的文件逻辑上限和已预占空间，数据字段与 native create_dataset 路径不变。HDF5 包装器的真实部署兼容性待 D 小集成验证。

库导入可能生成的辅助缓存使用该输出根内的 TMPDIR/MPLCONFIGDIR/XDG_CACHE_HOME；阶段检查与 commit 按整树实际占用记账，超限必须 HELD。辅助缓存的第三方写入没有声称获得逐字节拦截保证。D 捕获的进程 stdout/stderr 及控制器工作文件也必须在 D 的同一总账受控目录中，不能写入未登记位置。

## 结果与失败语义

| 进程退出码 | JSON 状态 | D 的处理 |
| --- | --- | --- |
| 0 | PASS，含真实 commit 回执 | 还需校验 checker_returncode=0、checker 完整证据和 plan/sample/code SHA，再交 C 批次门 |
| 1 | FAIL | writer 已尝试 hold；确认 HELD_CONFIRMED 或按 HELD_UNCONFIRMED_STOP_AND_RECONCILE 停止并核实 |
| 2 | PREFLIGHT_REJECTED | 未启动 writer；若 D 已预占 token，由 D 标 HELD，不自动关闭或重新派发 |
| 信号/非零且无有效 JSON | 结果不确定 | 停止后续派发，D 依据 PID/start ticks 与实际输出核对并保留预占；不可据缺少回执推断没有写入 |

checker 由同一 `unitraj_cu128` Python 独立执行未修改的 D v0.24 `corrected_target_gate.py`，其真实 returncode、stdout/stderr、checker plan SHA 均保留。训练目标逐三元组 count table 必须精确相等；每个样本独立验证 canonical `metadata.sdc_id`、轨迹对象与 81 帧状态；不要求每场景 ego 都是训练目标。

成功输出含 `0.h5`、`file_list.pkl`、`native.log`、`writer_identity.json`、`checker_plan.json`、`checker.stdout.json`、`checker.stderr`、`gate_report.json` 和保留的 `.work`。磁盘 gate_report 的状态是 CHECKER_PASS_PENDING_COMMIT；最终 commit 回执只在 stdout 返回，避免 commit 后修改已计费产物。失败时文件可能不完整，均保留，不删除、复用或关闭 HELD。

## 本地验证与剩余验收

本地逻辑测试覆盖动态数量、0 ego、独立 SDC 失败、缺失/重复/等量身份替换/未知 scenario、冻结计数表错误、C 一次舍入预占、失败文件保留、字节超限写前拒绝，以及 checker 实际子进程 exit 0/1。正式 20 批冻结样本与 A 逐目标表核对完成（564 锚点、17,312 目标、527 ego 训练目标）。未连接服务器，未写原生 H5。

D 的真实小集成仍需验证部署环境、fileobj driver、原生 AutoBot 输出、C 隔离账、checker 全体身份与 SDC 证据及失败 HELD。通过这些验收不等于获得生产续跑授权。
