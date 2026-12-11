# CL v0.92 P1 第二次局部修正 fix2（仅本地；未连接服务器；未登记 SSH 尝试）

状态：修正交付，待审。**不批准 SSH，不批准变体 B。** 依据 `APPROVAL_NOTE_CL_v0_92_P1_fix2.md` 第一节；附言中 CL95 与统计 v2 的段落不属于本任务，未处理。

## 0. 后续授权可写死的值

| 项 | 完整路径 / 值 |
|---|---|
| runner | `D:\Codex\2026-10-23\task-5\cl92_server_env_read\tool_fix2\run_env_read.py` |
| runner SHA-256 | `741ceb5c0fc5e37fef73e96a6e13476cc1cfcf574503ddbb86e4d074a11ced29` |
| 变体 A stdin SHA-256（`tool_fix2\stdin_metadata_only.py`） | `29baec12aa5759cc4db7e4cfa79c47442f4f66ec7c21cca7b0fbda8d1c513234` |

其他文件（`tool_fix2\`）：

| 文件 | SHA-256 |
|---|---|
| `remote_env_read.py` | `fa5282db0823546e57d4d1ad7d7b5f1a65851c4f5d7bb878cb2b6e1b2cf488bf` |
| `READ_PLAN.json`（与前两版字节相同） | `3cdf4d30da7ce61812dc73cf7abb13ef8c1ff3bcc731ac96d0d8d58553c5425b` |
| `stdin_import_torch.py`（变体 B，仅登记，未授权） | `c4c4863eae06dd369b6e3057590ef912202c84daebe5c63353f88a413ac74796` |

runner 的 `BOUND_STDIN` 已写入两个新 stdin SHA。启动行未改（附言：不另要求改授权字符串）。`tool\`、`tool_fix1\` 的 runner 不获授权，但它们仍能用同一条启动行运行旧 stdin，所以授权必须写死上表的路径和 SHA。

## 1. 绑定核对（全写比对）

| 文件 | SHA-256 | 核对依据 |
|---|---|---|
| `APPROVAL_NOTE_CL_v0_92_P1_fix2.md` | f6b4abef8db4f18ce47724fee9cf5c86fe0631ec9c0488d7e9a2e29d997314b3 | 用户消息全写；相符 |
| `APPROVAL_NOTE_CL_v0_92_P1_fix.md` | 603ef17328c3439d9b21103700f70cef85d5a62ee23522fca412ecf689e2052c | `DELIVERY_MANIFEST_fix1.sha256`；相符 |
| `APPROVAL_NOTE_CL_v0_92_P1.md` | 2f9174b88127073e4485e3f8d7fbe8f131fb5ba16594443d0dbaf6c06111abda | 两份旧清单；相符 |
| `PROMPT_CL_v0_92_server_env_readonly.md` | 2633a71b84ad343b262eb0c9769e669e295fdcd0759b7ab83a58fa0c4cd7a22a | 两份旧清单；相符 |
| `DELIVERY_MANIFEST_fix1.sha256` | 54b9a54827cd4ad33f59468b696c31555cdbdf813c836398e0b54f2736fe60af | fix2 附言第 5 行；相符 |
| `tool_fix1\run_env_read.py` | b185dd854bd2561d3c31ee01cd3343b285887811afe023da9ec991b046ed24ce | 同上；相符 |
| `tool_fix1\stdin_metadata_only.py` | feca84a3fb354443565dda3ef3347f654151d52914872029d09cacec4c6a8d64 | 同上；相符 |
| `tool_fix1\remote_env_read.py` | 42e243a22a898231a7b2b60a4dad28b3b447e0d7d11c979b1553916745096666 | 同上；相符 |

交付时 `DELIVERY_MANIFEST.sha256` 和 `DELIVERY_MANIFEST_fix1.sha256` 复核全部相符。

## 2. 改动（`remote_env_read.py` 仅此一处，+7 / −3 行）

fix1 第 266–269 行的 `os.path.isdir(full)` 会跟随链接。改为先 `os.lstat(full)`：

- entry 是链接：直接返回 `status: unchecked`、`refused: egg_info_is_symlink`、`is_symlink: true`。不做 `stat`、`open`、`readlink`、`realpath`。**指向 purelib 内部的链接同样如此。**
- entry 是目录：读 `PKG-INFO`；是普通文件：读该文件本身。之后的检查不变。
- `lstat` 失败：按原有规则分为 `absent` / `denied`。

## 3. 需要你裁定：同类残留（未修，超出本次范围）

`.dist-info` 分支和其他链接路径都经过 `check_file`，其中 `os.path.realpath(full)`（第 116 行）和 `os.path.islink(full)`（第 113 行）**仍会解析链接并对外部目标做 `lstat`**，然后才拒绝读取。本次用 strace 实测，五种情况都**只有 `readlink` 和不跟随的 `newfstatat`，没有 `open`，内容也没有读出**，但外部路径确实被探测了：

| 链接位置 | 外部路径上的系统调用 | 结果行 |
|---|---|---|
| `*.dist-info` 目录本身是链接 | 目标目录及其 `METADATA` 被 `lstat` | `outside_verified_base` |
| `*.dist-info/METADATA` 是链接 | 目标被 `lstat` | `outside_verified_base` |
| `*.pth` 是链接 | 目标被 `lstat` | `outside_verified_base` |
| `site_file` 是链接 | 目标被 `lstat` | `outside_verified_base` |
| `source_file` 是链接 | 目标被 `lstat` | `outside_verified_base` |

`*.egg-info/PKG-INFO` 是链接的情况代码路径相同（经 `check_file`），未单独实测。

依据：`fixture_evidence_fix2\residual_link_probe_observation.txt`，复现脚本 `fixture_evidence_fix2\residual_probe.py`。

这和你指出的 `.egg-info` 提前探测属于同一类，只是用的是 `lstat`，目标是文件时不解引用。指令限定只改第 266–269 行，所以我没有动。要消除的话须改 `check_file`：逐组件 `lstat`，遇到链接先判断目标字符串是否落在基目录内，再决定是否继续，这也会动到提示要求的“解析后路径仍在 purelib 内”的实现。是否需要、是否在 P2 前做，由你定。

## 4. 已接受事项的落实（措辞按附言）

- `.pth` 按后缀限定，连同 `sitecustomize.py`、`usercustomize.py`，最多 64 个；全文哈希最多读 16 MiB，展示前 4 KiB，两者分清。
- 元数据上限 1 MiB、最多 8 个候选、普通文件或目录形式的 `.egg-info`，是本次采用的边界。
- `absent` 仅表示文件名匹配规则未找到条目，**不能写成未安装**。
- 元数据读取结果**不能称为环境原子快照或实际导入版本证明**。
- 同尺寸内容变化检不出，这个局限如实披露，本次不修。

## 5. P2 前须知（均未满足或未核，不写成已确认）

- 新版本须另行批准，启动行尚未给出；附言明确暂不给 P2。
- 其他会话和闲置终端、VPN：须用户在执行会话中确认。
- `purelib_expected` 仍未在服务器上读过，“一次机会”的风险不变。
- 所有验证都在 WSL Python 3.10.12 和替身包上，没有覆盖真实 `unitraj_cu128` 环境。

## 6. 本地痕迹

- 目录外写入：scratchpad 下的辅助脚本（`bind_fix2.py`、`check_mut2.py`、`residual_probe.py`、清单脚本）；WSL `/tmp` 与 Windows `%TEMP%` 的测试临时目录，交付时 WSL 下 `cl92*` 残留为 0。
- 夹具在 WSL 内实际运行过本机 `nvidia-smi`，并使用了已有的 strace 5.16，未安装任何东西。
- 本轮未访问 CL90 目录，未读也未写记忆目录的文件，文件选取只依据全写 SHA。
- 未连接服务器；`evidence\` 不存在。
