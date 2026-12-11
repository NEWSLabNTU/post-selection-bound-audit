# CL v0.98 T-pack 合并本地修订：交付报告

状态：**可审查的本地候选，只在本机做。** 这部分工作没有连接服务器。T2–T6 的任何服务器执行都未批准。交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md`（e297b6a3…）T-pack 部分第 1–5 点。

**旧交付不动：** `tpack\`、`rev5`、历史 T1 rc 9 都保留。修订另存在 `tpack_r2\`，入口目录为 `rev6`。

## 1. 需要你先裁定

**T4 现在几乎必然失败。** 服务器 torch 2.11 的 `MultiStepLR` 没有 `verbose` 参数，上游 `autobot.py` 第 388–389 行传了 `verbose=True`。证据和选项在 `T2_T6_EXECUTION_REQUEST_v2_DRAFT.md` 第 1 节。这是这轮读服务器源码时查出的，不在附言范围内，所以我没有改。建议先定适配（选项 A），再批整组。

## 2. 五点的落实

| 点 | 落实 |
|---|---|
| 1. 精度 | `float32_matmul_precision=highest`，`precision=32-true` 保留。本地已有的绑定上游 `train.py` 第 4 行是 `medium`，已登记，未下载、未新读服务器 |
| 2. cuBLAS | `:4096:8` 只在 GPU 运行，由启动器设置或核验，冲突即停；有测试 |
| 3. T5 负例 | 服务器删除 `t5-config-change`。逐项核算：10 次，9,984 MiB = 9.75 GiB，与附言算术相同。本地由 `test_config_change_on_resume_refused_and_held` 覆盖 |
| 4. `base_dataset` | 静态比对：读路径语法树相同，全文差异只有 36 行带标记的写路径行，去掉后字节与原生相同。没有涉及字段、顺序、过滤或值的差异，所以不向 T3 加专门核对。**这只证明代码相同** |
| 5. 其余值 | 见下 |

**第 5 点的具体改动：**

- **CPU `devices`：** 上一版只查字符串，你指出这不算行为证明。现在预检解析函数结构，要求解析器有整数判断并返回参数，且 `parse_devices` 直接调用它。只在注释里出现这些词、判断也接受列表、没有判断、绕开解析器，都停。**真实的两份文件仍未读过，规则形状来自记忆；若实际写法不同，会在 T2 前停，即使行为相同。**
- **8 个样本：** T3 登记实际顺序和这 8 个键，并取回有序清单，行数须等于 38,063。
- **T6 里程碑：** `t6-whole` 之后新增核对，看实际步数、`global_step`、学习率和调度器状态，不看 epoch 标签。提前一个 epoch、推迟一个 epoch、没变化、别的 gamma、少一步、步数有跳、调度器错一位，都有测试会查出。

## 3. 实际重跑的测试范围

| 范围 | 结果 | 文件 |
|---|---|---|
| rev6 单元测试：`test_launcher_spec`、`test_compare`、`test_static_checks`、`test_autobot_route`、`test_imports_only` | 185 项通过，跳过 2 项（Windows 不能建链接） | `test_results\rev6_unittest_rerun.txt` |
| 远端夹具（WSL；真实远端脚本和判定，替身入口和账本 socket） | 97 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 本地（runner、配置规则、短名、条目、比对、里程碑） | 86 项，0 失败 | `test_results\runner_tests.json` |
| 变异：远端 | 39 条，全部拦住，对照组干净 | `test_results\mutation_tpack_remote.json` |
| 变异：本地 | 18 条，全部拦住，对照组干净 | `test_results\mutation_tpack_local.json` |

**没有重跑（按附言不要求全跑）：**

- rev6 其余 12 个单元测试文件。这轮入口文件只有 `tpack_compare.py` 变了，它们测的文件与 rev5 字节相同，rev5 跑过 541 项。
- rev6 的 `mutation_check.py`、`mutation_route.py`、3 个 `wsl_*` 脚本。
- 上面的单元测试和本地测试，在 rev6 里是最终版本；`base_dataset_read_compare.py` 独立运行通过。

**配置变更负例的证据边界：** 拒绝代码（`entry_checkpoint`）和账本语义是真实的，Lightning、OmegaConf、h5py 等第三方包是替身。它不是服务器实测。

## 4. 没有覆盖的

- **最大的缺口：** 远端夹具的入口是替身。真实 Lightning、H5、GPU、前反向都要到服务器才第一次见。第 1 节的 `verbose` 问题正是这种缺口：本地 torch 2.8 还带这个参数，本地也不调用 `configure_optimizers`。**可能还有同类问题没查到。**
- **`tpack_compare.py` 的比对和里程碑** 只在合成步日志和替身加载函数上验证过。
- **新守护进程在 D0 的 SSH 结束后是否还活着** 未读，预检会看。
- **14,400 s 是否够用、GPU 显存是否够用** 未知。

SHA：`FINAL_SHA_TPACK_R2.txt`。清单：`DELIVERY_MANIFEST_TPACK_R2.sha256`。
