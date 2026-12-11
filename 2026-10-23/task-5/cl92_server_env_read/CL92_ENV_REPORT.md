# CL v0.92 P3：服务器环境只读读取报告（变体 A）

状态：P2 一次 SSH 已用，P3 交付后停。本报告的读数只是 2026-10-31 该时刻服务器环境的观测，不是训练配置的冻结值。未部署、未安装、未清理、未训练、未验收，也没有第二次 SSH。CL96 G2 仍未批准。

依据：`APPROVAL_NOTE_CL_v0_92_P2.md`（4e1cfe2dbfb69cbf4bdb85c53f14559e2e762fb7639b92533fba19584c51508b）。

下文的 `L<n>` 都指 `evidence\server_env_read\metadata\attempt_01\stdout.jsonl` 的第 n 行。

## 0. 结论摘要

- **完整性不看退出码。** rc 0 和 `done: ok` 只说明脚本走完。逐项统计见 §2。
- **已取得：** 解释器、Python、内核、GPU 查询；purelib 与计划一致；15 个包的版本；20 个 purelib 文件和 11 个 UniTraj 文件的 SHA；`torch/version.py` 全文；21 个根的一层清单。
- **未取得版本值：** numpy、scipy 两行为 `denied`（元数据头部多个 `Name`，见 §4）。
- **文件名匹配未找到：** `lightning`、`lightning-fabric`、`natten`、`torch-scatter`、`torch-cluster`、`waymo-open-dataset-tf-2-12-0` 六行为 `absent`，不等于未安装。`lightning/` 下 6 个文件确认不存在（ENOENT）。
- **本次未读内容的，不足以闭合：** Adam 缺省、`MultiStepLR(verbose=True)`、`sampler`、`model_checkpoint` 等文件只有 SHA，本机也没有同 SHA 副本。环境变量实际取值、实际加载的 cuDNN 版本本次都没有读。见 §8。
- **可用的本机副本：** `trainer.py`、`fit_loop.py`、`training_epoch_loop.py`、`data_connector.py`、`dataloader.py` 与本机已有副本 SHA 完全一致，可以引用本机行号。

## 1. 执行记录

| 项 | 值 |
|---|---|
| runner | `tool_fix4\run_env_read.py` 24a067aa43a20bbd2f1a1fca01ee49fd414fb67ef97ea8c41c21a1c622e4b4c8（启动前重核） |
| stdin | `tool_fix4\stdin_metadata_only.py` b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b（启动前重核，runner 内部再核） |
| fix4 清单 | c5b1d9498ec33ad48ccbaf4b857336af9b50dbee77b8f550e638a95a31597a6c；108 项逐项相符 |
| 本地预检 | 12:51:30–12:51:36，退出码 5，`problems` 为空 |
| 用户确认 | 在看过预检结果后给出，原文存于 `PAYLOAD.json` 的 `confirmed` 字段 |
| 带确认运行 | 本机 12:53:13.99 启动 runner，12:53:20.33 结束 |
| SSH | 一次，无重试。运行前第二次扫描：VPN 已连接，无 ssh 客户端，无到该服务器的连接（`PAYLOAD.json` 的 `scan` 字段） |
| 远端命令 | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -` |
| 结果 | `returncode` 0，`timed_out` false，`has_done_row` true；stderr 0 B |

证据文件（`evidence\server_env_read\metadata\attempt_01\`）：

| 文件 | 大小 B | SHA-256 |
|---|---|---|
| `stdout.jsonl`（94 行） | 62,672 | 6614a79efc7fca22d0ae4ca8e1149f001aae7ab3e6a6827457d0d6279a98ba99 |
| `stderr.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `SSH_EXIT.json` | 59 | c7413172afaba79eb21e800eff217b3a492301cf9fa09b1f65d522b9ffb6d51d |
| `PAYLOAD.json` | 1,097 | 8b5a6eb24570ffa63cda97a177bb954af24d127a75fba875d89147b6583f3df9 |

## 2. 逐项状态统计

| `kind` | 行 | 计划数 | ok | absent | denied | unchecked | truncated |
|---|---|---|---:|---:|---:|---:|---:|
| `nvidia_smi` / `date` / `uname_r` / `boot_id` | L1–L4 | 4 | 4 | 0 | 0 | 0 | 0 |
| `env` | L5 | 1 | 1 | 0 | 0 | 0 | 0 |
| `purelib_scan` | L6 | 1 | 1 | 0 | 0 | 0 | 0 |
| `startup_file` | L7–L10 | 按扫描结果，4 | 4 | 0 | 0 | 0 | 0 |
| `package` | L11–L33 | 23 | 15 | 6 | 2 | 0 | 0 |
| `site_file` | L34–L59 | 26 | 20 | 6 | 0 | 0 | 0 |
| `site_text_file` | L60 | 1 | 1 | 0 | 0 | 0 | 0 |
| `source_file` | L61–L71 | 11 | 11 | 0 | 0 | 0 | 0 |
| `listing_note` | L72 | 1 | 1 | 0 | 0 | 0 | 0 |
| `root_listing` | L73–L93 | 21 | 21 | 0 | 0 | 0 | 0 |
| `done` | L94 | 1 | 1 | 0 | 0 | 0 | 0 |
| 合计 | | 94 | 80 | 12 | 2 | 0 | 0 |

没有 `section_error`、`refused` 或 `source_root` 行。

## 3. 解释器、系统与启动

| 读取项 | 值 | 状态 | 行 |
|---|---|---|---|
| GPU 查询 | `0, NVIDIA GeForce RTX 5090, 580.105.08, 32607 MiB, 7251 MiB`（已用 7,251 MiB，占用者本次未查） | ok | L1 |
| 服务器时间 | 2026-10-31T12:49:20+08:00（本机约超前 238–241 s，由落盘时刻粗估） | ok | L2 |
| 内核 | 6.8.0-136-generic，x86_64 | ok | L3、L5 |
| boot_id | 7658771b-7493-4a22-b3c4-0ed353b1a808（与 `CL90_REPORT.md` 第 94 行相同） | ok | L4 |
| 解释器 | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`（与 C-2R 配置第 203 行相同） | ok | L5 |
| Python | 3.10.22，conda-forge，GCC 14.4.0 | ok | L5 |
| purelib | `…/envs/unitraj_cu128/lib/python3.10/site-packages`，与计划一致，`purelib_problem` 为 null | ok | L5 |
| flags | `no_site=1`、`isolated=1`、`ignore_environment=1`、`no_user_site=1`、`dont_write_bytecode=1` | ok | L5 |
| prefix / base_prefix / exec_prefix | 三者都是 `…/envs/unitraj_cu128` | ok | L5 |
| 重模块（开始 / 结束） | `[]` / `[]`（只看 `sys.modules`） | ok | L5、L94 |

**`sys.path`（本次 -S 解释器路径，不是训练运行时路径）：** `…/lib/python310.zip`、`…/lib/python3.10`、`…/lib/python3.10/lib-dynload`（L5）。

**边界：**

- prefix 读数只是线索，不能单独确认 `pyvenv.cfg` 的有无。本次没有读该文件。
- stdin 头注释写的"site on"在 fix4 下不成立，以 L5 的 `no_site=1` 为准。
- 启动结论限于已测范围：本次 `no_site=1`，L7–L10 只读了文本，没有执行。这不代表所有启动调用都已审查。
- 训练运行如果不带 `-S`，下面这些 `.pth` 的 import 行属于需要另行考虑的启动配置。`__editable__` 的 finder 指向哪里，本次未读。

| 行 | 文件 | 状态 | 大小 B | SHA-256 | 文本 |
|---|---|---|---|---|---|
| L7 | `__editable__.metadrive_simulator-0.4.3.pth` | ok | 109 | `86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97` | `import __editable___metadrive_simulator_0_4_3_finder; __editable___metadrive_simulator_0_4_3_finder.install()` |
| L8 | `__editable__.scenarionet-0.0.1.pth` | ok | 93 | `95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138` | `import __editable___scenarionet_0_0_1_finder; __editable___scenarionet_0_0_1_finder.install()` |
| L9 | `_cuda_bindings_redirector.pth` | ok | 195 | `28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769` | `import _cuda_bindings_redirector` |
| L10 | `distutils-precedence.pth` | ok | 151 | `2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224` | `import os; var = 'SETUPTOOLS_USE_DISTUTILS'; enabled = os.environ.get(var, 'local') == 'local'; enabled and __import__('_distutils_hack').add_shim();` |

## 4. 包版本（元数据，不等于实际导入版本）

| 行 | 包 | version 字段 | 状态 | 候选条目 | 说明 |
|---|---|---|---|---|---|
| L11 | torch | 2.11.0+cu128 | ok | torch-2.11.0+cu128.dist-info |  |
| L12 | pytorch-lightning | 2.6.6 | ok | pytorch_lightning-2.6.6.dist-info |  |
| L13 | lightning | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L14 | lightning-fabric | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L15 | torchmetrics | 1.9.0 | ok | torchmetrics-1.9.0.dist-info |  |
| L16 | numpy | null | denied | numpy-2.2.6.dist-info | 元数据头部含 11 个 `Name`（numpy、lapack-lite、dragon4、libdivide、Meson、spin、tempita、OpenBLAS、LAPACK、GCC runtime library、libquadmath）和 1 个 `Version`（2.2.6），不满足"恰好一个"。这不是权限失败，是工具的 denied 归类。按现有代码不取值 |
| L17 | h5py | 3.16.0 | ok | h5py-3.16.0.dist-info |  |
| L18 | hydra-core | 1.3.7 | ok | hydra_core-1.3.7.dist-info |  |
| L19 | omegaconf | 2.3.1 | ok | omegaconf-2.3.1.dist-info |  |
| L20 | scipy | null | denied | scipy-1.15.3.dist-info | 元数据头部含 5 个 `Name`（scipy、OpenBLAS、LAPACK、GCC runtime library、libquadmath）和 1 个 `Version`（1.15.3），不满足"恰好一个"。这不是权限失败，是工具的 denied 归类。按现有代码不取值 |
| L21 | wandb | 0.30.0 | ok | wandb-0.30.0.dist-info |  |
| L22 | natten | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L23 | torch-scatter | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L24 | torch-cluster | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L25 | waymo-open-dataset-tf-2-12-0 | null | absent | — | 文件名匹配规则未找到条目，不等于未安装 |
| L26 | metadrive-simulator | 0.4.3 | ok | metadrive_simulator-0.4.3.dist-info |  |
| L27 | scenarionet | 0.0.1 | ok | scenarionet-0.0.1.dist-info |  |
| L28 | tqdm | 4.70.1 | ok | tqdm-4.70.1.dist-info |  |
| L29 | PyYAML | 6.0.3 | ok | pyyaml-6.0.3.dist-info |  |
| L30 | nvidia-cudnn-cu12 | 9.19.0.56 | ok | nvidia_cudnn_cu12-9.19.0.56.dist-info |  |
| L31 | nvidia-cublas-cu12 | 12.8.4.1 | ok | nvidia_cublas_cu12-12.8.4.1.dist-info |  |
| L32 | nvidia-cuda-runtime-cu12 | 12.8.90 | ok | nvidia_cuda_runtime_cu12-12.8.90.dist-info |  |
| L33 | nvidia-cuda-nvrtc-cu12 | 12.8.93 | ok | nvidia_cuda_nvrtc_cu12-12.8.93.dist-info |  |

**补充：**

- 只搜索了已核 purelib 里的条目；`absent` 只表示文件名匹配规则没找到，不能写成未安装。
- numpy、scipy 的 `version` 按现有代码保持 null，没有放宽。候选行里的 `meta_versions` 和条目名（2.2.6、1.15.3）只作线索。numpy 这个值与 `CL82_REPORT.md` 第 128–129 行的转述一致，但这不改变本行状态。
- `lightning_fabric/` 目录下的 3 个文件存在（L45–L47），而 `lightning-fabric` 没有匹配的元数据条目（L14）。这个目录由哪个发行包提供，本次无法判断。

## 5. 源码与配置文件 SHA

路径前缀省略。"本机同 SHA 副本"在 `D:\Codex`、本机 miniconda 和 Python39 目录内按文件名搜索后比较全文 SHA，相对路径从 `D:\Codex\2026-10-23\task-5\` 起算。Wayformer 指 `C:\Users\12254\miniconda3\envs\Wayformer\Lib\site-packages`。

| 行 | 文件（相对 purelib） | 状态 | 大小 B | SHA-256 | 本机同 SHA 副本 |
|---|---|---|---|---|---|
| L34 | `pytorch_lightning/trainer/trainer.py` | ok | 79058 | `1f3e0b423fb88e68dbb2b1852ed71bbbb59f4c4a136acfc9cb5b77679b8e0b7b` | `readonly_consumer_binding_20261026\originals\installed\pytorch_lightning\trainer\trainer.py` |
| L35 | `pytorch_lightning/callbacks/checkpoint.py` | ok | 361 | `b537ac7cf02b1edaace86432320754517d664a65f4ba4393528e3350898aaa73` | `Wayformer site-packages\pytorch_lightning\callbacks\checkpoint.py` |
| L36 | `pytorch_lightning/callbacks/model_checkpoint.py` | ok | 51584 | `1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798` | 未找到 |
| L37 | `pytorch_lightning/loops/fit_loop.py` | ok | 24259 | `abdd453bf55bc6008af72957c4f9d20c935b13e10321fa5aa7f93f5738b2450c` | `readonly_consumer_binding_20261026\originals\installed\pytorch_lightning\loops\fit_loop.py` |
| L38 | `pytorch_lightning/loops/training_epoch_loop.py` | ok | 28257 | `a423e9322af9d165fa4f44346d096616d80fde5da2e46404a4937c0429c4fe41` | `readonly_consumer_binding_20261026\originals\installed\pytorch_lightning\loops\training_epoch_loop.py` |
| L39 | `pytorch_lightning/trainer/connectors/callback_connector.py` | ok | 13074 | `e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb` | 未找到 |
| L40 | `pytorch_lightning/trainer/connectors/checkpoint_connector.py` | ok | 25298 | `db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80` | 未找到 |
| L41 | `pytorch_lightning/trainer/connectors/data_connector.py` | ok | 22889 | `edbab34fffc27f6848aab8ca6cf6fee42df68c6e299677ae7c87682fa707ed76` | `readonly_consumer_binding_20261026\supplement_01\originals\pytorch_lightning\trainer\connectors\data_connector.py` |
| L42 | `pytorch_lightning/plugins/io/checkpoint_plugin.py` | ok | 675 | `d725609878bc4d2e3f1fe59a5319203353da00eafa85a7b890fa431d2599ac58` | `Wayformer site-packages\pytorch_lightning\plugins\io\checkpoint_plugin.py` |
| L43 | `pytorch_lightning/plugins/io/torch_plugin.py` | ok | 680 | `155257f5cde1d81e790e45685f48e2d907b1c4650aadf18f0491741f7a389d1e` | `Wayformer site-packages\pytorch_lightning\plugins\io\torch_plugin.py` |
| L44 | `pytorch_lightning/utilities/data.py` | ok | 16873 | `9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39` | 未找到 |
| L45 | `lightning_fabric/utilities/seed.py` | ok | 6773 | `0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00` | 未找到 |
| L46 | `lightning_fabric/utilities/data.py` | ok | 23181 | `7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9` | 未找到 |
| L47 | `lightning_fabric/plugins/io/torch_io.py` | ok | 4214 | `40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c` | 未找到 |
| L48 | `lightning/pytorch/trainer/trainer.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L49 | `lightning/pytorch/callbacks/checkpoint.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L50 | `lightning/pytorch/callbacks/model_checkpoint.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L51 | `lightning/pytorch/loops/fit_loop.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L52 | `lightning/pytorch/loops/training_epoch_loop.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L53 | `lightning/pytorch/trainer/connectors/data_connector.py` | absent | — | null（ENOENT，缺失组件 `lightning`） | 未找到 |
| L54 | `torch/utils/data/dataloader.py` | ok | 81265 | `8417b5e9bfbcaba7e0e374b012e104d42155ff3e3a0c05ef3f864fa2f8d15d4c` | `readonly_consumer_binding_20261026\supplement_01\originals\torch\utils\data\dataloader.py` |
| L55 | `torch/utils/data/sampler.py` | ok | 12738 | `817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5` | 未找到 |
| L56 | `torch/utils/data/distributed.py` | ok | 6451 | `95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2` | 未找到 |
| L57 | `torch/optim/lr_scheduler.py` | ok | 103616 | `e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084` | 未找到 |
| L58 | `torch/optim/adam.py` | ok | 40198 | `7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6` | 未找到 |
| L59 | `torch/serialization.py` | ok | 87326 | `ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67` | 未找到 |
| L60 | `torch/version.py` | ok | 317 | `c5a512fcd13f6195c117da82802740abd5eafbec7b21709ed8d9babec6c9f5d9` | 未找到 |

`unitraj_root`（与 C-2R 配置第 2200 行相同）：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`。

| 行 | 文件（相对 `unitraj_root`） | 状态 | 大小 B | SHA-256 |
|---|---|---|---|---|
| L61 | `unitraj/train.py` | ok | 2626 | `0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3` |
| L62 | `unitraj/datasets/__init__.py` | ok | 604 | `0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485` |
| L63 | `unitraj/datasets/base_dataset.py` | ok | 52269 | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| L64 | `unitraj/datasets/autobot_dataset.py` | ok | 182 | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
| L65 | `unitraj/datasets/common_utils.py` | ok | 19831 | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
| L66 | `unitraj/models/__init__.py` | ok | 707 | `b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120` |
| L67 | `unitraj/models/autobot/autobot.py` | ok | 24180 | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
| L68 | `unitraj/models/base_model/base_model.py` | ok | 24146 | `86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65` |
| L69 | `unitraj/utils/utils.py` | ok | 1144 | `a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a` |
| L70 | `unitraj/configs/config.yaml` | ok | 1751 | `d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b` |
| L71 | `unitraj/configs/method/autobot.yaml` | ok | 1258 | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` |

这 11 个文件在本机都能找到同 SHA 副本。10 个可按字节一致引用 `readonly_consumer_binding_20261026\originals\project\unitraj\…`；`utils/utils.py` 在 `D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\time_source_audit_v1\source\UniTraj\unitraj\utils\utils.py`。

## 6. 产物根一层清单（列出 ≠ 验收）

21 个根都是 `ok`，都没有子目录、符号链接或单条错误，每个根都只有一个 `0.h5` 和一个 `file_list.pkl`。**任何文件都没有打开。**

第 0001 批根为 CLOSED_RESIDUAL 残留（C-2R 运行报告 307af6c5…）；旧 `train-s02-batch-0003-autobot-full` 为 CLOSED_RESIDUAL 残留（CL87）。哪个 0003 根进训练集由冻结记录定，不由本次读取定。

16 项名单指本次出现过的文件名并集：`0.h5`、`file_list.pkl`、`checker.stderr`、`checker.stdout.json`、`checker_plan.json`、`expected_set.json`、`full_sample.json`、`gate_report.json`、`identities.json`、`native.log`、`provenance.jsonl`、`supervisor_receipt.json`、`supervisor_receipt_expect.json`、`supervisor_receipt_verify.json`、`verification.json`、`writer_identity.json`。

| 行 | 根 | 状态 | 条目数 | `0.h5` B | `file_list.pkl` B | 一层合计 B | 相对 16 项名单缺少 |
|---|---|---|---|---|---|---|---|
| L73 | `train-s02-batch-0001-autobot-full` | ok | 8 | 10791865942 | 8641325 | 10810069986 | `checker.stderr`、`checker.stdout.json`、`expected_set.json`、`gate_report.json`、`supervisor_receipt.json`、`supervisor_receipt_expect.json`、`supervisor_receipt_verify.json`、`verification.json` |
| L74 | `train-s02-batch-0002-autobot-full` | ok | 16 | 25517982268 | 18721385 | 25576843740 | 无 |
| L75 | `train-s02-batch-0003-autobot-full` | ok | 7 | 25450915281 | 18037402 | 25492032726 | `checker.stderr`、`checker.stdout.json`、`checker_plan.json`、`expected_set.json`、`gate_report.json`、`supervisor_receipt.json`、`supervisor_receipt_expect.json`、`supervisor_receipt_verify.json`、`verification.json` |
| L76 | `train-s02-batch-0003-autobot-full-r2` | ok | 16 | 25450915281 | 18037405 | 25509171556 | 无 |
| L77 | `train-s02-batch-0004-autobot-full` | ok | 16 | 23195753653 | 16309683 | 23249299746 | 无 |
| L78 | `train-s02-batch-0005-autobot-full` | ok | 16 | 23460535814 | 17927221 | 23516222218 | 无 |
| L79 | `train-s02-batch-0006-autobot-full-r2` | ok | 14 | 28465508479 | 22365981 | 28520494594 | `expected_set.json`、`supervisor_receipt_expect.json` |
| L80 | `train-s02-batch-0007-autobot-full` | ok | 14 | 26045494934 | 18901288 | 26093801005 | `expected_set.json`、`supervisor_receipt_expect.json` |
| L81 | `train-s02-batch-0008-autobot-full` | ok | 12 | 22983657144 | 15399640 | 23024904036 | `expected_set.json`、`supervisor_receipt_expect.json`、`supervisor_receipt_verify.json`、`verification.json` |
| L82 | `train-s02-batch-0009-autobot-full` | ok | 16 | 24280183370 | 17435459 | 24335738170 | 无 |
| L83 | `train-s02-batch-0010-autobot-full` | ok | 16 | 24070850540 | 18182277 | 24126789722 | 无 |
| L84 | `train-s02-batch-0011-autobot-full` | ok | 16 | 23881299381 | 16350136 | 23936021092 | 无 |
| L85 | `train-s02-batch-0012-autobot-full` | ok | 16 | 23951767546 | 17121032 | 24006461995 | 无 |
| L86 | `train-s02-batch-0013-autobot-full` | ok | 16 | 23227904478 | 16173679 | 23280351307 | 无 |
| L87 | `train-s02-batch-0014-autobot-full` | ok | 16 | 24239802630 | 17194026 | 24295515121 | 无 |
| L88 | `train-s02-batch-0015-autobot-full` | ok | 16 | 29946097443 | 23118788 | 30014523053 | 无 |
| L89 | `train-s02-batch-0016-autobot-full` | ok | 16 | 21529060951 | 13875348 | 21577821263 | 无 |
| L90 | `train-s02-batch-0017-autobot-full` | ok | 16 | 29127133838 | 23470167 | 29195336662 | 无 |
| L91 | `train-s02-batch-0018-autobot-full` | ok | 16 | 25834077519 | 19864008 | 25893771690 | 无 |
| L92 | `train-s02-batch-0019-autobot-full` | ok | 16 | 25444767742 | 19038602 | 25504032232 | 无 |
| L93 | `train-s02-batch-0020-autobot-full` | ok | 16 | 21523569897 | 19049991 | 21576408279 | 无 |

观察：`train-s02-batch-0003-autobot-full` 与 `-r2` 的 `0.h5` 大小相同（25,450,915,281 B），`file_list.pkl` 差 3 B。大小相同不说明内容相同，本次没有哈希 H5。

## 7. 与本机环境对照（只列异同）

本机依据：`cl86_training_gate_prep\config\LOCAL_ENV_REPORT.md`（b1cc1fdd3b3f23b1056896cff575cba704033f0045a3010f50cbd8cb185c223c）。

| 项 | 服务器（行） | Python39 | miniconda 根 | Wayformer | 异同 |
|---|---|---|---|---|---|
| Python | 3.10.22（L5） | 3.9.13 | 3.12.7 | 3.9.25 | 都不同 |
| torch | 2.11.0+cu128（L11） | 2.8.0+cpu | 无 | 1.12.1 | 都不同 |
| pytorch-lightning | 2.6.6（L12） | 无 | 无 | 2.1.4 | 都不同 |
| lightning | absent（L13） | 无 | 无 | 无 | 都未见 |
| lightning-fabric | absent（L14） | 无 | 无 | 无 | 都未见条目；服务器有 `lightning_fabric/` 文件 |
| h5py | 3.16.0（L17） | 无 | 无 | 无 | 本机无 |
| numpy | null，`denied`（线索 2.2.6，L16） | 2.0.2 | 无 | 2.0.2 | 服务器未取值；线索与本机不同 |
| scipy | null，`denied`（线索 1.15.3，L20） | 1.13.1 | 无 | 1.13.1 | 服务器未取值；线索与本机不同 |
| hydra-core | 1.3.7（L18） | 无 | 无 | 无 | 本机无 |
| omegaconf | 2.3.1（L19） | 无 | 无 | 无 | 本机无 |
| wandb | 0.30.0（L21） | 无 | 无 | 无 | 本机无 |
| PyYAML | 6.0.3（L29） | 无 | 无 | 6.0.3 | 与 Wayformer 相同 |

其余包本机报告未列，未对照。

S2B 报告转述的"hydra 1.3.7、pytorch-lightning 2.6.6"与 L18、L12 数值相同，但那是 S2B mini 环境的读数，这里只记相同，不作其他引申。

## 8. CL v0.94 空位回填

| 空位（CL94 PARTIAL 节） | 本次读到 | 来源 | 是否足以闭合 |
|---|---|---|---|
| 解释器路径（3.7） | `…/envs/unitraj_cu128/bin/python`，3.10.22 | L5 | 足以回填观测值 |
| Lightning 包名 / 版本（3.7） | pytorch-lightning 2.6.6；`lightning` 未见，`lightning/` ENOENT | L12、L13、L48–L53 | 足以回填元数据值；实际导入版本未证 |
| `fit_loop` / `training_epoch_loop` SHA（3.7） | abdd453bf55bc6008af72957c4f9d20c935b13e10321fa5aa7f93f5738b2450c / a423e9322af9d165fa4f44346d096616d80fde5da2e46404a4937c0429c4fe41 | L37、L38 | 足以回填 |
| 钩子顺序（3.4） | 只有 SHA；本机同 SHA 副本可读 | L37、L38 | 可引用本机行号，见下 |
| 保存 / 恢复接口（3.7） | `trainer.py`、`checkpoint_connector.py`、`torch_plugin.py`、`checkpoint_plugin.py`、`torch_io.py` 的 SHA | L34、L40、L42、L43、L47 | 部分。`trainer.py` 可引用本机；`checkpoint_plugin.py`、`torch_plugin.py` 与 Wayformer 同 SHA；缺 `checkpoint_connector.py`、`torch_io.py`，须另批有界读取 |
| torch 版本（3.7） | 2.11.0+cu128 | L11、L60 | 足以回填元数据和 `version.py` 值 |
| `torch.version.cuda`（3.7） | `'12.8'`，来自 `version.py` 文本 | L60 | 足以回填文件常量；未 import |
| cuDNN 版本（3.7） | `nvidia-cudnn-cu12` 9.19.0.56 | L30 | 只有包元数据。`torch.backends.cudnn.version()` 本次未调用，实际加载版本未证 |
| `CUBLAS_WORKSPACE_CONFIG` 核定依据（3.7） | `nvidia-cublas-cu12` 12.8.4.1 | L31 | 只有包元数据；核定规则本身未读 |
| Trainer `precision` 缺省（3.7） | 本机同 SHA `trainer.py` 第 98 行：`precision: Optional[_PRECISION_INPUT] = None` | L34 | 参数缺省已知；`None` 解析成什么要读连接器，本次没有读 |
| `MultiStepLR(verbose=True)`（3.7） | `lr_scheduler.py` SHA | L57 | 不足。本机无同 SHA 副本，须另批有界读取或放入服务器测试组 |
| Adam 缺省（3.7） | `adam.py` SHA | L58 | 不足，同上 |
| DataLoader / sampler 行为（3.7） | `dataloader.py`、`sampler.py`、`distributed.py`、`data_connector.py`、PL 与 fabric 的 `data.py` SHA | L41、L44、L46、L54–L56 | 部分。`dataloader.py`、`data_connector.py` 可引用本机；其余缺；"单卡 auto 下的实际行为"要真实运行 |
| h5py 版本（3.7） | 3.16.0 | L17 | 足以回填元数据值；HDF5 库版本本次未读 |
| 环境变量白名单取值（3.7） | 无 | — | 未取得，本次没有读取项 |
| 真实 Trainer 回调（3.5） | `callback_connector.py`、`model_checkpoint.py`、`callbacks/checkpoint.py` SHA | L35、L36、L39 | 不足。本机只有 `callbacks/checkpoint.py` 同 SHA；真实回调检查仍属服务器测试组 |
| H5 真实布局（3.6） | 每根一层：一个 `0.h5`、一个 `file_list.pkl`，无子目录 | L73–L93 | 一层布局已知；`file_list.pkl` 内部和 `h5_path` 映射未读，须由冻结记录提供 |

**钩子顺序（本机同 SHA 副本的行号，文件为 `readonly_consumer_binding_20261026\originals\installed\pytorch_lightning\loops\`）：**

- `training_epoch_loop.py` 第 360 行：每步调用 `update_lr_schedulers("step", …)`；第 361–362 行：`_num_ready_batches_reached()` 时调用 `update_lr_schedulers("epoch", update_plateau_schedulers=False)`。
- `fit_loop.py` 第 482–484 行：`on_train_epoch_end`（非监控回调 → LightningModule → 监控回调）；第 488–491 行：之后再按条件调用 `update_lr_schedulers("epoch", update_plateau_schedulers=not self.restarting)`。

这只是源码行的位置，实际步进和保存时点的学习率、调度器状态仍要由 3.4 的里程碑测试比较。

## 9. 未决与需用户裁定

1. **是否需要变体 B。** 我的建议是暂不启用：A 已经拿到 `version.py` 的 CUDA 常量和 cuDNN / cuBLAS 包元数据。A 拿不到的只有实际加载版本，可以放进另批的服务器测试组登记。若 CL94 要求在测试前就有实际加载版本，再由你裁定。B 在 `-S` 下仍未验证，本次未使用。
2. **缺失源码怎么取。** 本机无同 SHA 副本的 `purelib` 文件有 13 个：`model_checkpoint.py`、`callback_connector.py`、`checkpoint_connector.py`、`pytorch_lightning/utilities/data.py`、`lightning_fabric/utilities/seed.py`、`lightning_fabric/utilities/data.py`、`torch_io.py`、`sampler.py`、`distributed.py`、`lr_scheduler.py`、`adam.py`、`serialization.py`、`torch/version.py`（最后一个的全文已在 L60）。需要裁定是否另批一次有界读取，或把相关问题并入服务器测试组。
3. **numpy、scipy 的版本值。** 本次按现有代码保持未取得。是否接受条目名线索，或在后续读取里取值，需要裁定。
4. **环境变量实际取值。** 本次没有读取项，闭合方式需要裁定。
5. **`.pth` 启动配置。** 训练入口是否沿用 site、如何处理 L7–L10 的 import 行，需要在 CL94 里写明。
6. **GPU 已用 7,251 MiB（L1）。** 占用者本次未查。任何 GPU 任务开始前仍须重新 `nvidia-smi`。
