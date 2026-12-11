# 执行任务 CL v0.92：服务器训练环境只读读取——本地重绑与收口（P1）+ 一次只读 SSH（P2）+ 报告（P3）

状态：DRAFT_FOR_REVIEW。P1 启动粘贴行：「批准 CL v0.92：环境读取本地准备」。P2 启动粘贴行另给（见 §3）。用户批准原文另存为批准附言并绑定；冲突时附言优先。建议新开本地会话执行。

依据：用户 2026-10-31 01:41 裁定（`cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md`，c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a）：「现在可起草服务器环境只读提示。安排在 CL90 P2 结束后串行执行，不等 0001 恢复路线裁定；若 CL90 尚未获批，不据此擅自连接。提示须明确 metadata-only 与实际 import 的区别，不能把会初始化运行环境的检查统称为无副作用读取。」

目的：取得训练入口修订（后续 CL v0.94）闭合所需的**真实服务器环境绑定值**：解释器、包版本、Lightning / torch 相关源码文件 SHA、服务器上 UniTraj 源码 SHA、各训练产物根的一层目录清单。本任务不读账本、不读 dev、不读 H5 或 `file_list.pkl` 内容、不写服务器文件、不初始化 CUDA、不用 GPU、不安装任何东西。

## 0. 边界（全程有效）

- 沿用 CL v0.87 修订版 v2 提示（`cl87_c2_0003_readonly_check\PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md`，63b8d8ce…）§0 全部边界、§3.1 工具规则（读取上限与超限标「未完整取得」、SSH 前确认、一次尝试、只追加的尝试登记）与 §3.3 停止条件；并沿用 CL v0.90 P1 修正附言（`cl90_c2r_0001_readonly_check\APPROVAL_NOTE_CL_v0_90_P1_fix.md`，bcac418d…）第二节的三条工具规则：符号链接不得自我放行、上限之后的匹配 / 哈希 / 输出也须有界、读取失败与「确认不存在」分开记录（三态：确认不存在 / 无权或读取失败 / 未检查）。
- 新文件只建在 `D:\Codex\2026-10-23\task-5\cl92_server_env_read\`。CL v0.89 的 `cl89_training_entrypoint\server_env_read\` 五个文件**原样保留，不改**；本任务把它们复制到 `cl92_server_env_read\tool\` 后再修改，交 diff。
- 不读取、不引用 CL v0.90 的任何文件作为本任务输入；两任务目录互不重叠。
- **本提示不批准 SSH。** P2 的 SSH 另有启动行，且前置条件见 §3.0。
- 措辞：本任务的读数只是「该时刻服务器环境的观测」，不是训练配置的冻结值；回填到 CL v0.94 的空位时逐项写来源（attempt 目录与行号）。

## 1. 依据文件（P1 先核全 SHA，任一不符即停）

- `cl89_training_entrypoint\SERVER_ENV_READ_PLAN.md` a1a20c052efb57415fa7cebc2d48325aa20b30103a97acc8e788aba75633f8ef
- `cl89_training_entrypoint\server_env_read\READ_PLAN.json` 40fe630a048d105adda5d54ea85ff1c80faba6cdb02a6b1cf78d2de54e8b78bd
- `…\remote_env_read.py` cc02220f64c146eae21d05906f0fd4e728179cbd0981352a16746d0243ec6d09
- `…\run_env_read.py` 20c6da97b1316d4c7f1dfd51978f6b7be96106bce217a28b58f08cc5ab47a963
- `…\stdin_metadata_only.py` 1a455037f921c953d1f78fd10ec0efdcdb0e711835caa00ff164127844222efa；`…\stdin_import_torch.py` 164adab40d6d9a8a8c8f5f2fa68e4ec3bcb60675c5d7ac8a90e6ef656964e410
- `cl89_training_entrypoint\tests\test_server_env_read.py`（9 项夹具；SHA 由 P1 实算登记）
- `cl89_training_entrypoint\REPORT.md` 8aee559fcee5b01c1e84968e6b9500b2740fcedf13dd13279ff0e61729f4e548；`APPROVAL_NOTE_CL_v0_89.md` 6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605（第 13、46 行：环境读取另批、在 C-2 驱动与轮询结束后）
- `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2（产物根名与 `unitraj_root` 的来源）
- `cl87_c2_0003_readonly_check\CL87_REPORT.md` 235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d（内核 6.8.0、Landlock ABI 4 等已有环境事实，本任务不重复取证）

## 2. P1：本地重绑与收口（不 SSH；交 `P1_TOOL_FINDINGS.md`）

**2.1 两个变体的性质须先写清，再决定读什么**

| | 变体 A：只读元数据（本提示的默认） | 变体 B：实际 `import torch` |
|---|---|---|
| 做什么 | `importlib.metadata` 读 dist-info；按清单哈希源码文件；`os.scandir` 列产物根一层 | 在 A 之外加载 torch 动态库，读 `torch.version.cuda`、`torch.backends.cudnn.version()` |
| 副作用 | 启动解释器、读文件；不加载 torch / lightning / h5py；不写文件 | 把 libtorch、CUDA 运行时库、cuDNN 载入进程并占用内存；`CUDA_VISIBLE_DEVICES=''` 只隐藏设备，**不证明不触碰驱动**；在服务器 torch 上会不会初始化 CUDA，本机（CPU 版）未验证（CL89 计划 §4 原话） |
| 结论 | 可称「无运行环境初始化的只读读取」 | **不得**称为无副作用读取；属「实际 import 的运行时检查」，另给启动行，且只在 A 的结果不足以回答时才考虑 |

**2.2 先核：B 想得到的值能否由 A 取得**（审查方推断，执行方在本机 torch 副本上验证后写入 findings）
- `torch/version.py` 是纯文本，含 `__version__`、`cuda`、`git_version`、`hip` 等常量 → 变体 A 增加对该文件的**有界读取**（上限 64 KiB）与 SHA，即可得到编译时 CUDA 版本而不 import。
- cuDNN / cuBLAS / CUDA 运行时版本：pip 发行的 torch 以 `nvidia-cudnn-cu12`、`nvidia-cublas-cu12`、`nvidia-cuda-runtime-cu12`、`nvidia-cuda-nvrtc-cu12` 等包携带 → `packages` 清单增加这些名字（未安装记 `null`）。若服务器 torch 是 conda 渠道安装，这些包可能不存在，则记「A 不可得」，由用户决定是否批准 B；不得由执行方自行启用 B。
- 若以上两条在本机验证成立，则 P1 结论写「变体 B 暂无必要」；B 的 stdin 文件保留但不作为 P2 候选。

**2.3 对复制件的最小修改（逐条交 diff；不做清单以外的改动）**
1. 启动行：`run_env_read.py` 第 23 行 `APPROVAL_LINE` 改为本任务 P2 的启动行（§3 给出）；`--c2-polling-ended` 开关的语义改为「CL v0.90 P2 已结束或用户裁定免除顺序」，参数名随之改，缺省拒绝。
2. 解释器路径（第 27 行 `REMOTE`）：审查方已核，与 `SERIAL_CONFIG_C2R_v4_1_B.json` 第 203 行 `"python"` 及 CL87 报告第 90 行一致（`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`）；P1 复核后在 findings 中登记出处。注意 CL87 用了 `-S`，本任务按 CL89 计划不用 `-S`（读包元数据需要 site-packages），差异如实登记。
3. stdin 脚本增加：服务器时间（`date` 的 ISO 输出）、`/proc/sys/kernel/random/boot_id`、`uname -r`；一次只读 `nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.used --format=csv`（用户既定规则「执行任何任务前必须先 nvidia-smi 检查」；失败只记录，不致命；不调用任何 `torch.cuda.*`）。`timedatectl` 不得出现。
4. 哈希与读取：每个被哈希文件先 `lstat`，记录 `is_symlink` 与（若是链接）`readlink` 目标；文件大小超过 16 MiB 不哈希，标「未完整取得」；`OSError` 按 errno 分为「确认不存在（ENOENT）/ 无权或读取失败（EACCES、EIO 等）」，两者不得合并为 `sha256: null`。`site_files` 的相对路径逐项检查不含 `..`、不是绝对路径，且 `purelib` 下解析后的真实路径仍在 `purelib` 之内。
5. 产物根清单：根本身若为符号链接 → 记录并**不进入**；条目上限 5,000，超出部分标「未完整取得」，不得继续处理；每条记 `name`、`size`（lstat）、`is_dir`、`is_symlink`，**不打开任何文件**。清单附说明：列出 ≠ 验收，第 0001 批根为 CLOSED_RESIDUAL 残留（C-2R 运行报告 307af6c5…），旧 `train-s02-batch-0003-autobot-full` 为 CLOSED_RESIDUAL 残留（CL87），哪个 0003 根进训练集由冻结记录定，不由本次读取定。
6. 变体 A 的「重模块未被导入」检查（原脚本第 99–102 行）保留，检查名单由原来的 `torch`、`pytorch_lightning`、`lightning`、`h5py` 扩展为再加 `lightning_fabric`、`hydra`、`omegaconf`、`numpy`；任一出现在 `sys.modules` 即退出码 4（`importlib.metadata` 读 dist-info 不应导入它们；若夹具显示某个标准库调用会间接导入 numpy，如实登记并改用不导入的读法，不放宽名单）。
7. 输出的每一行 JSON 增加 `status` 字段，取值限 `ok / absent / denied / unchecked / truncated`。

**2.4 夹具**：重跑 CL89 的 9 项；新增：根为符号链接拒绝、`site_files` 含 `..` 拒绝、超 16 MiB 文件标 truncated、ENOENT 与 EACCES 分别落入 absent / denied、目录条目超限标 truncated 且不再哈希、变体 A 误导入 torch 退出码 4、启动行不符退出码 2、顺序开关缺省拒绝。至少 1 次变异检查（改错任一判据须被夹具捕获）。

**2.5 交付后停**：`P1_TOOL_FINDINGS.md`、`tool\` 下修改后的五个文件、`DIFF_cl89_to_cl92.diff`、`FIXTURE_RESULTS.md`、`DELIVERY_MANIFEST.sha256`、两个变体的最终 stdin SHA（B 仅登记，不推荐）。**不连接服务器，不登记 SSH 尝试。**

## 3. P2：一次只读 SSH

**3.0 前置条件（全部满足才可运行；任一不满足即停，不得自行解释为满足）**
- 用户给出 P2 启动粘贴行：「批准 CL v0.92：服务器环境只读读取（变体 A）」（变体 B 若被批准，另一行：「批准 CL v0.92：服务器环境只读读取（变体 B，允许 import torch）」；两行不互相替代）。
- CL v0.90 P2 已交报告，或用户另行裁定免除该顺序（裁定原文须存为附言）。本提示自身不构成免除。
- 用户在执行会话中确认其他会话 / 闲置终端已处理、VPN 已连接（不得预先写成已确认）。
- P1 的 stdin SHA 与批准附言中的 SHA 一致（SSH 前重新生成核对）。

**3.1 运行**：按 CL89 计划 §5 的两步（先不带 `--confirmed` 做本地扫描，退出码 5；用户确认后再带 `--confirmed "<用户原话>"` 运行一次），PowerShell、后台、超时 900 s。一个变体只有一次 attempt；失败、255、超时或结果不明：保存证据、报告后停，不重试。

**3.2 读取项**（全部来自 P1 绑定的 stdin，运行中不得增删）：解释器与 Python 版本、平台、`purelib`；清单内各包版本；清单内各源码文件 SHA / 大小 / 链接状态；`torch/version.py` 有界读取；21 个产物根一层清单；服务器时间、boot_id、内核版本、`nvidia-smi` 查询。**不读**：账本、dev 任何路径、H5 与 `file_list.pkl` 内容、回执、其他用户的任何东西。

## 4. P3：报告 `cl92_server_env_read\CL92_ENV_REPORT.md`，交付后停

- 每个读取项：值 / 状态（ok / absent / denied / unchecked / truncated）/ 证据行号。
- 与本机环境（`cl86_training_gate_prep\config\LOCAL_ENV_REPORT.md`，b1cc1fdd…）逐项对照：只列异同，不写「等价」。
- 对 CL v0.94 空位的回填表：空位名 / 本次读到的值 / 来源行 / 是否足以闭合（不足的写缺什么，例如「Lightning 包名已知但 fit 循环钩子顺序须读源码行」——若源码 SHA 与本机某版本一致可引用本机行号，否则标「须另批有界读取该文件」）。
- 未决与需用户裁定事项（含是否需要变体 B）。

本任务不冻结任何配置、不试跑、不安装、不改账本；交报告后停。
