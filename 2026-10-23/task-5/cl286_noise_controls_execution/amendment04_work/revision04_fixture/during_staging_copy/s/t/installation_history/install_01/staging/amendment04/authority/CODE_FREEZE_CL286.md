# CL286 代码冻结记录

**状态：已冻结。** 八道无真值闸全部通过，正幅预测逐文件封存。签署时间 **2026-11-19 14:36 +08:00**（本机时钟；与 241 的偏差见 §9）。签署方：Claude Code（执行方）。

冻结后到真值阶段由审查方另行派发为止，下列代码、配置、部署包、闸记录和预测文件都不改。真值读取次数为 0，没有打开 H5。访问日志本阶段没有追加。

第一阶段的快照（未冻结版）原样保存在 `stageA/CODE_FREEZE_CL286_stageA_snapshot.md`，SHA `e2f3a0900836271f46f64cd876ff2baf3aa38fb9053fa4683023cac6fbf76341`。

## 1. 依据

| 文件 | SHA-256 |
|---|---|
| `SPEC_CL286_v0_3.md` | `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7` |
| `PROMPT_CL286_v0_3.md` | `56aead971723a7ae1a15e7f567c67879c4010b5932d652a6e5659bdf1dff44b3` |
| `BOUND_FILES_CL286_v0_3.txt` | `df0e22e98573387456b823b1da7a881757ad5e2ba486a4c517ea1454ee959e6c` |
| `SUPPLEMENT_01_SPEC_CL286_v0_3.md` | `6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b` |
| `PROMPT_CL286_DISPATCH_STAGE_B.md` | `26a0a392ca1f3a37134c279e0d7c4b6286587da60a1d32f1a763632911e2ad89` |

开工时五份文件都与派发给出的 SHA 一致。

另有用户在运行中补充的三项要求（2026-11-18 约 23:10）：R 的调查加无标签量 T1D 并写进本记录（§6.4）；诊断进程的开工条件为卡上剩余 ≥ 8 GiB，或等自己的三个进程退出（§6.3）；记录 241 与本机的时钟偏差（§9）。

## 2. 卡与同卡进程

- **所用的卡：241 GPU 1**（RTX 5090，总线 `00000000:04:00.0`）。driver 610.57.04；进程内 torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900。
- 开工时（2026-11-18 约 20:13，#487）GPU 1 剩余 15,593 MiB，GPU 0 剩余 9,444 MiB，按"剩余 ≥ 8 GiB"选 GPU 1。批大小没有改动，始终 B = 128。
- 开工时 GPU 1 上的其他进程：
  - PID 588710，10,258 MiB。**更正：** 第一阶段报告和本阶段早先的消息把它写成他人的进程。实为本账号 `thsxw` 的 WOMD 种子 20261008 v2 训练（`/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/train_entry.py`，2026-11-18 05:04:15 启动）。
  - PID 301670，6,264 MiB，用户 `waynecheng191`。
- GPU 0 上为 vLLM（PID 1923480）与 `sf_server`；本任务没有用 GPU 0。
- 没有动任何其他进程。唯一一次发信号是 2026-11-18 23:33:17 对本任务自己的旧等待脚本 PID 519902 发 SIGTERM，经用户批准（"批准终止 PID 519902"），ssh_log #498，先核对了用户、命令行和 SSH 客户端端口。

## 3. 目录

| 角色 | 路径 |
|---|---|
| WORK | `/home/thsxw/cl131/cl286_noise_controls_execution/`（`code_b/` 为部署代码，`stageB/gates/` 为闸记录，`stageB/runs/` 为正幅记录，`stageB/logs/` 为日志） |
| DATA | `/home/thsxw/cl131/cl286_noise_controls_data/`（补充 01 第 1 条；新建，与已有目录不重名） |

- `/mnt/evo` 上没有写任何 CL286 产物。第一阶段在 `/mnt/evo/thsxw/cl286_noise_controls_execution/k_test` 写的回声测试数据（60 个文件，约 22 MB）在本阶段开工时删除，删除前后各列了一次清单（补充 01 第 6 条，ssh_log #487，`stageB/records/s10_stdout.txt` 第 49–357 行）。删除后该目录不存在。
- DATA 合计 132,991,315,968 B。其中封存的正幅预测 132,790,457,160 B（`N1/`、`N1b/`、`N2/`）；其余约 200.9 MB 为：
  - `k_test/`：本阶段重跑闸 K 的回声桩输出；
  - `smoke/`：开工冒烟（6 窗）；
  - `V/`：闸 V 的逐片目录，已逐片删空。

  这三个目录都不是预测，不在封存清单内，也不删（补充 01 第 5 条：交付核实前不删）。
- 结束时 `/home` 剩余 **5,680,950,403,072 B**（`stage.rc` 的 `end=` 行，14:21:50）。全程高于 1 TB 停止线。

## 4. 代码与部署（本机 = 241，逐字节一致）

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `cl286_forward.py` | `713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2` | 生产前向；与第一阶段只差第 37 行 |
| `cl286_gpu.py` | `728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e` | 本阶段新增：R、V、正幅、封存 |
| `cl286_analysis.py` | `8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b` | 与第一阶段相同 |
| `cl286_gates.py` | `8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535` | 与第一阶段相同 |
| `cl286_constructed.py` | `4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6` | 与第一阶段相同 |
| `tests/cl286_reference.py` | `cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69` | 与第一阶段相同 |
| `tests/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 空文件 |
| 部署包 `stageB/deploy/deploy_b1.tar` | `f2495d824980be7a568ea0c8a00868d73eda2c1ef1acc3d1ec283f2da0e075b4` | 241 上同一 SHA（#487） |
| 部署清单 `deploy_b1.manifest.sha256` | `2c3c3b0ad810ff6fd3ebf1a85f73c31168b4c4221f0d485e816adff1466f261f` | |
| `stageB/build_deploy.py` | `5987a5a48bcaec9adecf8d678f2862ec9d501feb1e1c01163d2d06d4c1c07285` | |
| 驱动脚本 `stageB/ssh/run_stageB.sh` | `093ab5ace794c443df6595742e032605a998333309481aa1f22d291a32e37bc6` | PID 2086099，20:15:10 启动，14:21:50 结束 |
| R 调查 `stageB/code/cl286_rinv.py` | `bf75c99affa9febe2b9f10022b2f86daa3295523cd20532fecc9bc48b26b78a7` | 只做诊断，不写预测，不参与封存 |
| R 调查启动 `stageB/ssh/rinv_run.sh` | `b174d301bd5bf680506417afa6464d5985f3fc173d1fbc40116984786081cc97` | |
| CL131 tools 树 | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` | 运行时加载自 `formal_s20261007/code` |

每份闸记录和每份 POS 记录里都写有上述六个代码文件的 SHA、缓存头和三颗账本头。30 份 POS 记录的 `cl286_forward.py` 都是 `71361670…`，`cl286_gpu.py` 都是 `728a5ff4…`。

**`cl286_forward.py` 生产入口（文件:行）：** 只改了第 37 行，函数位置与第一阶段相同。

| 函数 | 行 |
|---|---|
| `draw_vectors` | 77–86 |
| `shift_row` | 89–101 |
| `noise_moves` | 104–111 |
| `build_noise_rows` | 114–124 |
| `forward_noise_window` | 136–174 |
| `disk_guard` | 228 起 |
| `write_shard` | 235–244 |
| `read_noise_shard` | 247–255 |
| `run_noise` | 258–305 |
| `run_n2` | 362 起 |

**`cl286_gpu.py` 入口（行）：**

| 函数 | 行 | 函数 | 行 |
|---|---|---|---|
| `load_adapter` | 102 | `r_call_chain` | 141 |
| `cmd_r` | 170 | `side_compare` | 252 |
| `cmd_v` | 259 | `cmd_rv` | 345 |
| `share_dir` | 377 | `cmd_pos` | 383 |
| `seal_share` | 407 | `cmd_seal` | 491 |

适配器前向：`formal_s20261007/code/cl131/model_adapter.py:52–62`。

**运行配置：**

- 环境：`CUBLAS_WORKSPACE_CONFIG=:4096:8`，`CUDA_VISIBLE_DEVICES=1`，`torch.use_deterministic_algorithms(True)`，`cudnn.deterministic=True`，`cudnn.benchmark=False`，`float32_matmul_precision='highest'`。
- 解释器：`/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`（Python 3.10.22，numpy 2.2.6）。
- 优先级：前向 `nice -n 10`，封存 `nice -n 19` 且不用 GPU。

## 5. 补充 01 的代码改动与各闸是否受影响

**唯一改动的一行：** `cl286_forward.py` 第 37 行。

```
- PAUSE_FREE_BYTES = 70 * (1 << 30)   # /mnt/evo 低于 70 GB 不写
+ PAUSE_FREE_BYTES = 10 ** 12         # 补充 01 第 2 条：DATA 在 /home；/home 低于 1 TB 即停
```

其余几条不改生产代码，由新文件 `cl286_gpu.py` 和驱动参数实现：

- 补充 01 第 1 条：输出路径是驱动参数，DATA 指向 `/home`。
- 补充 01 第 3 条：V 逐片写、比、删。
- 补充 01 第 4 条：R 在内存里比较。

| 闸 | 是否受影响 | 处理与理由 |
|---|---|---|
| P（零幅逐字节） | 未受影响 | 只调用取角、位移和建行（`draw_vectors`、`shift_row`、`build_noise_rows`），不调用 `disk_guard`、`write_shard`，不写盘。`cl286_gates.py` 与这些函数逐字节未变。第一阶段记录有效。 |
| T（正幅张量参照） | 未受影响 | 同上，只在内存里与独立参照比较。 |
| U（独立重抽向量） | 未受影响 | 同上，只比较向量。 |
| K（写读往返与计数） | **受影响，已重跑** | K 经生产 `run_noise` / `run_n2` 调用 `disk_guard`、`write_shard`、`read_noise_shard`（`cl286_gates.py:397,437,487`），暂停线常数和写盘位置都变了。本阶段在新 DATA 下全量重跑并通过（§6.1）。 |
| 伪真值 | 未受影响 | 只读缓存 S0 与构造轨迹，在内存里打分；`cl286_analysis.py`、`cl286_constructed.py` 逐字节未变；不写预测分片。第一阶段记录有效。 |
| R、V、第 8 闸 | 本阶段首次运行 | 按补充 01 第 3、4、5 条实现，见 §6–8。 |

合成测试：`cl286_constructed.py` 的 75 项构造检查只覆盖打分与归约，不经过写盘路径，文件未改，因此不重跑。

## 6. 八道闸

| 闸 | 记录（本机副本） | SHA-256 | 结论 |
|---|---|---|---|
| P | `stageA/records/gates/GATE_P.json` | `f78b9499f3d72a3fcc27444736eecba5d66704968d7bc395eb326ea64e8a82eb` | 通过（第一阶段） |
| T | `stageA/records/gates/GATE_T.json` | `9bc78fc8f45ab24b907beac88688f3ad62b9348cb8d69b48ae33781962a43fa3` | 通过（第一阶段） |
| U | `stageA/records/gates/GATE_U.json` | `3843ca2008d2711d24c69e9976126d4eef69cef908c5fe51efa75d53354a7b80` | 通过（第一阶段） |
| K | `stageB/fetched/s29/gates/GATE_K.json` | `aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff` | **通过（本阶段重跑）**，取代第一阶段的 `4ecda69e…` |
| 伪真值 | `stageA/records/gates/GATE_PSEUDOTRUTH.json` | `1eaf868ee56851c25a8ee88c980b4613d9e8ea93451ca4bf5edad52113f4180e` | 通过（第一阶段） |
| R | `stageB/fetched/s19/gates/GATE_R.json` | `8aa69eaefe9f472f0679de1c1650cc2f0e678f4cb18f48bf83374093fc4be246` | 通过 |
| V | `stageB/fetched/s19/gates/GATE_V.json` | `86a2df43bf8946b283d487ce066091742bfbf1c55f10956d799199c0b685a1f0` | 通过 |
| 第 8 闸（封存） | `stageB/fetched/s29/gates/GATE_SEAL.json` | `a229d86b9a53bcb043fe9537506cddb676582131fe6b419952c1fff5d63752a2` | 通过 |

本阶段记录逐字节取回自 241 `/home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/`（ssh_log #528、#578），本机与 241 的 SHA 相同。所有记录都写有 `truth_read: false`。

**分种子记录：**

| 记录 | 20261006 | 20261007 | 20261008 |
|---|---|---|---|
| `GATE_R_<seed>.json` | `1b33981a4a42b79112c3db54cae2eee0680f29188401d9bb68f49f7fb1c816c3` | `b4ac3943b8754e7f79abcea4b23fd95bb79dbe57628ce77b462d459777056ba6` | `517fbeaea90eee30f704e25949b6893e002fd2ba0e2a1f9e0d6f0c23434aecbb` |
| `GATE_V_<seed>.json` | `e1f6e14629d15d4b397e78eb6a91abae7aa711dd294500154cb0ffdc85bb34f3` | `3049efab5d3bd37d0543e20923491c59bb01f454af9915f72035f376030d9469` | `140300b16a876c2cfd2734ab087fe00b5f4dcfbbd5d3ede60b6909e5f9c2a5db` |
| `V_<seed>.jsonl`（逐片 SHA 与结论） | `2e9173afc74d56865228925a2811d9ec498f0edc1317a6d29544eea239bd0431` | `402041efe183aa93a01b09e9dfbe61c9ac85d63c6bbfec9246ded742e1f107e8` | `350df1b4065f6d47f3d9502c209539fb45683575917bf38e663d1d9888e9cc5f` |
| `R_INV_WINDOWS_<seed>.jsonl` | `a66960e293ded0a45565e77da4d07302b4f6c3d6c4af687c1b289ad0eccfa87e` | `b6fa5624b96656d2ce740f7b90bcff43cafefb3316fb91be447c85357e5d353f` | `c604c0e8ce400236dd7b5c45ed245d9b7b777a42ccf45ee9a7c0b62a408e69d2` |

`R_INVESTIGATION.json`：`23a2cb4d12cdca218876ab7e0768d18870406f697d81f45d8297423468dbb4c6`。

驱动状态文件 `stage.rc`：`cee40af2d77594276eb9eba904499d7d149397fd825caed0b373afd3e7f4224c`。其中所有子作业 rc=0：`k_rc=0`、`rv_rc=0`、30 个 `pos_* rc=0`、`seal_rc=0`。

### 6.1 闸 K（重跑）

- 时间：2026-11-18 20:15:11 – 22:22:10（7,618 s），不调用模型。
- 覆盖：三颗种子 × 30 份，每颗 2,915 窗；失败 0；跨种子身份一致。
- 输出写在 `DATA/k_test/`。

### 6.2 闸 R

- 每颗种子一遍 N1 零幅路径，覆盖 2,455 个可替换窗、14,066 批、1,647,996 行。
- 三颗合计 42,198 批、4,943,988 行。另有 460 窗 L=0，没有可替换行。
- 在裁成 xy30 之前取六模态、60 帧的 float32 xy，与正式 S0 逐分量比较。
- 用时：37:36、37:36、40:10。

| 种子 | 最大轨迹差（m） | 模态概率最大差 | 存储 xy30 最大差（m） | Top-1 不同数 |
|---|--