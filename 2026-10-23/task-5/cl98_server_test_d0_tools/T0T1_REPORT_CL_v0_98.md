# CL v0.98 T0＋T1 执行报告

结论：**T1 返回 1，是导入异常，imports 检查没有通过，也没有得到导入报告。** 原因是 `ModuleNotFoundError: No module named 'natten'`。这不是 rc 9，没有可据以提例外条目的结构化读数。工具退出 7。T0 和部署都完成了。工具已停：不重试、不发信号、不清理、未进入 T2。

## 1. 依据与执行

- 批准附言 `APPROVAL_NOTE_CL_v0_98_T0T1_execution.md` d91d5584f03a92f4c053e9efd376e15e6167f2f5e8045f3aa871125712420c0e。执行前核对七个绑定 SHA，全部相符；清单 89/89。
- 用户现场确认原文（逐字，已记入 `PAYLOAD.json`）：「确认」。带确认时再列示一次，问题列表为空。
- **SSH 恰好一次：** 本机 2026-10-31 19:33:46–19:34:22，rc 0，stderr 0 B，stdout 121 行（1,999,452 B），全部可解析，末行是 `done`，`remote_completion_unknown` = false。
- stdin c3ac2c3c7542df52e9dbc7b825af1bce1bd8e6230eb7b44cb792ec4944a4f4e2。
- 服务器时钟 19:29:48 +0800，比本机慢约 4 分钟；boot_id 与 G3 时相同（7658771b-7493-4a22-b3c4-0ed353b1a808）。

## 2. T1

| 项 | 值 |
|---|---|
| 配置 | `…/task_CL98_entry_rev3_t1/t1/t1_config.json`，96fc00e0531d44dbf18e6434b901e078ee7a104fb66b6244e5a67282cf4cb0a2，28,494 B，0444 |
| 取值 | `accelerator=cpu`；批准表为空；`CUDA_VISIBLE_DEVICES=`（空字符串）；`PYTHONHASHSEED=20261006`。运行前会话里这两个变量都未设置，没有冲突 |
| PID | 2405213；运行约 33 s，没有到等待上限 |
| 返回码 | **1** |
| stdout | 213 B（2e9bcae6…），完整。只有 3 行 `Cannot import knn_cuda / attention_cuda for MTR`，**没有 JSON 行** |
| stderr | 2,700 B（0b30e008…），完整，是一段 traceback |

**导入链（来自 traceback）：** `train_entry.py` 第 82 行 `import unitraj.datasets` → `datasets/__init__.py` 第 6 行 `SMART_dataset` → `unitraj.models.smart.smart_utils` → `models/__init__.py` 第 4 行 `fmae.trainer_mae` → `fmae/model_mae.py` → `fmae/layers/agent_embedding.py` 第 4 行 `from natten import NeighborhoodAttention1D`。

**为什么没有报告：** 这个异常发生在 `load_runtime` 里，入口没有捕获，所以既没有打印 JSON，也没有走到 `import_report`、绑定文件比对和批准表。下列内容**这次都没有取得**：模块路径、版本属性、六类环境问题、启动器记录的进程内比对、`torch.version.cuda`。

**可推断的（只来自源码顺序和 traceback，没有直接读数）：** `load_runtime` 第 77–80 行的 numpy、torch、pytorch_lightning、omegaconf 在第 82 行之前已成功导入；启动器和入口首行检查、`required_process_env` 比对已通过，否则到不了这里。

**没有问题的部分不能外推：** 这不说明这些包版本相符，也不说明 natten 是唯一缺口。CL92 里 `torch-scatter`、`torch-cluster`、`waymo-open-dataset-tf-2-12-0` 同样是 `absent`（文件名匹配未找到），它们是否会接着报错，这次走不到。

**rc 9 的复核规则：** 本次不是 rc 9，不适用。按附言第 6 点如实报告，没有补值、没有填例外，也没有继续 T2。

### 这不是全新的问题

- `cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`（180a388a…）第 32 行第 10 项记载过：导入需 `natten`、`torch_scatter`、`torch_cluster`、`waymo_open_dataset`，当时的处理是「4 个模块进程内占位」，状态「待补」。
- `cl94` 的 v2 偏离登记里搜不到 `占位` 或 `natten`，rev2、rev3 的入口也没有处理。**我在 rev2 和第一段交付里都没有发现这一点。** 我的夹具用假包，`unitraj` 的 `__init__` 也是我写的简化版，所以覆盖不到这条真实的导入链。这是测试的缺口。
- 上游 `unitraj/train.py` 第 7–8 行也是 `from models import build_model`、`from datasets import build_dataset`，走的是同样的包入口。
- 已绑定的写入外壳 `run_full_autobot_h5.py` 第 81–87 行用另一种做法：在 `sys.modules` 里预置 `unitraj` 和 `unitraj.datasets` 的空包，再按路径加载 `base_dataset`，从而绕开这些 `__init__.py`。

**影响：** 现有入口的 T1–T6 和真实运行分支都会停在同一处，因为 `load_runtime` 是共用的。这不影响已生成的 H5 和第 0001 批验收。

### 需要你裁定的路线（本次都没有做）

| 路线 | 做法 | 代价 |
|---|---|---|
| A 预置空包，直接加载 AutoBot 所需模块 | 入口仿照写入外壳的做法，不执行 `datasets`、`models` 的 `__init__.py` | 改入口；要逐项核 AutoBot 自身的导入链；与上游入口形成新的偏离，须登记 |
| B 进程内占位缺失模块 | 用占位模块补 `natten` 等（CL80 第 10 项的旧做法） | 改入口；占位掩盖真实依赖，范围依赖读到哪一个缺口 |
| C 在服务器环境安装缺失包 | `pip install` 到绑定环境 | 改环境，会改变已绑定的 purelib；`torch-scatter` 等还有版本匹配问题，风险最大 |

**我的建议是 A：** 有已绑定的先例，也不需要伪造第三方模块。但这只是建议，AutoBot 模块自身的导入链我还没有核完。无论选哪条，都需要新版工具、新部署目录和新批准：`task_CL98_entry_rev3_t1` 和 `evidence\t0t1\attempt_01` 都已存在。

## 3. 部署

`/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL98_entry_rev3_t1` 排他新建，11 个文件逐个回读，SHA 和 0444 全部相符。**目录原样保留在服务器上。** 工具写入的还有 `t1/t1_config.json`、`t1/t1.stdout`、`t1/t1.stderr`。

没有检查 T1 进程本身是否还写了别的文件（正常 site、`.pth`、第三方导入的副作用），工具不做目录普查。

## 4. T0

| 组 | 文件数 | 结果 |
|---|---|---|
| `.pth` | 4 | 全部与 CL92 相同；purelib 正好四个，扫描 346 个条目 |
| `unitraj_root` 绑定源文件（含两个 yaml） | 11 | 全部与 CL92 相同 |
| 12 份闭合清单源码 | 12 | 全部与 CL92 相同 |
| precision 解析链 | 6 | **全部读到**，首次观察，下表列出 |

配置规则：没有停止项，没有缺项。全文保存在 `files\t0\`。

| 首次观察文件（相对 purelib） | 大小 | SHA-256 |
|---|---|---|
| `pytorch_lightning/trainer/connectors/accelerator_connector.py` | 28,769 | ec39fac7ea9597a638d982123cdb442494866728b227ea91b70ce304712c702e |
| `pytorch_lightning/plugins/precision/precision.py` | 7,399 | 9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70 |
| `pytorch_lightning/strategies/strategy.py` | 25,609 | 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426 |
| `pytorch_lightning/strategies/single_device.py` | 3,316 | c5448852fb1f7db40b100f295cf55d7b9dbc4f2cfb445d1629f4d44a4be57c48 |
| `lightning_fabric/connector.py` | 28,432 | 20029e057d725d42c0daf57ac16d7ac9c24c8a39f08cdeaa1f28a30817a6452d |
| `lightning_fabric/plugins/precision/precision.py` | 5,592 | 80c1b205dbdf888fa3ca6fd45dbb82f096165f91007efed8d2430651aa6897a6 |

这些是首次观察，不算独立证明兼容性。这些文件是否足够闭合 precision 解析链，我没有分析。

## 5. 第 9–20 批回执

12 份回执都读到，SHA 全部等于已登记值，状态都是 COMMITTED，全文保存在 `files\receipts\`。

**`0.h5` 和 `provenance.jsonl` 的内容 SHA：12 批全部未找到。** 回执里只有大小：

| 批 | `0.h5` 大小（B） | `provenance.jsonl` 大小（B） |
|---|---|---|
| 0009 | 24,280,183,370 | 16,400,541 |
| 0010 | 24,070,850,540 | 16,278,269 |
| 0011 | 23,881,299,381 | 16,132,250 |
| 0012 | 23,951,767,546 | 16,172,211 |
| 0013 | 23,227,904,478 | 15,614,382 |
| 0014 | 24,239,802,630 | 16,336,733 |
| 0015 | 29,946,097,443 | 20,311,584 |
| 0016 | 21,529,060,951 | 14,501,052 |
| 0017 | 29,127,133,838 | 19,744,213 |
| 0018 | 25,834,077,519 | 17,484,967 |
| 0019 | 25,444,767,742 | 17,229,133 |
| 0020 | 21,523,569,897 | 14,604,080 |

- **登记：** 冻结记录草稿写「在服务器回执」，这一点被本次读取否定。
- **回执里有什么 SHA：** 目录整体的 `manifest_sha256`（`commit` 步骤）、`tree_state_sha256`、各外壳回执 SHA、`expected_set_sha256` 等，都不是这两个文件的内容哈希，不能替代（附言最后一段）。
- **未核实的线索：** 回执记录了 WRITE 外壳回执的 SHA，`supervisor.py` 第 311 行会写 `product_listing`。其中是否有这两个文件的 SHA，取决于 `hash_limit_bytes`，我没有核，也没有读。按批准本轮不扩读，等统一处理。

## 6. GPU

| 时点 | compute-apps |
|---|---|
| T1 前 | PID 3407802，`/mnt/disk1/teacup1117/envs/minddrive/bin/python`，7,086 MiB |
| T1 后 | 相同 |

本工具的进程没有出现在列表里。这只是两个时点的读数，不证明第三方导入没有调用 CUDA；stdout 里那 3 行 `knn_cuda` 提示来自 MTR 模块的导入，说明它们尝试加载过编译扩展，不是 GPU 调用的证据，但我也不能排除。

## 7. 这份报告不能说明的

- 本次 **imports 检查未通过**，GPU、真实 H5、恢复、训练更无从谈起。
- 不说明 natten 是唯一缺口。
- 不说明环境与上游兼容或不兼容，只说明这个入口在这个环境里走到了这一处。

## 8. 证据

`evidence\t0t1\attempt_01\`；再跑退出 4。

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | 1e5941655bd0ca0389bbec398cd6f1b9373cdcb0fb26048e779227f7f7b84f19 |
| `T0T1_JUDGEMENT.json` | a75da74ca29017b0a555d27e498436ac78a37b75a97c41c71c274b9c82dd969f |
| `SSH_EXIT.json` | f7f5cb2afcacec398a364b763111e87d3df6ed2efcd33a8d72440433351f7f39 |
| `attempt.json` | 9f6ac670288ebe912936a8b16f59a051002f7770137c1f1ffb7a6d2b9db56d65 |
| `PAYLOAD.json` | 174bda5d840cefc470c0395cd21900147d3ccc87595e95f75c532dc8994783e2 |
| `stdin.sha256` | 54bc3b427084c05a17ed413edf42eaac8494f62947a7412a5591608fc76c695b |
| `stderr.txt` | 空 |

确认前的列示：`evidence\local_scan\t0t1_scan_20261031T113055.915820.json` ef62d0c8e8e041051e96be4cecc67e6644cb48cddda015211d29775551713c04。
