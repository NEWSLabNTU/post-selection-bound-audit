# CL477 第二波 — 第 2 步状态：第二波代码已部署

写于 2026-11-22 10:37（+08:00）。ssh_log #1413，10:37:07–10:37:09。

**部署前核对：**
- 部署的代码等于 `manifest_w1r7`；
- 第一波已归档（`ARCHIVE_WAVE1.json` 存在）；
- 241 上无 CL308 进程。

**三个文件，部署前在 241 上重算 SHA，都等于拟议版本：**

| 文件 | 第二波 SHA-256 | 与第一波钉住版本的 diff |
|---|---|---|
| `cl308_common.py` | `6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7` | `ctl/w2_notes/cl308_common.py.diff`（`fc7f063c…`） |
| `cl308_config.json` | `d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0` | `ctl/w2_notes/cl308_config.json.diff`（`8edc517c…`） |
| `sandbox.sh` | `c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f` | `ctl/w2_notes/sandbox.sh.diff`（`8b57e4ef…`） |

每个文件都用改名替换，代码目录随后恢复只读。

- **`stage.sh`：** 保持 `0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4`，未改回。
- **`SEEDS` 行注释：** 未改。
- **新部署清单 `ctl/manifest_w2.sha256`：** SHA-256 `069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e`，本机副本 `wave2\records\manifest_w2.sha256`。按它核对代码目录逐文件相符，没有清单以外的文件。
- **偏离记录 `work/DEVIATION_WAVE2.md`：** SHA-256 `06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349`，本机副本 `wave2\records\DEVIATION_WAVE2.md`，摘要相同。

**下一步：** 第 4 步，链 W2A：`roster_w2` → `k_w2` → `pseudo_w2` → `r_20261008` → `v_20261008` → `pin_w2` → `pincheck_w2`。`pincheck_w2` 之后停下，等 `PUSH58_DONE.md`。
