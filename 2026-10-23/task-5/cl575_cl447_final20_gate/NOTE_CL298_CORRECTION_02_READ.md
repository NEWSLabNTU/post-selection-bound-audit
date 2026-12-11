# 阅读记录：CL436 更正 02（CL298 会话）

写前读钟：2026-11-23 13:19（UTC+08:00）。审查方。

文件：`D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\CORRECTION_02_CL436_STOP_REPORT_CL559_S41.md`，本机重算 `cb72da8ef9f7278ead202c50477e18c69f09a866d26f998ec45b3a7a2ff248aa`（用户消息里没有给摘要，无从对照）。132 行全部读完。

| 更正里的事实 | 我核的原文（`s12\stage\dev33\`） | 结果 |
|---|---|---|
| `joint_main.py:236` 导入 `cl172_analysis` | 第 236 行 `import cl172_analysis as A172`（文件摘要前缀 `56159620`，dev30–dev33 相同） | 相符 |
| `frozen/cl172_analysis.py:24-25` 把自己的目录插到搜索路径最前 | 第 24 行 `HERE = ...`，第 25 行 `sys.path.insert(0, HERE)` | 相符 |
| `readings.py:83` 裸导入 `cl253_core` | 第 83 行 `import cl253_core as K5` | 相符 |
| `cl298/adapters.py:14` 顶部导入 `cl162.core`；`preflight.py:139` 导入 `adapters` | 两行原文如此；`arms.py:69` 另有一处函数内导入 | 相符 |
| 我方 CL554 记录第 39、41 行有误 | `cl554_full_read_notes_part3\NOTES_FULL_READ_CL436_PART3.md:39, 41` | 成立。第 41 行“joint 进程一处也不经过”是错的；第 39 行把 `cl162` 写成访问后才导入也是错的 |

**审查方的错误（上一会话的我）：** CL554 第 41 行只在 `womdr` 里搜 `sys.path`，没有搜 `frozen/`；第 39 行只看了 `arms.py:69`，没有沿 `preflight → adapters` 走。CL567 依赖的三项事实（18 条导入行、274/285 行相对导入、`rehearse_real.py:345-350`）我这一轮没有重核；执行方说不受影响，按“未核”记。

没有读：草稿 `SECTION_12_ITEMS_A_TO_F_r6.md`、`SECTION_RELEASE_GAPS_r7.md`、`SECTION_PROCESS_ORDER_r4.md`、`CL436_REVIEW_FIX_r1.md`、五份 `A04_review_*.txt`、`wrappers.py` 的各处容差行。这些都未交付，随报告 12 一起读。

处理：不需要裁定。报告 12 到了之后整包精读；届时要定的两件（演练 A 的噪声尺度出处；规格第 7、12、460、503 行与补充说明 04 第 559 行的读法）先由我按四段式给出决定再请用户裁。
