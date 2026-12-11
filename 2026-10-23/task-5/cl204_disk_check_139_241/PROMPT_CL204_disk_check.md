# CL204：只读核查——139 上 nuPlan AutoBot 训练 H5 主副本是否完好；241 /mnt/evo 上本人目录的占用

执行方：Claude Code。审查方派发，2026-11-15。依据：用户 11:11 裁定（`T5\cl202_womd_train_shards\RULINGS_2026-11-15_1111_window_rule_and_disk.md`，22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789）。**只读**，不删除、不移动、不改任何文件；删除与否由用户另行裁定。

## 目标

1. 证明 139 上的主副本（`/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/` 下 20 个根目录的 `0.h5` 与 `file_list.pkl`，共 40 个文件）现在逐字节完好：对照 `T5\cl118_transfer_243_to_139\tool\expected_h5.sha256`（SHA-256 `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`，40 行）在 139 上重算。
2. 给出 241 `/mnt/evo` 的空间账：`df -B1 /mnt/evo`；`/mnt/evo/thsxw/` 下每个一级子目录的 `du -sb`（只到一级，不展开）；其中 `unitraj_av2_v1/data/h5_trainorder/` 下 20 个根目录各自的字节数。

## 做法与约束

- 开工先核本派发与 expected_h5.sha256 的 SHA。每次 SSH 前 `nvidia-smi`（139 上也执行一次，只为记录）。SSH 用密钥、`-o BatchMode=yes`；VPN 不通时 `rasdial NEWSLAB442` 只试一次。不连 243。不用 sudo，不动他人进程，不向已有终端发送输入。
- 139 上的重算预计读约 484 GB 机械盘，时间较长：用 `setsid nohup ionice -c2 -n7 nice -n 19 sha256sum -c <清单> > <输出> 2>&1 < /dev/null &` 脱离会话运行；清单与输出放在新建的 `/mnt/wd/thsxw/cl204_check/`（只写这一个目录）。清单内路径若为相对路径，先在对应目录下运行；不要改写清单内容，如需换路径另存一份并在报告里给出差异。
- 查看进度用短的只读 SSH，间隔不短于 20 分钟。
- 241 上只运行 `df`、`du -sb`（一级目录）与 `ls`，不读文件内容。

## 停止条件

清单 SHA 不符；任一文件 `FAILED` 或缺失（照实报告，不重试、不修复）；139 不可达；任何需要写入 `cl204_check/` 以外位置的情况。

## 交付

`T5\cl204_disk_check_139_241\REPORT_CL204.md`：40 行逐行结果（OK / FAILED / 缺失）及用时；241 的 `df` 原文、一级目录 `du -sb` 表、20 个根目录字节数与合计。不写建议。回复里给出报告的完整 SHA-256。
