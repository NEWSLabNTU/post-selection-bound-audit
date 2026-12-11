# CL213 启动阶段报告

阶段状态：两个正式运行已进入优化，第三颗排队接续；不是三颗训练完成报告。未评估、未读取评估分片、未连接 243、未动他人进程。

## 派发与时间戳门

CL213 brief SHA：b63432971bcebe38f252dc7815d5a687ec78bb3f064fa1dfbbd903e0a8d9d0a9。冻结版与补充 01/02、CL211 报告均与派发 SHA 相同。第 16 次推送 commit：34e9cc727c847c69d510b8d4e08fa3e78e180e4f，2026-11-15T17:10:30+08:00；本地 HEAD=origin/main，重新克隆 push16 清单 11/11 哈希通过。所有 WOMD 优化均在此前置门通过后开始。

已撤回的 16:59 GPU 优先裁定位于 quarantine_unknown_origin，不作为自行暂停或续训依据。调度器从不写停止请求，也不自动续训；rev11 受控停止及显式 checkpoint 恢复机制原样保留。

## 训练前原生读取门

使用 rev11 的 resolve_model_config/check_read_layout/load_autobot_route/build_data 构建 100 根完整数据集；原生 check_read_binding 实际校验每根 H5 与 file_list 的 SHA。样本数 486484；身份清单 SHA：9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c，与 CL211 完全一致；数据门耗时 327.855276 s。data_order_seed 保持正式参考配置原值 20261008，100 根按分片升序。

运行目录的 TMPDIR/MPLCONFIGDIR/XDG_CACHE_HOME/TORCH_HOME 均显式设到各自 runtime 下。输出在 /home/thsxw/womd_training/cl213，各运行预算照 CL129 为 4 GiB、输出盘剩余下限 150 GB；启动前 /home 剩余约 5.94 TB。没有套用数据处理阶段的 70 GB 阈值到正式训练预算。

## 64 步独立重复性

种子 20261006、同卡 GPU1、两个独立进程；rev11 segment 模式从同一完整数据集的前 8192 个顺序索引取 64 个 batch（batch 128，train_shuffle=False），短段 1 epoch，不改变正式 max_epochs=100。

结果 PASS：64/64 个未取整 loss 的 dtype 与原始字节完全一致；第 64 步 checkpoint 中 123/123 个 state_dict 张量（含参数与缓冲区）的 dtype、形状、原始字节完全一致。不同 loss 步数 0，不同张量数 0。loss_hex 串 SHA：978044febc327eb5a07404c941d27617851b7057c96daa5633d6756f4cf15400。

短段输出只在 short_a/short_b，未作为正式训练的恢复来源。每个独立进程按原生入口重新校验约 333 GB 缓存；这是短段总耗时主要部分。两次退出码均 0；完整比较结果见 short_repeat_result.json。

## 正式启动

每颗单卡、batch=128、accumulate=1、100 epoch、3801 步/epoch，总目标 380100 优化步。float32_matmul_precision=medium，precision=32-true，learning_rate=0.00075，严格确定性和全部模型/优化器/scheduler 参数保持原值。rev11 13 个入口文件的字节 SHA 全部与正式参考配置一致。

| 种子 | 卡 | 启动登记时间（+08:00） | 作业 PID | 训练 PID | 首次检查 |
|---|---:|---|---:|---:|---|
| 20261006 | 0 | 2026-11-15T17:40:16.234266+08:00 | 182535 | 182999 | 2026-11-15T17:49:53.386613+08:00：epoch 1，global_step 819，无终态异常 |
| 20261007 | 1 | 2026-11-15T17:45:17.455400+08:00 | 357859 | 357949 | 2026-11-15T17:54:52.754871+08:00：epoch 1，global_step 531，无终态异常 |
| 20261008 | 待前一颗完成后，使用释放的同一张卡 | 尚未启动 | — | — | 已在调度队列；不按 loss 或评估结果选卡/选 checkpoint |

调度进程 PID 180899。两个卡均满足 12 GiB 门，采取并行计划；第二颗在第一颗写出 WOMD 主链 run_start 后开始，保持 rev11 后续种子的来源绑定要求。第三颗只在某一颗成功完成 100 epoch、原 CL129 终态验收通过且卡剩余 ≥12 GiB 后启动。不会重跑异常种子。第 3 颗的最终 GPU 绑定、配置 SHA 与 PID 在实际启动阶段报告；当前不将计划标为已启动。

## 启动时同卡进程

### 种子 20261006，GPU0

```text
|    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    0   N/A  N/A          561966      C   ...nv/sf_server_cu128/bin/python       7384MiB |
|    0   N/A  N/A         2843030      G   ...Linux/CarlaUE4-Linux-Shipping          6MiB |
|    0   N/A  N/A         2843032      G   ...Linux/CarlaUE4-Linux-Shipping          6MiB |
|    0   N/A  N/A         2843034    C+G   ...Linux/CarlaUE4-Linux-Shipping       2872MiB |
|    0   N/A  N/A         2843036    C+G   ...Linux/CarlaUE4-Linux-Shipping       3258MiB |
```
### 种子 20261007，GPU1

```text
|    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
|    1   N/A  N/A         2843030    C+G   ...Linux/CarlaUE4-Linux-Shipping       2847MiB |
|    1   N/A  N/A         2843032    C+G   ...Linux/CarlaUE4-Linux-Shipping       3129MiB |
```

同卡任务只记录，不发送信号。启动器对同账号其他任务放行，但保留卡绑定错误、未知归属、MPS 和本次训练结束后残留进程的拒绝检查。12 GiB 边界、低于边界、同账号共卡和本次残留拒绝的隔离检查通过（gpu_gate_test_result.txt）。

## 配置差异与 CHANGES

详见 CHANGES.md、DIFF_job_formal_local.diff、CONFIG_DIFF_20261006.json、CONFIG_DIFF_20261007.json。每项差异均列出完整 before/after；实际入口生成配置的值与准备阶段差异清单逐项一致。下表是字段级总览：

| 字段 | 原配置 → WOMD；依据 |
|---|---|
| train_roots | 20 个 nuPlan 根 → 100 个 cache_v2 根；每根 cap=实际样本数、starting_frame=0；数据路径授权 |
| cache_path | nuPlan data → /mnt/evo/thsxw/womd_train；上述数据布局派生 |
| frozen_h_manifest / frozen_root_record | 旧 nuPlan SHA 与来源 → CL211 WOMD 身份及接受依据；删除 nuPlan 绑定要求 |
| h5_path_map | 243→241 前缀映射 → null；WOMD 原生绝对路径已指向本机 |
| seed / required_process_env.PYTHONHASHSEED | 20261008 → 各登记种子；其余严格确定性环境保留 |
| run_identity / exp_name / output_dir / write_domain | 各 WOMD 运行身份与独立输出路径 |
| formal_run_application / controlled_stop | 相同预算、epoch 与停止规则，绑定各运行自己的申请/control 路径 |
| first_seed_lineage_sha256 | 删除 nuPlan 种子 1 快照；首颗 null，后续颗绑定本次 WOMD 种子 1 run_start 主链快照（rev11 原样要求） |
| gpu_bus_id / required_process_env.CUDA_VISIBLE_DEVICES | 单卡 logical [0] 不变；按 CL213 物理卡选择绑定 |

其余逐键相同。特别核对 batch、学习率、precision、matmul precision、max_epochs、累积、data_order_seed、workers、local_budget、entry_code_sha256、bound_source_sha256 均保持原值。种子 3 使用同一生成规则，正式配置在接续卡确定后生成并在启动前进行同样的逐键/申请验证，不允许新增训练参数差异。

旧 nuPlan 主链和跨机器步记录不再读取。为了不修改 rev11 核心，种子 2 绑定本次 WOMD 种子 1 快照 SHA 0aca79c7a419516a65aa230ae0d5f6a3093fe759eeef8b9105a8739d6bc1f722，副本位于其 frozen/womd_first_seed_lineage_snapshot.jsonl；只提供运行来源，不做跨种子 loss 比较或筛选。

## 实际配置 SHA

- 20261006：`12fd5422b9c3a1c450eb5a412bae2556aa932357229d0a633dd7c07eeaefb041`，远端 `/home/thsxw/womd_training/cl213/womd-s20261006-v1/configs/womd-s20261006-v1.json`。
- 20261007：`7c74dd7588fea39764341149a02c04900e812e712db1a318403f84d5a36f6fe0`，远端 `/home/thsxw/womd_training/cl213/womd-s20261007-v1/configs/womd-s20261007-v1.json`。

## 未完成项与后续

当前两颗均在第一个 epoch，尚无正式 epoch checkpoint；不能给出最终 checkpoint SHA 或训练完成结论。每 epoch 按原生顺序保存、复核 SHA、写 lineage；100 epoch 后取最后一个。运行脱离 SSH，VPN 断开不影响训练；没有因本地输出编码问题重连或重启训练。

首次约十分钟检查已完成；后续只读进度检查不超过每小时一次。实际 GPU 启动时的 nvidia-smi 与各运行的原 CL129 Sampler 持续留证。任何异常种子停止并报告，不自动重跑；暂停/续训只依据用户后续明确指令。
