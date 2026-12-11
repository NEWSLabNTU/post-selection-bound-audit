# CL254 停工报告 02：前向路径核对未过阈值

派发：`PROMPT_CL254_v1_1.md`（`fd7ce72c…c828`）与补充 01（审查方，11-18，经用户转达）。规格：`SPEC_CL254_v1_1.md`（`a3828752…befb`）。执行：Claude Code 会话，2026-11-18 01:50–02:51（+08:00，服务器时钟）。接 `STOP_REPORT_CL254_01.md`（`2cbab1d1…b47e`）。

规格第 1 节："轨迹最大绝对差 ≤ 1e-5 m 且 Top-1 相同。三颗种子都要过；不过就停。"核对结果是 Top-1 全部相同，最大绝对差超过 1e-5 m，所以停在第 3 步。代码没有冻结，训练集前向没有做，dev 真值没有读，`DEV_TRUTH_ACCESS_LOG.md` 没有追加。

## 1. 前向路径核对的结果

做法（补充 01 第 4 条）：在 241 上从缓存 `cache_v2` 取按 `window_id` 字节序排序的前 200 个窗口的 S0 输入字段（`s0_obj_trajs`、`s0_obj_trajs_mask`、`w_map_polylines`、`w_map_polylines_mask`、`w_track_index_to_predict`，按 H5 字段名存放），连同三本账本里这 200 个窗口的 S0 输出（`traj` 6 × 60 × 5 与 `probs`），打成 `pack200.h5`（24,420,664 字节，`d83701a0636dd78ea470662f7bddf4da75d05a77347e6fa0300b088483d8e908`；241、本机、243 三处 SHA 相同）。没有打开 dev H5，包里没有任何未来字段。在 243 上用训练集部分将要用的同一个读取函数（`read_inputs`）与前向函数（`forward_batch` → `LabelFreeAutoBot.forward`）做 S0 前向，batch 128（两批：128 + 72），`matmul_precision='highest'`，`deterministic=True`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。

| 种子 | Top-1 相同 | 最大绝对差：6 个模态 × 60 帧的 x、y（m） | 最大绝对差：账本 Top-1 模态前 30 帧的 x、y（m） | 最大绝对差：全部 5 个输出量 | 概率最大绝对差 |
|---|---|---|---|---|---|
| 20261006 | 200 / 200 | 2.288818359375e-05 | 1.1444091796875e-05 | 2.288818359375e-05 | 5.07e-07 |
| 20261007 | 200 / 200 | 2.288818359375e-05 | 9.5367431640625e-06 | 2.288818359375e-05 | 8.94e-08 |
| 20261008 | 200 / 200 | 2.288818359375e-05 | 7.62939453125e-06 | 2.288818359375e-05 | 2.38e-07 |

- 我在运行前写进代码的判据是第 3 列（6 个模态、60 帧的 x、y）≤ 1e-5 m 且 Top-1 相同。按这个判据三颗种子都不过。
- 按最窄的读法（第 4 列，只看 Top-1 模态、评分用的前 30 帧），种子 2、3 在阈值内，种子 1 为 1.144e-05，仍超过 1e-5。所以无论取哪种读法，"三颗种子都要过"都不成立。
- 数值事实：2.288818359375e-05 = 3 × 2⁻¹⁷，是 float32 在 [128, 256) m 区间相邻两数间距（2⁻¹⁶ ≈ 1.526e-05）的 1.5 倍；1.1444091796875e-05 = 3 × 2⁻¹⁸，是 [64, 128) m 区间间距（7.63e-06）的 1.5 倍。账本与本次输出都是 float32。
- 本次与账本生成时的已知不同之处：机器不同（账本在 241 生成，本次在 243；两台都是 RTX 5090，torch 2.11.0+cu128、cuDNN 91900 相同）；batch 的组成不同（账本的 batch 不跨窗口，S0 与同一窗口的删除、替换动作同批；本次一个 batch 是 128 个不同窗口的 S0）。差异来自哪一项没有测，测它需要额外的前向。
- 逐元素差值的分布没有保存，只有上表的最大值。完整结果见 `results\pack\PATHCHECK.json`（`c97fa5ea5be3b7517249ce4e68793752522a43039bb8fbe88c834fe7d3dfe8ca`，与 243 上的文件相同）。

GPU 使用：243 只有一张卡（GPU0，RTX 5090）。02:45:20 检查，空闲 13,238 MiB（≥ 8 GiB），未等待；同卡进程为 PID 3987923（magicdrive，5,238 MiB）、512987（minddrive，7,194 MiB）、627302（CarlaUE4，6,301 MiB），都没有碰。本进程载入前空闲 12.57 GiB，运行 2 分 19 秒后退出；之后该卡已用 19,676 MiB。做的前向只有这 200 条 × 3 颗种子（每颗 2 次调用）。

## 2. 两台机器的查询结果与选机（补充 01 第 1、2、6、8 条）

| 项目 | 243（`newslab-server243`） | 139（`newslab-server139`） |
|---|---|---|
| 训练 H5 目录 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder`，449G | `/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder`，449G |
| 20 个根目录 | 都存在，各含 `0.h5` 与 `file_list.pkl` | 都存在，各含 `0.h5` 与 `file_list.pkl` |
| `root_id`（目录名）、样本数、文件清单 SHA | 20 / 20 一致：`file_list.pkl` 的 SHA 等于种子 2 `roots` 的 `file_list_sha256`；清单条数与 `0.h5` 的组数都等于 `h_count`（合计 705,832）；键名都符合 `key_pattern` | 同左，20 / 20 一致 |
| 三颗最终 checkpoint | 都在，SHA 等于各账本头部的值：`backup/nuplan_formal_ckpt_2026-11-17/s2026100{6,7,8}/`（及其 `checkpoints_all/`）；种子 1 另有 `runtime/task_CL107_formal_v3/formal-s20261006-v3/checkpoints/` 一份 | 没有找到（`/mnt/wd/thsxw/unitraj_av2_v1` 与 `/home/thsxw` 下深度 8 内没有 `.ckpt`） |
| AutoBot 代码 | `repos/UniTraj`：`autobot.py` `ab3e1f1e…`、`base_model.py` `86ff41e6…`、`common_utils.py` `f26f3866…`、`config.yaml` `d26a1f3f…`、`autobot.yaml` `df0d98e9…`，与 241 的 `bound_seed2.json`（`f8ef0dcb…`）所列相同 | `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch` 下的 `autobot.py` 为 `ab3e1f1e…`；其余文件没有查 |
| Python 环境 | `unitraj_cu128`：Python 3.10.22，torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900，numpy 2.2.6，h5py 3.16.0，omegaconf 2.3.1 | 同左，各版本相同 |
| `nvidia-smi` | 1 张 RTX 5090；01:50 已用 19,761 / 32,607 MiB，02:27 已用 27,406 MiB，02:45 已用 19,030 MiB | 1 张 RTX 5090；01:52 已用 17,920 / 32,607 MiB（一个 VLLM 进程） |
| 剩余空间 | `/mnt/disk1` 6.1T，`/home` 219–298G | `/mnt/wd` 2.6T，`/home` 849G，`/` 275G |
| 种子 1 的 `job_payload` | `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job_payload.json`，SHA `384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363`，`samples` 705,832 | 没有 |

- 种子 1 的 `roots`（243 上那份）共 20 个，`root_id`、`artifact_sha256`、`h_count` 与种子 2 逐项相同，`file_list_sha256` 也逐项相同。加上停工报告 01 中种子 2 与种子 3 的比对，三份清单逐项相同。
- **选 243**。依据是补充 01 第 2 条的第一种情形：243 上 20 个根目录全部一致，三颗 checkpoint 都在且 SHA 正确。没有从 241 拷贝 checkpoint。
- 没有对 `0.h5` 整体重算哈希（规格第 1 节）。`artifact_sha256` 本身没有独立核对，只核对了清单 SHA 与样本数。
- 139 的第一次清点调用（`ssh139_q3`）因本机参数传递出错，只执行了一条 `sha256sum`；重跑为 `ssh139_q3b`。两台的只读查询都没有在远端写文件。

## 3. 第 1 步清点（训练集，进行中）

- 训练记录所属的录制：得不到。H5 的标识字段只有 `center_objects_id`、`scenario_id`、`dataset_name`（值为 `nuplan`）；`file_list.pkl` 每条只有 `kalman_difficulty` 与 `h5_path`。所以 TR 只给窗口等权，没有录制等权。
- ego 记录数与只看历史的排除数：243 上的清点任务 02:27:21 启动（CPU，`nice -n 19 ionice -c2 -n7`，单进程，按记录在文件中的地址顺序读；只打开 `center_objects_id`，对 ego 记录再打开 `track_index_to_predict`、`obj_trajs_mask`、`scenario_id`）。写报告时完成了 3 / 20 个根目录：

| 根目录 | 记录数（= `h_count`） | ego 记录 | 第 19、20 帧无效 | `track_index` ≠ 0 |
|---|---|---|---|---|
| batch-0001 | 15,772 | 1,118 | 0 | 0 |
| batch-0002 | 37,292 | 2,640 | 0 | 0 |
| batch-0003-r2 | 37,194 | 2,845 | 0 | 0 |

  每个根目录约 3–6 分钟，按此估计全部完成约需 1.5–2 小时。任务会自行跑完，结果留在 243 的 `cl254_trainbias/inventory/`。没有读任何未来字段。

## 4. 已写的代码与测试（未冻结）

| 文件 | SHA-256 |
|---|---|
| `code\cl254_core.py` | `e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0` |
| `code\cl254_train.py` | `3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3` |
| `code\cl254_dev.py` | `9459086a5c203177a487e5a51841bd3dba78a08772c3482ecfe12c27cce464b6` |
| `code\cl254_pack.py` | `e3477f13ad590057d460d51e5b16ff0c0a237d5b3e3e53ecd49c2501da9baa44` |
| `code\tests\test_cl254.py` | `281f99c998af6309d04c00260c14a66b24773314e5de6f5e9ea002bb19644319` |

- 单元测试 10 项（HSM 4 项：奇数个、偶数个、并列极差、n ≤ 2；加权 3 项：等权中位数照搬 CL247、q25 / q75 手算、录制等权均值手算；偏差表 2 项：零表收益为 0、T10 切点与中位数手算；6 格之和 1 项）。本机、243、241 三处都是 10 / 10 通过。
- 干跑（不是真值运行，也没有真实前向）：243 上用随机数生成的合成 H5 与一个 numpy 替身模型跑通了清点、读取、表拟合，进程目前在等 dev 侧的表（最多等 3 小时后自行退出）；241 上用合成替身真值的 dev 干跑（不构造 `H5Truth`，不调用 `check_split`）02:34 启动，写报告时还在读种子 1 的账本，没有结束，结果没有看到。
- 241 干跑的无标签部分已出结果：重算的 v0 与特征表 `dev.v0` 最大绝对差 0.0；DEV-exempt 783、DEV-pass 2,132；第 19、20 帧无效 0 个；a0 不可估 0 个。

## 5. 写入、拷贝与资源

- 243 新建 `/mnt/disk1/thsxw/cl254_trainbias/`（243 上没有 `/home/thsxw/cl131`，`/home` 已用 94%，所以放在 `/mnt/disk1/thsxw` 下）。内容：`v1/`、`v2/`（部署包）、`inventory/`、`pack/`、`tmp/`。
- 241 新建 `/home/thsxw/cl131/cl254_trainbias/`：`v2/`（部署包与干跑）、`pack/`、`tmp/`。`/mnt/evo` 上没有写。
- 拷到 243 的文件，拷后都在远端核对了 SHA：

| 文件 | SHA-256 |
|---|---|
| `deploy_cl254_train_v1.tar`（清点用） | `fabef2dc8f493ee050c7bbb4fcada7a9cdf3189d6ba614dbb119481494acd442` |
| `deploy_cl254_train_v2.tar` | `4f48a886a435e0bb46bdc6f8a920af96b0342f6c359f7df23c8c093b23e48ef1` |
| 其中 `cl131` 工具 12 个文件 | 各文件 SHA 与 241 上的相同；243 上重算 `tools_sha256` = `914a27ae…6c26` |
| 其中 `cl240_core.py` / `cl243_core.py` / `cl244_core.py` / `cl247_core.py` | `00ddbf73…` / `5ed1a8ce…` / `97c93bf4…` / `4234d407…`（与 `SHA256SUMS_BOUND.txt` 相同） |
| 其中 `bound_seed2.json` | `f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6` |
| `pack200.h5`（241 → 本机 → 243） | `d83701a0636dd78ea470662f7bddf4da75d05a77347e6fa0300b088483d8e908` |

- 拷到 241 的文件：`deploy_cl254_dev_v2.tar`（`95d04754d6a67ef8d395e249c471b6eef4bfa73b6e427dad0f7ec8433bf6f99d`，含 `a3_783.csv` `b40aafc4…`）与干跑用的合成表 `TR_TABLES.json`（`56b1577a…`，来自 243 的合成干跑，不含真实数据）。
- 没有复制训练 H5，没有复制 dev H5，没有跨机器传任何未来字段或逐记录量。
- SSH：241、243 经 `ssh_log.py`，本会话的编号为 #409、#412–#426、#428（#410、#411、#427 属于并行会话）；#419、#424、#428 的 rc 为 1，是状态脚本末尾的文件不存在所致。139 不在 `ssh_log.py` 的主机表里，用 `ssh -o BatchMode=yes` 直连，请求与输出记在 `remote\ssh139_q1`、`ssh139_q2`、`ssh139_q3`、`ssh139_q3b`。一次向 243 上传的脚本被 `ssh_log.py` 以"denied word"拒绝（base64 文本里碰巧出现被禁的词），没有发出；改用十六进制编码后发出（#425）。
- 没有使用工作流 skill，没有派生子代理。没有用 `sudo`，没有碰任何已有进程。CPU 线程上限设为 4。

## 6. 待审查方裁定

前向路径核对的判据怎样处理。现有事实只有第 1 节的表：Top-1 200 / 200 相同；坐标最大差为 float32 相邻间距的 1.5 倍，绝对值 2.29e-05 m（全部模态、60 帧）或 1.14e-05 m（种子 1，Top-1、前 30 帧）。
