# CL v0.92 P1 fix3：`check_file` 统一拒绝链接（仅本地；未连接服务器；未登记 SSH 尝试）

状态：修正交付，待审。**P2 与变体 B 均未授权。** 依据 `APPROVAL_NOTE_CL_v0_92_P1_fix3.md`，其余遵守已绑定附言与提示。

## 0. 后续授权可写死的值

| 项 | 完整路径 / 值 |
|---|---|
| runner | `D:\Codex\2026-10-23\task-5\cl92_server_env_read\tool_fix3\run_env_read.py` |
| runner SHA-256 | `51cc2f84dc129804a2f918d4a33cb8294327331574c99e8d3c7a0c91f5c0ebea` |
| 变体 A stdin SHA-256（`tool_fix3\stdin_metadata_only.py`） | `b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b` |

其他文件（`tool_fix3\`）：

| 文件 | SHA-256 |
|---|---|
| `remote_env_read.py` | `011e1f83a189aee613115dce1db993c82005f7d610f309d03817b6e2c6519906` |
| `READ_PLAN.json`（与前几版字节相同） | `3cdf4d30da7ce61812dc73cf7abb13ef8c1ff3bcc731ac96d0d8d58553c5425b` |
| `stdin_import_torch.py`（变体 B，仅登记，未授权） | `6731ccda6c7a4ff6fa1a876779ca7357b3b486f565d3398c00b7b5d34d97e98f` |

runner 只更新了 `BOUND_STDIN` 的两个值。`tool\`、`tool_fix1\`、`tool_fix2\` 的 runner 不获授权，但仍能用同一条启动行运行旧 stdin，所以授权须写死上表的路径和 SHA。

## 1. 绑定核对（全写比对，开工前全部相符）

| 文件 | SHA-256 |
|---|---|
| `APPROVAL_NOTE_CL_v0_92_P1_fix3.md` | 28263fe740d865be81a2111215eff205325c457a6234c79a3f76866e41081a9f |
| `APPROVAL_NOTE_CL_v0_92_P1_fix2.md` | f6b4abef8db4f18ce47724fee9cf5c86fe0631ec9c0488d7e9a2e29d997314b3 |
| `APPROVAL_NOTE_CL_v0_92_P1_fix.md` | 603ef17328c3439d9b21103700f70cef85d5a62ee23522fca412ecf689e2052c |
| `APPROVAL_NOTE_CL_v0_92_P1.md` | 2f9174b88127073e4485e3f8d7fbe8f131fb5ba16594443d0dbaf6c06111abda |
| `PROMPT_CL_v0_92_server_env_readonly.md` | 2633a71b84ad343b262eb0c9769e669e295fdcd0759b7ab83a58fa0c4cd7a22a |
| `tool_fix2\stdin_metadata_only.py` | 29baec12aa5759cc4db7e4cfa79c47442f4f66ec7c21cca7b0fbda8d1c513234 |
| `tool_fix2\run_env_read.py` | 741ceb5c0fc5e37fef73e96a6e13476cc1cfcf574503ddbb86e4d074a11ced29 |
| `DELIVERY_MANIFEST_fix2.sha256` | c5ed7544a848202b89a46458abb0fce6587a8b3a0792853c44e56b395d9fb5ef |

交付时三份旧清单复核全部相符。

## 2. 改动（`remote_env_read.py`：+28 / −16 行，只动 `check_file` 与 `read_candidate` 的衔接）

`check_file` 按附言的顺序重写：

1. **纯文本检查，不调用文件系统。** 原始路径含 `..` 组件即拒绝（`dotdot_in_path`），在规范化之前判断。规范化后按组件比对已核 base（`outside_verified_base`），`base-other` 不算 base 内。
2. **从已核 base 向下逐级 `lstat`。** 不再先对完整路径调用 `lstat` / `islink` / `realpath`；中间组件须是真实目录。
3. **任一级遇到链接：** 只读这个链接自身的目标文本，记 `link_path`、`link_target`，立即返回 `unchecked` / `symlink_refused`。内部、外部、相对、链式、循环链接一律拒绝，不解析落点，不探测目标。
4. **全部通过后**，才对最终普通文件做大小检查和既有的有界读取。读取上限和状态语义不变。

`read_candidate`：`.egg-info` 仍先 `lstat` 判断类型，但链接不再单独返回 fix2 的 `egg_info_is_symlink`，改由 `check_file` 统一拒绝。**该 `refused` 值已不存在，统一为 `symlink_refused`。**

## 3. 行为收窄（明确撤销此前的选择）

此前的实现（`tool` 至 `tool_fix2`）**曾允许**落在 base 内的链接并读取它。本次明确撤销这项选择。提示 §2.3 第 4 条“解析后真实路径仍在 purelib 之内”的实现因此不再使用，按附言优先。

三处原成功断言已改为拒绝：
- `test_site_file_link_inside_base_ok_and_escape_refused`
- `test_metadata_link_inside_ok_and_escape_refused`
- `test_egg_info_link_inside_purelib_is_also_unchecked`（原本就是 unchecked，只改了 `refused` 值）

**接受的信息缺失：** 真实环境里经内部链接存放的包元数据或源文件，这次会读不到，记 `unchecked`，不现场放宽。服务器上有多少这样的文件未知。

## 4. 需要你裁定：解释器启动阶段会跟随 `.pth` 链接（未修，`check_file` 管不到）

**这同时更正我在 fix2 报告 §3 里的说法。** 那里写 `.pth` 链接“只有 `readlink` 和不跟随的 `newfstatat`，没有 `open`”。当时的过滤条件是“行内含外部路径”，而 `open` 的参数是链接路径本身，所以漏掉了。

实测（`fixture_evidence_fix3\startup_pth_link_observation.txt`，复现脚本 `startup_pth_probe.py`）：

| 阶段 | 对 `purelib/linked.pth` 的系统调用 |
|---|---|
| 解释器启动（脚本第一行之前） | `openat(..., O_RDONLY)` **两次，跟随链接** |
| 脚本 | 不跟随的 `newfstatat` 和 `readlink`，之后拒绝 |

含义：
- 脚本本身已不探测目标，这是本次修正的范围，也已验证。
- 但只要 purelib 里有 `.pth` 链接指向外部，**解释器的 `site` 处理仍会打开并读取外部文件**；其中的 `import` 行还会被执行。普通 `.pth` 的 `import` 行也一样，这是已披露的启动副作用，这里多出的是“经链接读到外部”这一点。
- `sitecustomize.py` 如果是链接，也会经导入路径被跟随（代码推断，未单独实测）。

**一个可选方案（未实施、未测试）：** 自 fix1 起，脚本已不用 `importlib.metadata`，而是直接按计划路径读元数据，当初“读包元数据需要 site-packages，所以不用 `-S`”的理由已不成立。给 `REMOTE` 加 `-S`（CL87 就是这样）理论上可以让解释器完全不处理 `.pth`，脚本仍可读这些文件作为线索。这一改不影响 stdin SHA，只改 runner。代价是 `sys_path` 的含义变化，且需验证 `sysconfig` 在真实 conda 环境下给出的 purelib 是否不变。提示 §2.3 第 2 条要求不用 `-S`，所以我没有动。

## 5. 仍然成立的局限

- **逐级检查不等于消除了检查与打开之间的所有竞争窗口，本报告不作这种保证。** `read_capped` 的 `O_NOFOLLOW` 只保护最终组件，中间目录在检查后被换成链接的情况不防。
- `absent` 仅表示文件名匹配规则未找到条目，不能写成未安装。
- 元数据读取结果不是环境原子快照，也不是实际导入版本的证明。
- 同尺寸的内容变化检不出。
- 所有验证都在 WSL Python 3.10.12 和替身包上，没有覆盖真实 `unitraj_cu128` 环境；`purelib_expected` 仍未在服务器上读过，“一次机会”的风险不变。

## 6. P2 前须知（均未满足或未核，不写成已确认）

- 新版本须另行批准，启动行尚未给出。
- 其他会话和闲置终端、VPN：须用户在执行会话中确认。
- SSH 前重新生成 stdin 并与批准附言比对 SHA。

## 7. 本地痕迹

- 目录外写入：scratchpad 下的辅助脚本（`patch_fix3.py`、`bind_fix3.py`、`check_mut3.py`、`startup_pth_probe.py`、清单脚本）；WSL `/tmp` 与 Windows `%TEMP%` 的测试临时目录，交付时 WSL 下 `cl92*` 残留为 0。
- 夹具在 WSL 内实际运行过本机 `nvidia-smi`，并使用了已有的 strace 5.16，未安装任何东西。
- 未访问 CL90 目录，未读也未写记忆目录的文件。
- 未连接服务器；`evidence\` 不存在。
