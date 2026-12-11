# CL v0.98 T7：配置生成规则（提议，未批准）

配置由作业在每次运行开始前生成，排他写入 `D/configs/<运行>.json`，0444。规则就是 `job_t7.py` 的 `run_config`，它和 `run_t7.py` 的 `base_fields`（共同字段）都在 stdin 绑定内。其余字段保持 `rev9\RUN_CONFIG_TEMPLATE_v2.json` 的值。`tests\test_run_t7.py` 从 `job_t7.py` 的文本里取出真实规则，生成配置并走真实的 rev9 配置检查，不另写一份规则。

## 1. 所有运行相同

| 字段 | 值 |
|---|---|
| `precision` | `32-true` |
| `float32_matmul_precision` | `medium` |
| `learning_rate` | `0.00075`，`lr_scale_with_batch=false` |
| `accumulate_grad_batches` | 1 |
| `strategy` | `auto` |
| `train_shuffle`、`drop_last` | `false` |
| `load_num_workers` | 0 |
| `seed` | 20261006 |
| `logger`、`profiler` | `none` |
| `gpu_allocator_limit_mib` | `null` |
| `exp_name` | `cl98-t7` |
| `multistep_lr_adapter` | `drop_verbose_keyword_v1`（沿用 r5w） |
| `approved_environment_exceptions` | 五条（6660749d…，沿用 r5w） |
| `devices`、环境 | `[0]`；`CUDA_VISIBLE_DEVICES=0`、`CUDA_DEVICE_ORDER=PCI_BUS_ID`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONHASHSEED=20261006` |
| 预算子项 | 与 r5w 相同：保存上限 128 MiB、日志 64 MiB、恢复副本 128 MiB、失败留存 64 MiB、核验 16 MiB |
| 样本 | `segment_indices.json`：第 0007 批的索引 0–804，按此顺序，SHA 见 `FINAL_SHA_T7.txt` |

## 2. 每次运行不同

| 运行 | `train_batch_size` | `segment.max_epochs` | 流程 | 父运行 |
|---|---|---|---|---|
| `t7-c64` | 64 | 2 | 从头 | — |
| `t7-c128` | 128 | 2 | 从头 | — |
| `t7-rep` | S | 2 | 从头 | — |
| `t7-part` | S | 1 | 从头 | — |
| `t7-rest` | S | 2 | 从 `t7-part` 第 1 epoch 恢复 | `t7-part` |

S 由作业按规则选出，写在 `selection` 行里，不经人工。

除上表的值外，只有 `run_identity`、`output_dir`（`W/<运行>`）、`compare_checkpoint_epochs`（等于该运行的 epoch 数）以及恢复才有的 `parent_roots`、`verification_roots`、`approved_verification_rule_version` 不同。两种选择（S=64、S=128）下都有测试核对这一点。

## 3. 绑定关系

`binding_config_sha256` 不含 `run_identity`、`output_dir` 和段设置，但含 `exp_name` 和 `train_batch_size`。所以：

- `t7-c{S}`、`t7-rep`、`t7-part`、`t7-rest` 的绑定相同，比对和恢复才能成立；
- 另一个候选的绑定不同，它不参与比对；
- 改 batch 后恢复会被拒绝（有测试）。

## 4. 选择规则

候选合格要同时满足：运行完成且返回 0；无 OOM；数值和运行检查通过；未标受干扰；显存读数已知；第 2 epoch 计时完整；观测峰值 × 10 ≤ 目标卡 `memory.total` × 8（整数比较，读数和总量都是 MiB，`memory.total` 取这次运行开始前读到的值）。

按 128、64 的顺序取第一个合格的。都不合格：终态 `no_candidate`，不加候选。规则不读 loss。

**服务器上已知的 `memory.total` 是 32,607 MiB，这时线是 26,085.6 MiB，** 也就是观测峰值 ≤ 26,085 MiB 合格。这是举例，判定用运行时读到的值。
