# CL v0.98 T8：配置生成规则（提议，未批准）

配置由作业在运行开始前生成，排他写入 `D/configs/t8-full.json`，0444。规则就是 `job_t8.py` 的 `run_config`，它和 `run_t8.py` 的 `base_fields` 都在 stdin 绑定内。其余字段保持 `RUN_CONFIG_TEMPLATE_T8.json` 的值。`tests\test_t8_entry.py` 从 `job_t8.py` 的文本里取出真实规则，生成配置并走真实的 rev9 配置检查。

## 1. 字段

| 字段 | 值 | 依据 |
|---|---|---|
| `run_phase` | `server_test` | 正式训练未批准 |
| 流程 | `--mode segment`，不带 `--stop-after`，不恢复 | 第 2 节 |
| `segment.max_epochs` | 1 | 10:22 第 4 条 |
| `segment.sample_indices_file` | `D/frozen/segment_indices.json`：`0…705831`，每个一次，升序 | 10:22 第 4 条 |
| `segment.compare_checkpoint_epochs` | `[1]` | 10:22 第 4 条。**入口只校验，不读它**，第 2 节 |
| `train_batch_size` | 128 | T7、09:20 |
| `float32_matmul_precision`、`precision` | `medium`、`32-true` | 同上 |
| `load_num_workers` | 0 | 09:20 |
| `learning_rate`、`lr_scale_with_batch` | 0.00075、`false` | F6，09:20 |
| `accumulate_grad_batches` | 1 | F6 |
| `devices`、环境 | `[0]`；`CUDA_VISIBLE_DEVICES=0`、`CUDA_DEVICE_ORDER=PCI_BUS_ID`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONHASHSEED=20261006` | 与 T7 相同 |
| `seed` | 20261006 | |
| `logger`、`profiler` | `none` | |
| `train_shuffle`、`drop_last` | `false` | |
| `gpu_allocator_limit_mib` | `null` | 09:40 F10 |
| `exp_name` | `cl98-t8` | 只跑一次，没有比对 |
| `train_roots` | 20 行，来自 `T8_ROOTS_FINAL.json`，`max_data_num: null`，`starting_frame: 0` | ① v1.1 |
| `multistep_lr_adapter`、`approved_environment_exceptions` | `drop_verbose_keyword_v1`；五条（6660749d…） | 与 T7 相同 |

## 2. F-only 字段：声明值和解析值

| 字段 | 配置里的声明值 | 入口解析成的值 |
|---|---|---|
| `first_seed_lineage_sha256` | `__PENDING_DECISION__` | `None` |
| `preregistered_recovery_reasons` | `__PENDING_DECISION__` | `[]` |
| `formal_stage_cap_bytes` | `__PENDING_DECISION__` | 不读（第 396–397 行） |

配置规则不写这三个字段。依据是 `entry_config.py` 第 398–403 行。有测试：填了就被拒绝。

## 3. 预算

| 字段 | T7 | T8 | 为什么 |
|---|---|---|---|
| `budget_reservation_bytes` | 1 GiB | 2 GiB | 见下 |
| `budget_log_reserve_bytes` | 64 MiB | **320 MiB** | 全量清单写一份 `sample_manifest.jsonl`，约 143 MB，**64 MiB 会在第一次写入时就停**（有测试） |
| `budget_save_hard_limit_bytes` | 128 MiB | 128 MiB | checkpoint 与 T7 同一个模型 |
| `budget_recovery_copy_reserve_bytes` | 128 MiB | 128 MiB | |
| `budget_failure_retention_reserve_bytes` | 64 MiB | 64 MiB | |
| `budget_verification_reserve_bytes` | 16 MiB | 16 MiB | |

**估算（每行字节取 T7 实测 × 5,515，N 取 705,832）：**

| 文件 | 算法 | 估计 |
|---|---|---|
| `sample_manifest.jsonl` | 7,692,332 B ÷ 38,063 行 = 202.1 B/行 × 705,832 | 142.6 MB |
| `exposure_rank0.jsonl` | 128 × 7 B + 约 60 B，约 960 B/行 × 5,515 | 5.3 MB |
| `step_log_rank0.jsonl` | 6,359 B ÷ 14 行 = 454 B/行 × 5,515 | 2.5 MB |
| `timing_rank0.jsonl` | 1,844 B ÷ 14 行 = 132 B/行 × 5,515 | 0.73 MB |
| `run_record.json`、`run_events.jsonl`、`budget_log.jsonl` 等 | T7 约 50 KB，多 19 个根 | < 0.2 MB |
| **日志类合计** | | **约 151 MB** |
| checkpoint | T7 实测 18,228,391 B | 18.2 MB |
| `initial_model_state.pt` | T7 实测 6,070,601 B | 6.1 MB |
| **目录合计** | | **约 176 MB** |

320 MiB 约是日志类的 2.1 倍。入口按 `日志 + 恢复 + 失败 + 核验 + 2 × 保存上限` 核，要 784 MiB，2 GiB 容得下。T7 的短窗口不是上界，这些是估算，运行后看实际值。

`budget_log.jsonl` 的增长是估计，没有实测过 5,515 步的情况。账本授权按 1 MiB 块进行，这部分写入次数很少。

## 4. 绑定

`binding_config_sha256` 不含 `run_identity`、`output_dir` 和段设置。T8 不做比对和恢复，这里只是记录。**T8 的 checkpoint 不作正式训练的起点；** 跨入口版本恢复须另批（F8②）。
