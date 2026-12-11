# CL v0.92 P1 读取边界修正 fix1（仅本地；未连接服务器；未登记 SSH 尝试）

状态：修正交付，待审。**不批准 SSH，不批准变体 B。** 依据修正附言 `APPROVAL_NOTE_CL_v0_92_P1_fix.md`（603ef17328c3439d9b21103700f70cef85d5a62ee23522fca412ecf689e2052c，SHA 相符）第二部分；其余未改动处继续遵守 2f9174b8… 与 2633a71b…。附言中关于 CL90 恢复路线和 CL93 的段落不属于本任务，未处理。

## 0. 最终 stdin SHA 与 runner 绑定

| 文件（`tool_fix1\`） | SHA-256 |
|---|---|
| `stdin_metadata_only.py`（变体 A） | `feca84a3fb354443565dda3ef3347f654151d52914872029d09cacec4c6a8d64` |
| `stdin_import_torch.py`（变体 B，仅登记，未授权） | `1e2c6b57b57268078ac304185368265814e3bdf89063faf75bfb83a97e0258d6` |
| `remote_env_read.py` | `42e243a22a898231a7b2b60a4dad28b3b447e0d7d11c979b1553916745096666` |
| `run_env_read.py` | `b185dd854bd2561d3c31ee01cd3343b285887811afe023da9ec991b046ed24ce` |
| `READ_PLAN.json`（与原版字节相同） | `3cdf4d30da7ce61812dc73cf7abb13ef8c1ff3bcc731ac96d0d8d58553c5425b` |

runner 新增常量 `BOUND_STDIN`，写入上面两个 stdin SHA；重建内容与它不符时退出码 3，不连接。SSH 前与批准附言比对 SHA 仍是执行步骤。

## 1. 原版保留

`tool\`、`tests\`、`fixture_evidence\`、`P1_TOOL_FINDINGS.md`、`READ_LIST_CL92.md`、`FIXTURE_RESULTS.md`、`DIFF_cl89_to_cl92.diff`、`DELIVERY_MANIFEST.sha256` 都未改动。开工时五个工具文件和旧清单的 SHA 与附言绑定值相符；交付时旧清单 `sha256sum -c` 全部相符。修正版另存在 `tool_fix1\`、`tests_fix1\`、`fixture_evidence_fix1\` 及带 fix1 字样的文件中。

**新旧两版的风险：** `tool\run_env_read.py` 不能再改，它仍能以同一条启动行运行旧 stdin，而旧 A 版已被裁定不能进 P2。P2 只能运行 `tool_fix1\run_env_read.py`，批准行应写明 stdin `feca84a3…`。两版的 attempt 路径相同（`evidence\server_env_read\<variant>\attempt_01`），所以无论用哪版，同一变体都只有一次 attempt。

## 2. 附言三项的落实

### 2.1 包元数据（附言第 1 点）

`importlib.metadata` 已从脚本中删除，不再调用任何查找器。现在的流程：

1. `scan_purelib` 在已验证的 purelib 一层内扫描，最多 5,000 项，只留下元数据条目名。
2. 按包名匹配条目名（`entry_matches`），大小写和 `-_.` 不敏感，名字之后只能跟 `-数字…` 或结束。`torch_scatter-2.1` 不算 `torch`。
3. `read_candidate` 经 `check_file`（链接须落在 purelib 内）和 `read_capped` 读文件，单文件上限 1 MiB，超限不读。
4. `parse_metadata` 只把第一个空行之前的头部当纯文本解析 Name / Version，不执行也不解释内容。

| 情形 | 包行 `status` | `version` |
|---|---|---|
| 无匹配条目 | `absent`（只表示 purelib 中无匹配条目） | null |
| 恰一个候选且读取成功、Name 相符 | `ok` | 该值 |
| **多个候选** | `unchecked`，`refused: multiple_candidates`，全部列在 `candidates` | **null，不选第一份** |
| 候选超过 8 个 | `truncated`，列前 8 个，`candidate_count` 给总数 | null |
| `.egg`、`.egg-link` | `unchecked`，`refused: unsupported_layout`，**不读、不追** | null |
| 元数据是链接且逃出 purelib | `unchecked`，`refused: outside_verified_base` | null |
| 超 1 MiB | `truncated`，`refused: over_read_cap` | null |
| 无权读取 | `denied` | null |
| 条目在但元数据文件不存在 | `unchecked`，`refused: entry_without_metadata_file` | null |
| 头部 Name 或 Version 不是恰好一个 | `denied` | null |
| Name 与点名不符 | `unchecked`，`refused: name_mismatch` | null |

支持的布局：`*.dist-info/METADATA`、`*.egg-info/PKG-INFO`、`*.egg-info` 单文件。

### 2.2 `read_capped`（附言第 2 点）

- 每次按剩余字节读取，`while total < cap`，上限是硬上限。
- 改为无缓冲读取，系统调用请求的字节数也不超过上限。
- 用 `fstat` 比较打开时和读完后的大小，因此区分“恰到上限”和“超过上限”不需要多读一个字节。
- 只有读到的字节数等于打开时大小、且等于读完后大小，才算 `complete`，才给 `sha256`。否则 `sha256` 为 null，`status` 为 `truncated`，并记 `bytes_read`、`size`、`size_after`。

读取途中文件变化但大小不变的情况，这个检查看不出来。

### 2.3 `purelib_scan` / `startup_file`（按附言纳入候选读取清单）

- 范围：已验证 purelib 一层，最多 5,000 项；只取 `.pth`、`sitecustomize.py`、`usercustomize.py`，最多 64 个；每个按 16 MiB 文件上限取 SHA 与前 4 KiB。
- 超过 64 个：读排序后的前 64 个，行标 `truncated`，`startup_file_count` 给总数。原版是一个都不读，这里按附言改了。
- 超过 5,000 项：不读任何启动文件，包行全部 `unchecked`。
- `purelib_scan` 行带 `note`，脚本头注释也写明：这些**只是启动配置线索，不证明覆盖了所有启动钩子**。

## 3. 需要审查方判断的解释和取值

1. **“点名的 .pth”：** 附言没有给 `.pth` 名单，服务器上的名字也未知，所以我按“后缀为 `.pth` 的文件”实现。如果你的意思是预先列出名字，就要改计划并重算 SHA。
2. **`METADATA_CAP` = 1 MiB 和候选上限 8：** 这两个值是我定的，附言只要求“有界”。真实元数据超过 1 MiB 的话，版本读不到（`truncated`）。
3. **`.egg-info` 算支持的布局：** 它和 `dist-info` 格式相同，且都在 purelib 内直接读取。附言未逐一列举布局。
4. **匹配依据是条目文件名：** 版本段不以数字开头、或文件名与包名不对应的条目，会记为 `absent`。这种情况 Name 校验也救不回来，因为根本进不了候选。P3 读 `absent` 时要记住这个范围。
5. **增加 `BOUND_STDIN`：** 属于“更新 runner 绑定”的落实方式。原版只比对 stdin 文件与重建内容。

## 4. P2 前须知（均未满足或未核，不写成已确认）

- 新版本须另行批准，启动行尚未给出。
- 顺序条件：附言写明 CL90 报告已交付、顺序条件已满足；运行时仍须带 `--cl90-p2-ended-or-waived`。
- 其他会话和闲置终端、VPN：须用户在执行会话中确认。
- `purelib_expected` 仍未在服务器上读过，“一次机会”的风险不变（`P1_TOOL_FINDINGS.md` §6）。
- 修正版的元数据读取在 WSL Python 3.10.12 和替身包上验证，没有在真实 `unitraj_cu128` 环境的元数据上跑过。服务器包的实际布局未知，部分包可能落入 `unchecked`。

## 5. 本地痕迹

- 目录外写入：scratchpad 下的两个辅助脚本（`patch_mut.py`、`check_mut.py`，用于改写和核对变异表）；WSL `/tmp` 与 Windows `%TEMP%` 的测试临时目录，交付时 WSL 下 `cl92*` 残留为 0。
- 夹具在 WSL 内实际运行过本机 `nvidia-smi`。
- 本轮未访问 CL90 目录；本次也未写记忆目录。
- 未连接服务器；`evidence\` 不存在。
