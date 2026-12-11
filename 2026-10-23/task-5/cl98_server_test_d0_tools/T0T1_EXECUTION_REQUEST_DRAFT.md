# T0＋T1 服务器执行申请（草稿，未批准）

状态：DRAFT。本文件不批准任何服务器操作。批准行：`批准 CL v0.98：T0＋T1 服务器执行`。依据：附言 `APPROVAL_NOTE_CL_v0_98.md`（366c7006…）第 1–3 点，裁定 3479f038…，提示 e08c56ba…。

**前置提醒：** 按原顺序，T0＋T1 与 D0 的先后由你定。T1 不依赖账本，工具也不要求 D0 先完成。

## 一次 SSH 内的步骤（内部有停止点）

1. `nvidia-smi`（含 compute-apps）、身份、时钟、`boot_id`、两个点名变量。账号或主机不符就停。
2. 新建部署目录，排他写入 11 个入口文件，逐个回读核 SHA。任一不符就停，目录原样保留。
3. T0 只读读取（清单见 `READ_WRITE_LIST_T0T1.md`），另加第 9–20 批回执。
4. 按下面的规则机械生成 T1 配置。任一条件不满足就停，不运行 T1。
5. 空表 T1：`PY -B -I -S D/entry_launcher.py --mode segment --config … --config-sha256 … --stop-after imports`，cwd = 部署目录，stdin `/dev/null`，独立会话。T1 只运行一次。
6. 再跑一次 `nvidia-smi`（含 compute-apps），只作对比，不是判据。

## 需要你批准的值

| 项 | 值 | 来源 |
|---|---|---|
| 解释器 | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` | CL92 观测 |
| 部署目录 | `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL98_entry_rev3_t1`（须不存在） | 提议 |
| `unitraj_root` | `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch` | CL92 观测 |
| purelib | `…/envs/unitraj_cu128/lib/python3.10/site-packages` | CL92 观测 |
| `run_phase` | `server_test` | 现有规则 |
| `accelerator` | `cpu` | 附言第 2 点 |
| 环境变量 | `PYTHONHASHSEED=20261006`，`CUDA_VISIBLE_DEVICES=`（空字符串） | 附言第 2 点；只用于本次导入检查 |
| 批准表 | 空 | 用户 16:35 |
| CUDA | 不主动初始化；只记录静态 `torch.version.cuda` | 附言第 2 点 |
| SSH 等待上限 | 3,600 s | 提议 |
| T1 等待上限 | 1,800 s | 提议 |
| 取回上限 | T0 文件和回执各 2 MiB，T1 输出各 8 MiB | 提议 |

## T1 配置的生成规则（`remote_t0t1.py` 的 `t1_config`，随批准生效）

**输入：** 模板 `RUN_CONFIG_TEMPLATE_v2.json`（a6bcef9c…）、上表的值、本次 T0 读数。

**只填这些字段：** `run_phase`、`accelerator`、`approved_environment_exceptions`（空）、`interpreter_path`、`site_pth_bindings`、`entry_code_sha256`、`bound_import_sha256`、`required_process_env`、`unitraj_root`、`bound_source_sha256`。其余字段保持模板原样（待定），不填虚构值。

**填写条件：**

| 情形 | 处理 |
|---|---|
| CL92 有记录，T0 完整读到且 SHA 相同 | 填入 |
| CL92 有记录，SHA 不同 | **停，不运行 T1**；差异如实报告，可能是两次观察之间环境变了，也可能是绑定有误 |
| CL92 有记录，T0 确认缺失 | **停** |
| CL92 无记录，T0 完整读到 | 填入，标「首次读取」，在报告里单列 |
| T1 依赖的文件（`.pth`、`source` 组）读取不完整 | **停** |
| 只供后续测试的文件（12 份源码、解析链）读取不完整 | 记缺项，不填，**不阻断 T1** |
| `.pth` 不是恰好四个，或没有一份完整的绑定导入文件，或缺 `base_dataset` | **停** |
| 会话已把点名变量设成其他值 | **停** |

首次读取的值只用于检验 T1 实际加载是否与这次观察一致，不算独立证明兼容性。

## 结果与停止

| 结果 | 处理 |
|---|---|
| T1 返回 0 | 保留空表，报告后停。这只是本次观察上的导入检查，不证明兼容性、可重复性或训练正确性 |
| T1 返回 9 | 完整读数带回，集中裁定。不改表重跑，也不强加第二次 T1 |
| 导入异常、完整性拒绝（返回 2）、其他返回值 | 据实记录后停 |
| T1 过等待上限 | 记录后停。**不发信号，进程留在那里**，需要你决定后续 |
| 255、超时、结果不明 | 保存证据，记 `remote_completion_unknown` 后停，不重连 |
| 任何停止点 | 已写内容原样保留并登记，不清理 |

## 随申请披露

- T1 不连账本、不预占、不建训练运行根、不训练。但正常 site、四个 `.pth` 和第三方导入可能有副作用，**不能保证整个进程绝对无写入**。
- **「没有初始化 CUDA」的证据有限。** 入口自己不调用运行时 API，报告也能核这一点；第三方包在导入时是否调用，我们看不到。`CUDA_VISIBLE_DEVICES` 为空字符串会让 GPU 不可见，但这在服务器上没有实测。前后两次 compute-apps 只是读数，另有未知进程占卡。
- **第 9–20 批回执可能提取不到 SHA。** 本地较早的同类回执（0007，v0.72 驱动）只记录大小，没有 `0.h5` 和 `provenance` 的 SHA。工具会如实报 `not_found`，不补查。
- 解析链的 6 份文件里，除第一份外位置都是推断，可能读不到。读到 `accelerator_connector.py` 后如需增补，属于计划变更，报告后停。
- T1 只运行一次。返回 9 后若要带批准条目再做，部署目录和 attempt 都已存在，需要另批和新版工具。

## 绑定

见 `FINAL_STDIN_AND_RUNNER_SHA_T0T1.txt`。最终 stdin：`c3ac2c3c7542df52e9dbc7b825af1bce1bd8e6230eb7b44cb792ec4944a4f4e2`。

## 执行前核对

先不带 `--confirmed` 跑一次，应退出 5、打印上述 stdin SHA、不建 attempt 目录。之后由你确认其他会话、闲置终端和 VPN `NEWSLAB442`，再带确认原文执行。只有一次 SSH，不重试，不并行。
