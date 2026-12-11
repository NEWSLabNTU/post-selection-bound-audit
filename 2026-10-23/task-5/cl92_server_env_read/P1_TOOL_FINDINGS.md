# CL v0.92 P1 工具核查（仅本地；未连接服务器；未登记 SSH 尝试）

状态：P1 交付，待审。本文件不批准 P2，不冻结任何值。绑定提示 2633a71b…，批准附言 2f9174b8…；冲突处按附言第二节执行。

## 0. 最终 stdin SHA

| 变体 | 文件 | SHA-256 |
|---|---|---|
| A（元数据与源码读取） | `tool\stdin_metadata_only.py` | `ce3333961b70298bf389e567ac0bc556449d3daac6bb1f10cf31c2d535e42a41` |
| B（实际 import torch；仅登记，不推荐） | `tool\stdin_import_torch.py` | `123038a381661abd006a8aa490880336715e54702a0608474ed84afba4a7fd02` |

P1 中途曾生成 3bcbf6db…（A）与 e2d9e706…（B）。之后修了一行错误注释，这两个值作废，不得使用。

## 1. 完整输入绑定表

SHA 比对都用全写值。「首次登记全写」指提示只给前缀或没给期望值，全写值由本次实算，不算通过既有完整 SHA 核验。

| 文件（相对 `task-5\`） | SHA-256 | 结果 |
|---|---|---|
| `cl92_server_env_read\PROMPT_CL_v0_92_server_env_readonly.md` | 2633a71b84ad343b262eb0c9769e669e295fdcd0759b7ab83a58fa0c4cd7a22a | 相符 |
| `cl92_server_env_read\APPROVAL_NOTE_CL_v0_92_P1.md` | 2f9174b88127073e4485e3f8d7fbe8f131fb5ba16594443d0dbaf6c06111abda | 相符 |
| `cl90_c2r_0001_readonly_check\APPROVAL_NOTE_CL_v0_90_P1_fix.md` | bcac418db20cce4d756b74f508a0c8cc648611e915423b3f6be017eba5e529d8 | 相符（用户消息给全写） |
| `cl87_c2_0003_readonly_check\PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md` | 63b8d8cea2669d7c77cc110280287f152f40489bb8ed83b710ad383a201eee11 | 前缀相符；首次登记全写 |
| `cl89_training_entrypoint\SERVER_ENV_READ_PLAN.md` | a1a20c052efb57415fa7cebc2d48325aa20b30103a97acc8e788aba75633f8ef | 相符 |
| `cl89_training_entrypoint\server_env_read\READ_PLAN.json` | 40fe630a048d105adda5d54ea85ff1c80faba6cdb02a6b1cf78d2de54e8b78bd | 相符 |
| `…\remote_env_read.py` | cc02220f64c146eae21d05906f0fd4e728179cbd0981352a16746d0243ec6d09 | 相符 |
| `…\run_env_read.py` | 20c6da97b1316d4c7f1dfd51978f6b7be96106bce217a28b58f08cc5ab47a963 | 相符 |
| `…\stdin_metadata_only.py` | 1a455037f921c953d1f78fd10ec0efdcdb0e711835caa00ff164127844222efa | 相符 |
| `…\stdin_import_torch.py` | 164adab40d6d9a8a8c8f5f2fa68e4ec3bcb60675c5d7ac8a90e6ef656964e410 | 相符 |
| `cl89_training_entrypoint\tests\test_server_env_read.py` | d21f6648c16b759231d9af9c2b3826a3a26e6a6624523429e0294ace77580c5c | 提示无期望值；首次登记 |
| `cl89_training_entrypoint\REPORT.md` | 8aee559fcee5b01c1e84968e6b9500b2740fcedf13dd13279ff0e61729f4e548 | 相符；只核 SHA，未通读 |
| `cl89_training_entrypoint\APPROVAL_NOTE_CL_v0_89.md` | 6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605 | 相符；第 13、46 行已核 |
| `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` | 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2 | 相符 |
| `cl87_c2_0003_readonly_check\CL87_REPORT.md` | 235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d | 相符；只读第 90 行等检索命中行 |
| `cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` | c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a | 相符；只核 SHA，裁定原文取自提示第 5 行 |
| `cl86_training_gate_prep\config\LOCAL_ENV_REPORT.md` | b1cc1fdd3b3f23b1056896cff575cba704033f0045a3010f50cbd8cb185c223c | 前缀相符；首次登记全写 |

`tool\` 的五个文件复制后、修改前，SHA 与上表 CL89 原件相同。交付时 CL89 原件复核仍相同（前 16 位比对）。

本地核查另读（不是依据文件）：

| 路径 | 版本 / 读法 | SHA-256 |
|---|---|---|
| `C:\Users\12254\AppData\Local\Programs\Python\Python39\Lib\site-packages\torch\version.py` | 2.8.0+cpu，文本 | 6dbefff887dc70206b024758537044eb02242892e1ed1d839dd6e4bd884a44c1 |
| `C:\Users\12254\miniconda3\envs\Wayformer\Lib\site-packages\torch\version.py` | 1.12.1+cpu，文本 | d710c07a3d49e4b064f64f55cd9c8c8af4c914faf24713adfbf78523626bfbae |
| `…\Python39\Lib\site-packages\torch-2.8.0+cpu.dist-info\METADATA` | 只检索 Name / Version / nvidia 依赖 | 未算 |
| `…\Python39\Lib\site-packages\distutils-precedence.pth` | 文本首行 | 未算 |
| WSL `/usr/lib/python3.10/platform.py` | 文本检索 | 7dfc78c916cdc7f7d976308e3bcfbc93989e0dc3d7cd515d2d3a31d006bb4d31 |

本机没有 import torch。CL89 里实际 import torch 的那项测试已改用替身（§5）。

## 2. 两个变体的性质（按附言第二节第 4 条，取代提示 §2.1 的措辞）

- **变体 A 写作**：不主动导入 torch／Lightning／h5py 的元数据和源码读取。不写作「无运行环境初始化」，因为它仍启动 Python，并运行 `nvidia-smi`。
- **变体 B 写作**：实际 import 的运行时检查，不得称为无副作用读取。`CUDA_VISIBLE_DEVICES=''` 只隐藏设备，不证明不触碰驱动。

### 解释器启动配置与重模块检查的证据边界

| 项 | 能说明 | 不能说明 |
|---|---|---|
| `-I` | 忽略 `PYTHON*` 环境变量与用户 site；工作目录不进 `sys.path`（夹具已核） | 不关闭 site |
| 不用 `-S`（CL87 用了 `-S`，这是差异） | 能读 site-packages 元数据 | site 会处理 `.pth`。其中的 `import` 行和 `sitecustomize` 在脚本第一行之前就已执行，**脚本无法阻止**。本机 `distutils-precedence.pth` 就含 import 行；Wayformer 另有 `__editable__.nuplan_devkit-1.2.2.pth`（未读内容） |
| `heavy_modules_at_script_start` | 脚本的标准库 import 之后、`main` 之前，`sys.modules` 里有哪些重模块 | 这不是解释器刚启动的时刻 |
| `done.heavy_modules_imported` 与退出码 4 | 结束时 `sys.modules` 无名单内顶层模块 | 属于事后发现，不是事前阻止。看不到 `ctypes` / `dlopen` 载入的库，也看不到已从 `sys.modules` 移除的模块 |
| `purelib_scan` / `startup_file` | purelib 一层内的 `.pth` 与 `sitecustomize.py` / `usercustomize.py` 的名字、SHA、前 4 KiB | 不覆盖标准库目录及 `.pth` 新增路径下的启动文件 |
| SSH 登录 | — | 远端登录 shell 的启动文件、sshd 与 PAM 的会话记录都发生在脚本之外，不受脚本控制（CL87 同样如此） |
| 「不写文件」 | 脚本只用 `O_RDONLY` / `'rb'`，未创建或修改任何文件（夹具比对前后大小与 mtime） | 读取可能更新 atime；系统日志可能记录这次会话；`nvidia-smi` 经 NVML 接触驱动，不是纯文件读取 |

## 3. B 想要的值能否由 A 取得（§2.2；按附言第二节第 3 条收窄）

| 问题 | 本机观测 | 结论 |
|---|---|---|
| `torch/version.py` 是否为纯文本常量 | 两份副本都是：`__version__`、`debug`、`cuda`、`git_version`、`hip`；2.8.0 另有 `xpu` 和类型标注 | 已核；可做有界文本读取，不必 import |
| `cuda` 的非空形态 | 两份都是 CPU 版，`cuda` 为 `None` | **本机无法验证**。CUDA 版的实际内容未见过 |
| pip 版 torch 是否以 `nvidia-*` 包携带 CUDA 库 | 本机两环境都没有 `nvidia-*` 包；2.8.0+cpu 的 METADATA 无 nvidia 依赖 | **本机无法验证**。提示 §2.2 这一条仍是审查方推断；四个包名按提示加入，未安装记 `absent` |
| 其他 `nvidia-*` 包（提示写「等」） | — | 未加入。提示只点名四个，§2.3 要求不做清单外改动 |
| conda 渠道 | Wayformer 无 `conda-meta\pytorch*`，torch 有 dist-info | 不能推到服务器；服务器的安装渠道未知 |

**结论（不写「变体 B 暂无必要」）：** 本机验证只说明，变体 A 在服务器上可以尝试取得安装包与编译信息。这些信息不等于运行时实际加载的 CUDA / cuDNN 版本，也不能提前证明服务器上不需要 B。是否需要 B，等 A 的真实结果与待回答问题对照后另定。B 的 stdin 保留并登记，本任务不启用。

## 4. §2.3 七项修改的落实

| # | 落实 | 位置 |
|---|---|---|
| 1 | 启动行改为按变体各一条，互不替代；开关改名 `--cl90-p2-ended-or-waived`，缺省拒绝（退出码 2） | `run_env_read.py` `APPROVAL_LINES`、`run` |
| 2 | 解释器路径已核：配置第 203 行、CL87 报告第 90 行相同。CL87 带 `-S`，本任务按 CL89 计划不带，差异见 §2 | `run_env_read.py` `REMOTE`（未改） |
| 3 | 增加 `date --iso-8601=seconds`、`boot_id`、`uname -r`、`nvidia-smi` 查询（失败只记录）；`timedatectl` 不出现（静态夹具核） | `remote_env_read.py` |
| 4 | 先 `lstat`，记 `is_symlink` / `link_target`；超 16 MiB 不哈希并标 `truncated`；仅 ENOENT 记 `absent`，其余 errno 记 `denied`；`..` 与绝对路径拒绝；解析后的路径须在已验证基目录内 | `check_plan`、`check_file`、`read_capped` |
| 5 | 根或路径组件是链接：记录且不进入；条目上限 5,000，到限即停；每条只有 name / size / is_dir / is_symlink，不打开文件；说明写入 `listing_note` | `list_root`、`READ_PLAN.json` |
| 6 | 名单扩为 8 个，按顶层模块名匹配；命中退出码 4。夹具未发现标准库调用间接导入名单模块，无需改读法 | `HEAVY`、`heavy_modules` |
| 7 | 每行都有 `status`，`emit` 拒绝集合外取值 | `emit` |

行号说明：提示 §2.3 第 6 条的「第 99–102 行」对应 `stdin_metadata_only.py`，在 `remote_env_read.py` 中是第 97–100 行，内容相同。

`unitraj_root`：配置第 2200 行，与 `READ_PLAN.json` 的 11 个源文件前缀相同。21 个根都在配置的 `output_root` 集合内；集合里另有 `dev-v1-autobot-full` 和 `data/scenarionet/train-s02-batch-0001`，两者都不在计划内，也不匹配 `root_pattern`。

## 5. §2.3 清单之外的改动（请审查方逐条判断）

**由附言或继承规则要求：**

1. `purelib_expected`、`source_root`（附言第二节第 2 条）：两个基目录由计划写死。解释器报告的 purelib 必须与计划逐字相同，且从 `/` 起每个组件都不是链接，否则相关行全部记 `unchecked`，不读取。
2. `env` 行增加 flags、`sys_path`、prefix、启动时重模块（附言第二节第 4 条）。
3. **新增读取项 `purelib_scan` / `startup_file`（§3.2 未列）**：列 purelib 一层，只保留启动文件名；读这些文件的 SHA 和前 4 KiB，最多 64 个。理由是登记启动配置的证据边界，并把「purelib 不可读」与「包不存在」分开。**这是唯一超出提示 §3.2 的服务器读取，不接受的话要删除并重算 stdin SHA。**
4. 包元数据只在已验证的 purelib 内查找。`absent` 只表示「purelib 中没有」，每行带 `searched`。老式 editable 安装可能显示为 `absent`，须结合 `sys_path` 和 `startup_file` 看。
5. 目录读取失败或元数据不可读，不记为 `absent`（CL90 修正附言的三态规则）。
6. 每节独立捕获异常后继续（CL87 §3.1）；担当闸门的检查一旦异常，按有问题处理，绝不放行。
7. runner：超时保留已收到的输出并写 `SSH_EXIT.json`；缺 `done` 行按失败返回（提示 §3.1、CL87 §3.3）。CL89 版遇超时会直接抛异常，证据丢失。

**执行方自行判断（未经明文要求）：**

8. 去掉 `platform.platform()`，改用 `os.uname()`。依据 WSL Python 3.10 的 `platform.py` 第 1201、785–788、747–755 行，它可能隐式运行 `uname -p`，不在命令白名单内。
9. `json.dumps` 改为 `ensure_ascii=True`，避免文件名含非 UTF-8 字节时 stdout 报错、丢掉整次读取。
10. `nvidia-smi` 排在读取项首位（用户规则「先检查」）。
11. 修正 runner 文档串：原文说与「below」记录的 SHA 比对，实际没有这个常量。runner 只比对 stdin 文件与重建内容；与批准附言比对仍是 SSH 前的执行步骤。

**测试偏离：** CL89 的 9 项全部保留。其中 `test_remote_import_variant_no_cuda_calls` 原本实际 import 本机 torch，已改为替身，因此它不说明真实 torch 的行为。其余几项随输出格式调整了断言，并改在 WSL 的 venv 式布局里运行。

## 6. P2 前须知（均未满足或未核，不写成已确认）

- P2 启动行尚未给出；变体 A 与 B 各一条，互不替代。
- CL v0.90 P2 是否已交报告：本任务不读 CL90 目录，**未核**。没有报告或用户的免除裁定，就不得运行。
- 其他会话和闲置终端、VPN：须用户在执行会话中确认。
- SSH 前须重新生成 stdin，并与批准附言的 SHA 比对。
- **一次机会的风险：** `purelib_expected` 依据解释器路径（配置第 203 行）和 Python 3.10.22（`LOCAL_ENV_REPORT.md` 第 23 行，来自预检 stdout）推得，实际路径未在服务器上读过。若版本不符，或 `/mnt/disk1/…` 路径上有任一链接，所有包和 `site_file` 行都会是 `unchecked`，而变体 A 的唯一 attempt 已用掉。这种情况下工具宁可不读，也不替路径自我授权。
- 本次读数只是该时刻的观测，不是冻结值。

## 7. 越界与本地痕迹（如实登记）

- **CL90 目录的一次路径探测：** 我的一条 PowerShell 命令末尾误带了 `Select-String -Path '…\cl90_c2r_0001_readonly_check\NOPE'`，这是个不存在的路径，报错返回。没有读到内容，也没有写入，但它超出了「其余不读不写」的边界。除批准的修正附言外，本任务未打开 CL90 目录的其他文件。
- 记忆目录：作为背景读了若干已有记忆（含 `newslab-cl90-p1-facts.md`，它是关于 CL90 的旧笔记，不是 CL90 目录文件），其中的值未作依据。**本次未写记忆目录**，因为提示要求新文件只建在 `cl92_server_env_read\`。
- 目录外的临时写入：测试临时目录在 WSL `/tmp` 和 Windows `%TEMP%`，交付时 WSL 下 `cl92*` 残留为 0；本会话的任务输出文件由应用写在其临时目录。
- 夹具在 WSL 内实际运行过本机 `nvidia-smi`（`/usr/lib/wsl/lib/nvidia-smi`），只作查询，属本地动作。
- 未连接服务器；`cl92_server_env_read\evidence\` 不存在；CL89 五个原件未改。
