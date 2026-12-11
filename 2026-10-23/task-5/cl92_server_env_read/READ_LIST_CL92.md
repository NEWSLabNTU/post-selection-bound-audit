# CL v0.92 读取清单（变体 A；P2 未批准，本清单未在服务器上运行）

绑定 stdin：`tool\stdin_metadata_only.py` `ce3333961b70298bf389e567ac0bc556449d3daac6bb1f10cf31c2d535e42a41`（内容由 `tool\READ_PLAN.json` + `tool\remote_env_read.py` 生成）。

远端命令：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -`，脚本经 stdin 送入。SSH 一次，超时 900 s，无重试。

## 输出顺序

| 序 | `kind` | 读什么 | 上限 / 拒绝条件 |
|---|---|---|---|
| 1 | `nvidia_smi` | `nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used --format=csv` | 超时 30 s；输出 64 KiB；失败只记录 |
| 2 | `date` | `date --iso-8601=seconds` | 同上 |
| 3 | `uname_r` | `uname -r` | 同上 |
| 4 | `boot_id` | `/proc/sys/kernel/random/boot_id` | 256 B |
| 5 | `env` | 解释器路径、版本、`os.uname()`、purelib 与期望值、flags、`sys_path`、prefix 系列、启动时重模块 | 不读文件 |
| 6 | `purelib_scan` | purelib 一层，只保留 `*.pth`、`sitecustomize.py`、`usercustomize.py` 的名字（**提示 §3.2 未列，见 findings §5 第 3 条**） | 5,000 条目、64 个启动文件；超限不再读 |
| 6a | `startup_file` | 上述文件的 SHA、大小、前 4 KiB | 单文件哈希上限 16 MiB；链接逃出 purelib 则不读 |
| 7 | `package` ×23 | 只在已验证 purelib 内查 dist-info 的 Version | 基目录未验证或列举失败：`unchecked` |
| 8 | `site_file` ×26 | purelib 下 Lightning / fabric / torch 源码的 SHA、大小、链接状态 | 16 MiB；链接逃出不读 |
| 9 | `site_text_file` ×1 | `torch/version.py` 的文本与 SHA | 文本 64 KiB |
| 10 | `source_root` | 只在验证失败时输出 | — |
| 11 | `source_file` ×11 | `unitraj_root` 下 UniTraj 文件的 SHA（含 `base_dataset.py`） | 16 MiB；链接逃出不读 |
| 12 | `listing_note` | 列出 ≠ 验收的说明 | — |
| 13 | `root_listing` ×21 | 产物根一层：name / size / is_dir / is_symlink，**不打开文件** | 5,000 条目；根或路径组件是链接则不进入 |
| 14 | `done` | 结束时的重模块；命中则退出码 4 | — |

异常时另有 `section_error` 行，之后继续下一节。计划不合规只输出一行 `refused`，什么都不读，也不运行命令（退出码 3）。

## `status` 取值

| 值 | 含义 |
|---|---|
| `ok` | 完整取得 |
| `absent` | 确认不存在（仅 ENOENT；包为「purelib 中没有」） |
| `denied` | 无权或读取失败（EACCES、EIO 等，含命令非零退出、超时） |
| `unchecked` | 未检查（基目录未验证、链接被拒、非普通文件） |
| `truncated` | 未完整取得 |

## 明细

**package（23）：** torch、pytorch-lightning、lightning、lightning-fabric、torchmetrics、numpy、h5py、hydra-core、omegaconf、scipy、wandb、natten、torch-scatter、torch-cluster、waymo-open-dataset-tf-2-12-0、metadrive-simulator、scenarionet、tqdm、PyYAML、nvidia-cudnn-cu12、nvidia-cublas-cu12、nvidia-cuda-runtime-cu12、nvidia-cuda-nvrtc-cu12。

**purelib_expected：** `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages`

**site_file（26，相对 purelib）：**
- `pytorch_lightning/`：trainer/trainer.py、callbacks/checkpoint.py、callbacks/model_checkpoint.py、loops/fit_loop.py、loops/training_epoch_loop.py、trainer/connectors/callback_connector.py、trainer/connectors/checkpoint_connector.py、trainer/connectors/data_connector.py、plugins/io/checkpoint_plugin.py、plugins/io/torch_plugin.py、utilities/data.py
- `lightning_fabric/`：utilities/seed.py、utilities/data.py、plugins/io/torch_io.py
- `lightning/pytorch/`：trainer/trainer.py、callbacks/checkpoint.py、callbacks/model_checkpoint.py、loops/fit_loop.py、loops/training_epoch_loop.py、trainer/connectors/data_connector.py
- `torch/`：utils/data/dataloader.py、utils/data/sampler.py、utils/data/distributed.py、optim/lr_scheduler.py、optim/adam.py、serialization.py

**source_root：** `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`（配置第 2200 行）

**source_file（11，相对 source_root）：** unitraj/train.py、unitraj/datasets/\_\_init\_\_.py、unitraj/datasets/base_dataset.py、unitraj/datasets/autobot_dataset.py、unitraj/datasets/common_utils.py、unitraj/models/\_\_init\_\_.py、unitraj/models/autobot/autobot.py、unitraj/models/base_model/base_model.py、unitraj/utils/utils.py、unitraj/configs/config.yaml、unitraj/configs/method/autobot.yaml

**root_listing（21，均在 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/` 下）：** train-s02-batch-0001-autobot-full、0002、0003、0003-autobot-full-r2、0004、0005、0006-autobot-full-r2、0007 至 0020（未注明后缀的都是 `-autobot-full`）。

列出 ≠ 验收：第 0001 批根为 CLOSED_RESIDUAL 残留（C-2R 运行报告 307af6c5…）；旧 `train-s02-batch-0003-autobot-full` 为 CLOSED_RESIDUAL 残留（CL87）；哪个 0003 根进训练集由冻结记录定，不由本次读取定。

## 不读

账本、dev 任何路径、H5 与 `file_list.pkl` 内容、回执、其他用户的任何东西。不调用 `torch.cuda.*`，不使用 `timedatectl`，不写文件，不安装。

## 变体 B 的差别

只多一步：结束前设 `CUDA_VISIBLE_DEVICES=''`，`import torch`，读 `torch.__version__`、`torch.version.cuda`、`torch.backends.cudnn.version()`。stdin `123038a381661abd006a8aa490880336715e54702a0608474ed84afba4a7fd02`，需要另一条启动行。
