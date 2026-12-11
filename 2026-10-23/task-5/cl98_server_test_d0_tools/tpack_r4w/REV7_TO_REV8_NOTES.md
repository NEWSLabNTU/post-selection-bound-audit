# rev7 → rev8：逐行说明

完整 diff：`DIFF_rev7_to_rev8.diff`。依据：草稿第 5 项和你的裁定（`RULINGS_2026-11-01_r4w_dev_answers.md`）。

**部署到服务器的文件里只有两个变了：** `train_entry.py`、`entry_config.py`。其余 12 个入口文件字节相同，测试见第 3 节。

## 1. `src/train_entry.py`

| 位置（rev8 行） | 改动 | 说明 | 在 CPU 上 |
|---|---|---|---|
| 355 | 新增 `GPU_ALLOCATOR_DEVICE = 0` | 草稿写明 device 0。`devices=[0]`，所以就是逻辑 0 号卡 | 只是一个常量 |
| 358 | 新增函数 `apply_gpu_allocator_limit` | 设置上限，下面逐行说明 | 不生效 |
| 360 | `limit = values.get('gpu_allocator_limit_mib')` | 从配置取值，代码里不写死 4,096 | — |
| 361–362 | `accelerator != 'gpu'` 或没有值就返回 | **这是 CPU 不生效的保证**，返回前不碰 `torch.cuda` | 在这里返回 |
| 363 | 读整卡总显存 | `set_per_process_memory_fraction` 只收比例，要由总量换算 | 走不到 |
| 364–365 | 上限超过整卡就拒绝 | 否则比例大于 1，torch 会报错；这里在预占之前明确拒绝 | 走不到 |
| 366 | 计算比例 | 4,096 MiB ÷ 总显存 | 走不到 |
| 367 | 调用 `set_per_process_memory_fraction` | 只约束本进程的 PyTorch 分配器，不含 CUDA 上下文 | 走不到 |
| 368 | 写事件 `gpu_allocator_limit` | 记上限、总显存、精确比例和适用范围 | 走不到 |
| 371 | 新增函数 `record_gpu_peak` | 记峰值 | 不生效 |
| 373–374 | 同样的守卫 | 同上 | 在这里返回 |
| 375–378 | 读 `max_memory_allocated`、`max_memory_reserved` | 读失败时记成 `problem`，不抛错 | 走不到 |
| 379–382 | 写事件，失败也不抛 | 这个函数在 `finally` 里，不能掩盖 fit 自己的错误（比如 OOM） | 走不到 |
| 633 | 在 `run_inner` 里 `seeded` 事件之后调用 `apply_gpu_allocator_limit` | 早于模型构造、Trainer 和 fit，也早于预占。拒绝时不留预占、不留根 | 立即返回 |
| 779–782 | `run_fit(...)` 包进 `try/finally`，`finally` 里调用 `record_gpu_peak` | fit 的调用和参数都不变。失败后也记峰值，异常照常往外抛 | fit 不变，`finally` 立即返回 |

**没有改的：** `trainer.fit` 的参数、模型、数据、调度器、checkpoint、RNG 和 `run_fit` 本身。函数级比较（语法树）确认：相对 rev7 只多了上面两个函数，改动的函数只有 `run_inner` 和 `_reserved_run`。

## 2. `src/entry_config.py`

| 位置（rev8 行） | 改动 | 说明 |
|---|---|---|
| 261–262 | 新字段 `gpu_allocator_limit_mib` | 取值为 null 或正整数，其他值拒绝 |
| 295 | 把字段加进 `STAGE_S` | 只决定模板里的 `stage_needed` 标注 |
| 514–515 | `check_flow`：CPU 上必须是 null | 配了值的 CPU 配置在启动前就被拒绝，所以 CPU 上不可能生效 |

`RUN_CONFIG_TEMPLATE_v2.json` 由 `entry_config.template()` 重新生成，只多这一个字段（已核对）。SHA：`8011335c141ed47d2212d0f9befdf6f6e1d71ad89fca0eddb43dc93071ebd170`。

## 3. CPU 上不生效的证据，以及它证明不了什么

**做过的：**

- **同一夹具跑 rev7 和 rev8（真实 torch，替身模型和 Lightning）：** 每步的 loss、学习率、调度器状态、样本暴露、事件序列、Trainer 参数和种子状态都相同。
- **不碰 `torch.cuda`：** `rt` 上连 `torch` 都没有时，两个函数在 CPU 上照样返回，说明不访问。
- **配了值的 CPU 配置：** 被拒绝。

**T2、T3 证据对 rev8 是否仍有效：**

- **T2 的优化器构造、T3 的成员和绑定：** 走的代码路径在 rev7 和 rev8 上相同，这一点有上面的比较支持。
- **但它们不是在 rev8 字节上跑的。** `train_entry.py` 的 SHA 变了，配置多一个值为 null 的字段，所以 `binding_config_sha256` 和 `run_record` 不会相同。这里说的“仍有效”是代码路径的论证，不是在 rev8 上重跑的结果。

**没做到的：** GPU 路径只用记录式替身验证过调用顺序和参数。真实分配器的行为要到服务器才第一次见。

## 4. 测试文件的改动

| 文件 | 改动 |
|---|---|
| `tests/fixture_factory.py` | 夹具配置加 `gpu_allocator_limit_mib: None` |
| `tests/test_gpu_allocator.py` | 新增 16 项 |
| `tests/cpu_compare_driver.py` | 新增：rev7 和 rev8 比较用的驱动 |
| `tests/test_static_checks.py` | `torch.cuda` 守卫检查：这两个函数改为核“开头有 accelerator 守卫”，其余代码的规则不变。这个规则放宽了，所以另有 CPU 不碰 `torch.cuda` 的测试和变异项 |
| `tests/mutation_check.py` | 新增 14 条 `rev8 …` 变异 |
