# CL464 — A100 服务器（142）试用：环境、单批传输与训练试跑

写于 2026-11-21 16:40（UTC+08:00）。发给写出 `cl463_a100_survey\REPORT_CL463.md` 的会话。

## 目的

摸底（CL463）说明 142 有两份空闲的 40 GB 显存，环境能在不用 sudo 的前提下配齐，但数据只能经本机中转。负责人要在明天凌晨 Wayformer 训练数据建完时裁定训练主机。本任务用**一批**真实数据回答裁定所需的三个数：
1. 经本机中转的实际传输速度，以及压缩后要传多少字节；
2. 142 上 Wayformer 在 batch 128 时的实测显存峰值和每步耗时（GPU 1 整卡，和 GPU 0 的 MIG 实例各一次）；
3. 142 的环境能否正常跑 Wayformer（torch 认得 A100、有 sm_80 内核）。

本任务不是正式训练，产出的 checkpoint 和日志只用于测量，不进入任何登记结果。

## 约束

- 不用 workflow skill，不开子代理，不做多代理编排。
- 只用密钥登录（`BatchMode=yes`）。本机两条 VPN 都不碰；开始、中间、结束各确认一次 10.4.42.241:22 可达，若 442 掉了就停下报告，不要重拨。
- 243：只读。CL447 正在 243 上建数据，读第 0001 批时用 `nice -n 19 ionice -c2 -n7`（普通 I/O 类最低档，不用 idle 类），不要影响它。不在 243 上写任何东西。
- 142：先 `nvidia-smi`。只写在 `/home/thsxw/` 下的环境目录和 `/tmp3/thsxw_wf/` 下的数据与试跑目录。不 kill、不碰别人的进程和文件，不用 sudo，不用 docker。
- 不得在 142 上下载任何数据集；装包从 PyPI / PyTorch 源 / conda-forge 装可以。
- 包版本以 241 的 `unitraj_cu128`（`raw\pip_241.txt`）为准，能对上的一律对上；对不上的（aarch64 没有同版本、需要源码编译的）逐个记录实际装的版本。
- 试跑用的种子不得是 20261006、20261007、20261008，用 1。
- 环境与工程问题自行解决、重试、事后记录，不必请示。只有下面两种情况停下报告：要改 Wayformer 的模型代码或训练配置才能跑通；本机中转在本批上反复中断且无法续传。

## 要做的事

1. **环境。** 在 `/home/thsxw/` 下建 Python 3.10 的用户态环境（venv 或 miniforge，自选），按上面的版本规则装齐。把 UniTraj 的 Wayformer 隔离副本（243 上训练用的 `UniTraj_dea7c744_worker_patch`）、ScenarioNet、MetaDrive 的源码经本机中转过去，逐文件比对 SHA 与源端一致。确认 `torch.cuda.is_available()`、两份设备都可见、`torch.cuda.get_arch_list()` 含 `sm_80`。

2. **传第 0001 批。** CL447 第 0001 批训练 H5（`REPORT_CL447.md` 第 91 行：23,854,441,378 字节，15,772 条，路径以 CL447 的批次回执为准）。从 243 流式经本机写到 142 的 `/tmp3/thsxw_wf/`，本机不落盘。先在 243 上对这一批量一次压缩比（zstd 或 gzip，自选，多线程但保持 nice 19），压缩比明显大于 1 就压缩传输、142 上解压。要能断点续传。传完在 142 上算 SHA-256，与 CL447 回执里的摘要逐一比对。记录：原始字节、压缩后字节、实际墙钟、平均速度。

3. **训练试跑。** 在 142 上用 Wayformer 原生训练路径，只用第 0001 批，batch 128，按 Wayformer 计划 v1.0 的训练设置（nuPlan 计划第 319 行：AdamW eps=1e−4、OneCycleLR max_lr=2e−4 等）。精度与 241 上 AutoBot 训练相同（以 AutoBot 训练配置为准，不要自行开 bf16 或改 TF32 设置；把 `torch.backends.cuda.matmul.allow_tf32` 与 `torch.backends.cudnn.allow_tf32` 的实际取值记下来）。
   - GPU 1（整卡）跑约 300 步；GPU 0（MIG 7g.40gb）同样约 300 步。两次分开跑，不同时。
   - 每次记录：显存峰值（`torch.cuda.max_memory_allocated` 与 `nvidia-smi` 两种）、去掉前 20 步后的每步平均耗时、数据加载是否成为瓶颈（GPU 利用率）、loss 是否有限。
   - 用这两个数外推：按计划的训练预算，一颗种子在 142 上大约要多少小时（写出算式）。

4. **GPU 0 的 infoROM 警告。** 记下 `nvidia-smi -q` 里与 infoROM、ECC、retired pages / row remapping 有关的字段原文。只读，不改。

## 交付

`cl464_a100_pilot\REPORT_CL464.md`，第一段直接给出：
- 第 0001 批的传输：压缩比、实际速度，外推全部 20 批经本机中转要多少小时；
- 两张卡各自的显存峰值、每步耗时，外推一颗种子的训练小时数；
- 环境里与 241 版本不同的包清单。

然后四项各一节，附命令与原始输出的位置。试跑产物留在 `/tmp3/thsxw_wf/pilot/`，报告里写明它们不属于任何正式结果。
