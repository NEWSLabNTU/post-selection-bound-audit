# CL v0.98 T2–T6：路径、读取上限、写域（提议，未批准）

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`D` = `P/code/task_CL98_entry_rev5_tpack`；`W` = `P/runtime/task_CL98_tpack`；`H` = `P/data/h5/train-s02-batch-0007-autobot-full`；`PL` = 环境 `site-packages`。

## 预检（不写任何文件）

| 读取 | 方式 | 不符时 |
|---|---|---|
| `nvidia-smi`、身份、时钟、`boot_id`、点名环境变量 | — | 账号或主机不符就停 |
| 账本 RPC `status`（只这一次，也是工具唯一的 socket 发送） | 阶段、cap、fixed、ACTIVE、0007 的状态、运行身份是否用过、余量 | 停 |
| `PL/pytorch_lightning/accelerators/cpu.py`、`PL/lightning_fabric/accelerators/cpu.py`（**首读**） | 文本，不 import，全文取回，上限 2 MiB | 缺失或文本不符就停 |
| `H/file_list.pkl`（18,901,288 B，**首读**） | 上限 64 MiB，只取键，不构建值 | 键数或形式不符就停 |
| `D`、`W` | 须不存在 | 停 |

## 运行时读取（由入口和比对进程读）

- `H/0.h5`、`H/file_list.pkl`、`H/gate_report.json`：`check_read_binding` 实算 SHA。T3 起每次读数据的运行都读。
- 绑定的 UniTraj 源码、配置 yaml、`.pth`、导入文件：入口和启动器按 SHA 核。
- 父根的文件：恢复前后由工具算 SHA，比对父根不变。
- `D/logs/`、`W/` 下的运行记录：工具取回，每个上限 8 MiB。**checkpoint 只记名字、大小和 SHA，不取回内容。**

**不读：** 第 0001 批、任何 dev 数据、其他批次。

## 写入（全部排他创建，不覆盖、不删除）

| 路径 | 写入者 | 权限 |
|---|---|---|
| `D/` 及入口文件 | 远端脚本，逐个回读核 SHA | 0755、0444 |
| `D/configs/`、`D/frozen/`（申请、样本索引、键清单、根记录） | 远端脚本，回读 | 0444 |
| `D/logs/<步骤>.stdout`、`.stderr` | 各进程的输出 | 0644 |
| `W/` | 远端脚本 | 0755 |
| `W/<运行身份>/` | 入口，受预占和硬限约束 | 入口决定 |
| 账本：预占、结算、失败 hold | 入口经 socket | — |

**边界：** 运行在正常 site 下，`.pth` 和第三方导入可能有副作用，这里不保证进程绝对没有别的写入。

## 不做

不改旧部署（`task_CL98_entry_rev3_t1`、`task_CL98_entry_rev4_t1`）；不发信号，不重试，不清理；不处置 `973eb53b…` 和 T5 留下的 HELD；不碰其他用户进程；不用 sudo；不装任何包。

## 本机写域

`tpack\evidence\`：`local_scan\`、`tpack\attempt_01\`（`files\` 用短名，`FILE_NAME_MAP.json` 保留远端路径）。
