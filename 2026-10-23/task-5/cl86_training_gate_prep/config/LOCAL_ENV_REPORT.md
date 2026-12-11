# 本机环境报告（CL v0.86 P2；DRAFT_NOT_FROZEN）

## 0. 方法

- 探测脚本 `tools\env_probe.py`（SHA-256 `d450c3a85054074d129ee36198ba61b2c7d757b2157bf26f3c152d7d7632d595`）：每个解释器以 `python -B` 运行，只用 `importlib.metadata.distribution()` 读包元数据，**不 import** torch、lightning、h5py（输出字段 `imported_heavy_modules` 三处均为 `[]`），不初始化 CUDA、不访问 GPU、不安装任何包（批准附言第一节第 3 条、附注 (3)）。
- 原始输出：`config\evidence\env_probe.out.txt`（SHA-256 `1e2c63cea655d7275a4f95976bcdd7c667482c828ad4473b8c61802327dbaf6c`，2,864 B）。
- 解释器清单来源：`Get-Command python`、`py -0p`（只列出 3.9）、`%USERPROFILE%\.conda\environments.txt`（列出 miniconda 根与 `envs\Wayformer`）。`WindowsApps\python.exe` 为商店别名，未运行。

## 1. 结果

| 解释器 | Python | torch | lightning / pytorch-lightning | h5py | numpy | hydra-core | omegaconf | wandb | PyYAML |
|---|---|---|---|---|---|---|---|---|---|
| `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe` | 3.9.13 | 2.8.0+cpu | 无 / 无 | 无 | 2.0.2 | 无 | 无 | 无 | 无 |
| `C:\Users\12254\miniconda3\python.exe` | 3.12.7 | 无 | 无 / 无 | 无 | 无 | 无 | 无 | 无 | 无 |
| `C:\Users\12254\miniconda3\envs\Wayformer\python.exe` | 3.9.25 | 1.12.1 | 无 / 2.1.4 | 无 | 2.0.2 | 无 | 无 | 无 | 6.0.3 |

（scipy：3.9.13 与 Wayformer 中为 1.13.1；lightning-fabric：三处均无。）

## 2. 服务器侧可对照的读数（只抄录，不是本任务的读取）

| 项 | 值 | 来源 |
|---|---|---|
| 解释器 | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，Python 3.10.22 | 提示点名的预检 stdout（`40fd1758…`）第 2 行 |
| numpy / h5py | 2.2.6 / 3.16.0（HDF5 2.0.0） | `cl82_dev_v1_evidence\CL82_REPORT.md`（`3d4675ab…`）第 128–129 行（报告转述） |
| torch / lightning / hydra 版本 | **未找到**（本任务依据中无服务器训练环境的读数） | — |
| S2B 环境 | "hydra 1.3.7、pytorch-lightning 2.6.6" | S2B 报告（`06bb09df…7772`）第 676 行（报告转述；S2B mini 环境，不等于正式训练环境） |

## 3. 训练入口的本地实现与测试能否在本机进行

- **入口代码的编写**：可以在本机进行（纯文本）。
- **不能在本机闭合的测试**：
  - 真实 H5 读取：三处都没有 h5py（与 CL v0.80 结论相同，见 `cl80_local_prep\CL80_REPORT.md` 第 299 行）。
  - 原生入口的配置加载：三处都没有 hydra-core / omegaconf（train.py 第 11–12 行导入二者）。
  - Lightning 训练循环：3.9.13 环境没有 Lightning；Wayformer 环境有 pytorch-lightning 2.1.4 + torch 1.12.1，但没有 h5py、hydra、omegaconf、wandb，且 torch 1.12.1 与 numpy 2.0.2 的兼容性**未核**；该组合与服务器训练环境的版本对应关系**未核**。
  - GPU 相关（外壳 V 测试、batch size 试跑）：本任务不允许，且本机解释器中的 torch 为 CPU 版或旧版。
- **需要的环境**：与服务器训练解释器（`unitraj_cu128`）同版本的 torch、pytorch-lightning、hydra-core、omegaconf、h5py、numpy 的环境。两条路径各需另批：
  1. 在服务器上只读读取 `unitraj_cu128` 的包版本与入口依赖（只读 SSH，另批），再在服务器上做入口测试（写域与 GPU 另批）；
  2. 由用户在本机另建同版本环境（安装不在本任务内）。
- 在环境闭合前，入口的本地测试只能用替身（如 CL v0.80 的 h5py 替身），结论须标"不覆盖真实 H5 读取 / 真实 Lightning 版本"。
