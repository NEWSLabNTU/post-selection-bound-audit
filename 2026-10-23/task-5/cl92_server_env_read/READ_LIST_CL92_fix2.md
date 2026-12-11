# CL v0.92 读取清单 fix2（变体 A；P2 未批准，本清单未在服务器上运行）

取代 `READ_LIST_CL92_fix1.md`（原件保留）。绑定 stdin：`tool_fix2\stdin_metadata_only.py` `29baec12aa5759cc4db7e4cfa79c47442f4f66ec7c21cca7b0fbda8d1c513234`；runner：`tool_fix2\run_env_read.py` `741ceb5c0fc5e37fef73e96a6e13476cc1cfcf574503ddbb86e4d074a11ced29`。

远端命令：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -`，脚本经 stdin 送入。SSH 一次，超时 900 s，无重试。

## 输出顺序

| 序 | `kind` | 读什么 | 上限 / 拒绝条件 |
|---|---|---|---|
| 1 | `nvidia_smi` | `nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used --format=csv` | 超时 30 s；输出 64 KiB；失败只记录 |
| 2 | `date` | `date --iso-8601=seconds` | 同上 |
| 3 | `uname_r` | `uname -r` | 同上 |
| 4 | `boot_id` | `/proc/sys/kernel/random/boot_id` | 256 B |
| 5 | `env` | 解释器路径、版本、`os.uname()`、purelib 与期望值、flags、`sys_path`、prefix 系列、启动时重模块 | 不读文件 |
| 6 | `purelib_scan` | 已验证 purelib 一层；只保留 `*.pth`（按后缀）、`sitecustomize.py`、`usercustomize.py` 及元数据条目的名字。**只是启动配置线索，不证明覆盖所有启动钩子** | 5,000 项；超限不再读，包行全部 `unchecked` |
| 6a | `startup_file` | 上述启动文件的全文 SHA（最多读 16 MiB）、大小、展示前 4 KiB | 最多 64 个；链接逃出 purelib 则不读 |
| 7 | `package` ×23 | 点名包的元数据文件，**直接受控读取**，只解析头部 Name / Version；不调用查找器，不执行内容，只输出这两项和 SHA | 见下 |
| 8 | `site_file` ×26 | purelib 下 Lightning / fabric / torch 源码的 SHA、大小、链接状态 | 16 MiB 硬上限；未读全不给 SHA；链接逃出不读 |
| 9 | `site_text_file` ×1 | `torch/version.py` 的文本与 SHA | 文本 64 KiB |
| 10 | `source_root` | 只在验证失败时输出 | — |
| 11 | `source_file` ×11 | `unitraj_root` 下 UniTraj 文件的 SHA（含 `base_dataset.py`） | 同第 8 行 |
| 12 | `listing_note` | 列出 ≠ 验收的说明 | — |
| 13 | `root_listing` ×21 | 产物根一层：name / size / is_dir / is_symlink，**不打开文件** | 5,000 条目；根或路径组件是链接则不进入 |
| 14 | `done` | 结束时的重模块；命中则退出码 4 | — |

异常时另有 `section_error` 行，之后继续下一节。计划不合规只输出一行 `refused`，什么都不读，也不运行命令（退出码 3）。

## `package` 行的边界（fix2 改动在第一行）

| 情形 | 行为 |
|---|---|
| **`.egg-info` entry 是链接（无论指向哪里）** | **先 `lstat` 判断，直接 `unchecked`（`egg_info_is_symlink`），不探测目标** |
| `.egg-info` entry 是目录 / 普通文件 | 读 `PKG-INFO` / 读该文件本身 |
| `.dist-info` entry | 读 `METADATA`，经 `check_file`；链接逃出 purelib 则不读，**但目标仍被 `lstat`（见 `P1_FIX2_FINDINGS.md` §3）** |
| `.egg`、`.egg-link` | `unchecked`，不读、不追 |
| 单文件超 1 MiB | `truncated`，不读 |
| 多个候选（上限 8 个） | 全部列出，`version` 留空，不选第一份 |

包行结果的含义：`absent` 仅表示文件名匹配规则未找到条目，不能写成未安装；读到的值不是环境原子快照，也不是实际导入版本的证明。

## `status` 取值

| 值 | 含义 |
|---|---|
| `ok` | 完整取得 |
| `absent` | 确认不存在（仅 ENOENT）；包行见上 |
| `denied` | 无权或读取失败（EACCES、EIO 等，含命令非零退出、超时、元数据头部不合规） |
| `unchecked` | 未知或未检查（基目录未验证、链接被拒、非普通文件、不支持的布局、多个候选、Name 不符） |
| `truncated` | 未完整取得；`sha256` 为 null，除非全文件已读完、只是文本被截断 |

已知局限：同尺寸的内容变化检不出。

## 明细

与 `READ_LIST_CL92.md` 相同，`READ_PLAN.json` 字节未变：`package` 23 项、`site_file` 26 项、`source_file` 11 项、`root_listing` 21 项、`purelib_expected` 与 `source_root` 都没有改动。

列出 ≠ 验收：第 0001 批根为 CLOSED_RESIDUAL 残留（C-2R 运行报告 307af6c5…）；旧 `train-s02-batch-0003-autobot-full` 为 CLOSED_RESIDUAL 残留（CL87）；哪个 0003 根进训练集由冻结记录定，不由本次读取定。

## 不读

账本、dev 任何路径、H5 与 `file_list.pkl` 内容、回执、其他用户的任何东西、`.egg-link` 指向的目录、`.egg-info` 链接的目标。不调用 `torch.cuda.*`，不使用 `timedatectl`，不写文件，不安装。

## 变体 B（未授权）

只多一步：结束前设 `CUDA_VISIBLE_DEVICES=''`，`import torch`，读 `torch.__version__`、`torch.version.cuda`、`torch.backends.cudnn.version()`。stdin `c4c4863eae06dd369b6e3057590ef912202c84daebe5c63353f88a413ac74796`，需要另一条启动行。
