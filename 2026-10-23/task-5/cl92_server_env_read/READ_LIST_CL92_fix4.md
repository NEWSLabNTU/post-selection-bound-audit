# CL v0.92 读取清单 fix4（变体 A；P2 未批准，本清单未在服务器上运行）

取代 `READ_LIST_CL92_fix3.md`（原件保留）。绑定 stdin：`tool_fix4\stdin_metadata_only.py` `b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b`（与 fix3 字节相同）；runner：`tool_fix4\run_env_read.py` `24a067aa43a20bbd2f1a1fca01ee49fd414fb67ef97ea8c41c21a1c622e4b4c8`。

远端命令（**fix4 改动：加 `-S`**）：`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -`，脚本经 stdin 送入。SSH 一次，超时 900 s，无重试。

## 解释器启动（fix4）

本次明确采用 `-S` 收窄变体 A 的行为。旧清单披露过的 site / `.pth` 启动副作用，在此版本下不再发生：

- 启动阶段：不自动处理 `.pth`，不执行其 import 行，不自动导入 `sitecustomize` / `usercustomize`。
- `-I` 继续生效：忽略 `PYTHON*` 环境变量和用户 site，工作目录不进 `sys.path`。
- stdin 内的头注释仍写着 site 开启，字节未改，**该句在 fix4 下不成立**，以本清单和 `P1_FIX4_FINDINGS.md` §2 为准。

## 输出顺序

| 序 | `kind` | 读什么 | 上限 / 拒绝条件 |
|---|---|---|---|
| 1 | `nvidia_smi` | `nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used --format=csv` | 超时 30 s；输出 64 KiB；失败只记录 |
| 2 | `date` | `date --iso-8601=seconds` | 同上 |
| 3 | `uname_r` | `uname -r` | 同上 |
| 4 | `boot_id` | `/proc/sys/kernel/random/boot_id` | 256 B |
| 5 | `env` | 解释器路径、版本、`os.uname()`、purelib 与期望值、flags（应见 `no_site=1`）、`sys_path`、prefix 系列、启动时重模块 | 不读文件。**`sys_path` 是本次 `-S` 解释器路径，不是训练运行时路径** |
| 6 | `purelib_scan` | 已验证 purelib 一层；只保留 `*.pth`（按后缀）、`sitecustomize.py`、`usercustomize.py` 及元数据条目的名字。**只是启动配置线索，不证明覆盖所有启动钩子** | 5,000 项；超限不再读，包行全部 `unchecked` |
| 6a | `startup_file` | 上述启动文件的全文 SHA（最多读 16 MiB）、大小、展示前 4 KiB。**只读文本，不执行** | 最多 64 个；链接只查自身和 `readlink` 文本，不打开 |
| 7 | `package` ×23 | 点名包的元数据文件，**直接受控读取**，只解析头部 Name / Version；不调用查找器，不执行内容，只输出这两项和 SHA | 见下 |
| 8 | `site_file` ×26 | purelib 下 Lightning / fabric / torch 源码的 SHA、大小、链接状态 | 16 MiB 硬上限；未读全不给 SHA；经统一检查 |
| 9 | `site_text_file` ×1 | `torch/version.py` 的文本与 SHA | 文本 64 KiB；经统一检查 |
| 10 | `source_root` | 只在验证失败时输出 | — |
| 11 | `source_file` ×11 | `unitraj_root` 下 UniTraj 文件的 SHA（含 `base_dataset.py`） | 同第 8 行 |
| 12 | `listing_note` | 列出 ≠ 验收的说明 | — |
| 13 | `root_listing` ×21 | 产物根一层：name / size / is_dir / is_symlink，**不打开文件** | 5,000 条目；根或路径组件是链接则不进入 |
| 14 | `done` | 结束时的重模块；命中则退出码 4 | — |

异常时另有 `section_error` 行，之后继续下一节。计划不合规只输出一行 `refused`，什么都不读，也不运行命令（退出码 3）。

## 结果的读法（P3 须遵守）

**`rc 0` 或 `done: ok` 不代表读取齐全。** 服务器 purelib 若与计划不符（`purelib_differs_from_plan`，比如环境里有 `pyvenv.cfg`，`-S` 下 prefix 会变），第 6–9 行全部记 `unchecked`，其他独立章节继续，脚本仍可能 `rc 0`。P3 必须逐项汇总状态，不得现场放宽或补查。

## 统一文件检查（`check_file`，第 6a、7、8、9、11 行都经过它）

1. 纯文本：路径含 `..` 组件 → `dotdot_in_path`；不按组件属于已核 base → `outside_verified_base`。此步不调用文件系统。
2. 从已核 base 向下逐级 `lstat`，中间组件须是真实目录，否则 `component_not_directory`。
3. 任一级是链接 → 只读该链接自身的目标文本（`link_path`、`link_target`），`unchecked` / `symlink_refused`。内部、外部、相对、链式、循环一律拒绝，不解析落点，不探测目标。
4. 全部通过后：最终须是普通文件（否则 `not_a_regular_file`），再做大小检查和有界读取。

真实环境中经内部链接存放的文件这次读不到，记 `unchecked`，这是接受的信息缺失。

## `package` 行的边界

| 情形 | 行为 |
|---|---|
| `.dist-info` entry | 读 `METADATA`，经统一检查 |
| `.egg-info` entry | 先 `lstat` 判断类型：目录读 `PKG-INFO`，普通文件读其本身，链接由统一检查拒绝 |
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

已知局限：同尺寸的内容变化检不出；逐级检查不等于消除了检查与打开之间的所有竞争窗口。

## 明细

与 `READ_LIST_CL92.md` 相同，`READ_PLAN.json` 字节未变：`package` 23 项、`site_file` 26 项、`source_file` 11 项、`root_listing` 21 项、`purelib_expected` 与 `source_root` 都没有改动。

列出 ≠ 验收：第 0001 批根为 CLOSED_RESIDUAL 残留（C-2R 运行报告 307af6c5…）；旧 `train-s02-batch-0003-autobot-full` 为 CLOSED_RESIDUAL 残留（CL87）；哪个 0003 根进训练集由冻结记录定，不由本次读取定。

## 不读

账本、dev 任何路径、H5 与 `file_list.pkl` 内容、回执、其他用户的任何东西、`.egg-link` 指向的目录、任何链接的目标。不调用 `torch.cuda.*`，不使用 `timedatectl`，不写文件，不安装。

## 变体 B（未授权，未验证）

stdin `6731ccda6c7a4ff6fa1a876779ca7357b3b486f565d3398c00b7b5d34d97e98f`，字节未变，需要另一条启动行。它与 A 共用 `REMOTE`，在 `-S` 下是否可用未验证（`P1_FIX4_FINDINGS.md` §5）。
