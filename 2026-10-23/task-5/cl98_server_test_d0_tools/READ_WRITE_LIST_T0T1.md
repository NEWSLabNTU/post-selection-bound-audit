# CL v0.98 T0＋T1：路径、读取上限、等待上限、写域（集中列出）

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`PY` = `P/env/miniforge3/envs/unitraj_cu128/bin/python`；`PL` = `P/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages`；`UR` = `P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`；`D` = `P/code/task_CL98_entry_rev3_t1`。

## 等待上限

| 项 | 值 | 来源 |
|---|---|---|
| SSH 等待上限 | 3,600 s | 提议，待批 |
| T1 等待上限 | 1,800 s，每 1 s 查询一次 | 提议，待批。到限只记录，不发信号 |

都只是等待上限，不是预计时长。

## 读取上限

| 对象 | 上限 | 超限处理 |
|---|---|---|
| T0 各文件 | 每个 2 MiB | 不读内容，记不完整 |
| 第 9–20 批回执 | 每个 2 MiB | 同上 |
| T1 stdout、stderr | 每个 8 MiB | 同上 |
| 命令输出（`nvidia-smi`、`date`） | 每条 64 KiB | 截断并标记 |
| purelib 目录扫描 | 200,000 条目，只记 `.pth` 文件名 | 记不完整，停在配置规则 |

都是提议，待批。

## 读取（只读，规则：逐级 lstat、拒绝链接、四态、读后复核、精确允许清单）

| 组 | 文件 | 对比依据 | T1 是否依赖 |
|---|---|---|---|
| `pth` | `PL` 下 4 个 `.pth` | CL92 SHA | 是，不完整或不符都停 |
| `source` | `UR` 下 11 个文件：`unitraj/train.py`、`datasets/{__init__,base_dataset,autobot_dataset,common_utils}.py`、`models/__init__.py`、`models/autobot/autobot.py`、`models/base_model/base_model.py`、`utils/utils.py`、`configs/config.yaml`（上游配置）、`configs/method/autobot.yaml`（方法配置） | CL92 SHA | 是，不完整或不符都停 |
| `purelib_source` | `PL` 下 12 份闭合清单源码 | CL92 SHA | 否。不符或确认缺失都停；读取失败记缺项 |
| `precision_chain` | `PL` 下 6 份：`pytorch_lightning/trainer/connectors/accelerator_connector.py`、`plugins/precision/precision.py`、`strategies/strategy.py`、`strategies/single_device.py`；`lightning_fabric/connector.py`、`plugins/precision/precision.py` | 无，标首次读取 | 否，读不到记缺项 |
| 回执 | `P/runtime/task_CL75_h5_serial/train-s02-batch-{0009..0020}/run-1793170699599229445/BATCH_RECEIPT.json` | 已登记 SHA | 否。SHA 不符只登记，不发内容，不提取 |
| 其他 | `/proc/sys/kernel/random/boot_id`；两个点名环境变量；`PL` 的 `.pth` 文件名 | — | 变量已设为其他值时停 |

上述文件都全文取回，保存到 `evidence\t0t1\attempt_01\files\`。**不读 H5，不做目录普查，不 import 目标包。**

## 服务器写入（全部在 `D` 内，排他创建，不覆盖、不删除）

| 路径 | 写入者 | 权限 |
|---|---|---|
| `D/`（必须不存在） | 远端脚本 | 0755 |
| `D/` 下 11 个入口文件（清单见报告） | 远端脚本，逐个回读核 SHA | 0444 |
| `D/t1/` | 远端脚本 | 0755 |
| `D/t1/t1_config.json` | 远端脚本 | 0444 |
| `D/t1/t1.stdout`、`D/t1/t1.stderr` | T1 进程的输出 | 0644 |

**边界：** 入口本身不写文件、不预占、不建训练运行根、不连账本。但 T1 在正常 site 下运行，四个 `.pth` 和第三方导入可能有副作用，**这里不保证整个进程绝对无写入**。

## 不做

不连账本、不训练、不读数据、不主动初始化 CUDA、不停服、不用 sudo、不发信号、不重试、不清理、不碰其他用户进程。

## 本机写域

只在 `cl98_server_test_d0_tools\evidence\`：`local_scan\`（不带 `--confirmed` 也写）、`t0t1\attempt_01\`（含 `files\`）。

## 退出码

| 码 | 含义 | T1 是否运行 |
|---|---|---|
| 0 | T1 返回 0，且报告与本次观察相符 | 是 |
| 9 | T1 返回 9：环境问题没有精确条目，完整读数带回交你裁定 | 是 |
| 7 | T1 返回其他值、导入异常、完整性拒绝、过等待上限，或报告不相符 | 是 |
| 6 | 身份、部署或配置规则停止点 | 否 |
| 1 | SSH 结果不明（超时、255、无 `done`） | 不明 |
| 2 / 3 / 4 / 5 | 参数 / 本地核对 / attempt 已存在 / 停在本地列示 | 否 |
