# CL667 验收计划（第一次真实运行前定下）

派发 `DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md`（`deab664d…94ed7`）第 4 节。写于 2026-11-27，241 读取之前。

## 数据怎么来

- **241 上的读取：** 读取脚本 `s01_read_three_files_241.sh`（SHA-256 `b20387ea6f587ee2e0bc03491c179db13107a2fec34bd5043ed8554a9d25d44a`），经 CL250 的 `phase_b/ssh_log.py` 发一次，首条命令 `nvidia-smi`。
  - 三个点名文件各顺序读一遍，只读，不列目录，不打开别的文件，不写。
  - 打印每个文件的字节数、SHA-256、换行数、修改时间与读取时刻。
  - 逐行投影只含：字段名、`superset_index`、`scenario_id` 的 SHA-256、`N`、`L`、`context_occupancy`、两个列表的长度；排除清单另带 `exception_type`、`message`、`file`、`line`、`function`。
  - 输入汇总全文照打（只有计数）。
  - 逐窗的对象清单与原始场景编号不离开 241。
- **本机的判断：** 由下列脚本在保存下来的输出上做。
- **"拷贝"的含义：** 第 3 节"在索引的一份拷贝里删一行 / 改一个 N"，在本机草稿目录 `drafts\` 里对这份逐行投影做，一行投影对应索引的一行。
- **连接键：** 排除清单与逐窗索引按 (`superset_index`, `scenario_id` 的 SHA-256) 连接，因为排除清单每行写有这两个字段（`prepare_inputs_cl250.py` 第 177 行）。

## 每条性质一行

检查脚本统一为 `cl667_checks.py`（SHA-256 `393cb4585f5a3fe64cf87fb86da7da99fd1010045edcc15c2691288cddc10cd4`）。用例由 `make_mutations.py`（`4b6bba903edfb674dc8f4e6f5617e1bd107e39b482a953cd81394aa1981eb4a3`）生成，由 `run_cases.py`（`eef8a76d20c4ae15e1d894bcca4fbd0530e02912176e62ba8a00cfad6bcd452c`）运行并判定。

| # | 检查 | 对照值及其来源 | 必须通过的用例 | 只改一处、必须失败的用例 |
|---|---|---|---|---|
| W1 | 索引行数 = `windows_before`；排除行数 = 两数之差；索引行数 − 排除行数 = `windows_after`；每条排除都能在索引里按连接键找到；排除键不重复 | `windows_before`、`windows_after` 由脚本从 241 上 `INPUT_SUMMARY.json` 的输出读取 | 真实输出 | `m1_delete_row`：删去第一个保留窗口的投影行，"索引行数 = windows_before"须报不等 |
| W2 | 每行 `L` = max(N−14, 0)，`context_occupancy` = min(N, 14)，`len(context)` = `context_occupancy`，`len(outside)` = `L`（4 项 × 全部行） | 由每行自己的 `N` 按派发给出的式子算出 | 真实输出 | `m2_n_plus_1`：第一行的 N 加 1，须恰好报这一行不符 |
| W3 | 保留窗口与全部窗口分两组。K = 14、31、63 时：N>K、N=K、N<K 的窗口数，N>K 的占比，L_K = max(N−K, 0) 的总和，L_K>0 的窗口上 L_K 的 25/50/75/90 分位数（线性插值，自写函数与 numpy `method='linear'` 互核）与最大值。判据：K=14 时 N>K 的窗口数 = 存的 `L` 大于 0 的行数（两组各一）；三个计数之和 = 组内窗口数 | 存的 `L` 来自同一索引 | 真实输出 | `m3_n_gt63_to_0`：第一个 N>63 的保留窗口把 N 改成 0。W3 须失败（K=14 两数不等），且两组 K=63 的 N>K 都比真实输出少 1 |

## 未列的性质（另加三条）

| # | 检查 | 对照值及其来源 | 防止的损失 |
|---|---|---|---|
| U1 | 241 上 `INPUT_SUMMARY.json` 的 SHA-256 = `deploy_phase_b_s3_241.sh` 第 14 行绑定的值 | 由脚本从该部署脚本读取 | 防止拿来对照的汇总不是三颗账本实际用的那份 |
| U2 | 每行字段名 = `REPORT_CL250.md` 第 45 行所列 8 个；`superset_index` = 行号；连接键不重复；投影行数 = 文件换行数，无解析失败、无缺文件 | 字段名由脚本从第 45 行读取；换行数来自同一次读取 | 防止索引被换成别的版本，或投影漏行 |
| U3 | 保留窗口数 = `actions.native`；保留窗口 `context_occupancy` 之和 = `actions.deletion` = `actions.order` | 由脚本从输入汇总的输出读取 | 防止"保留窗口"这一组与账本的窗口集合不同 |

**比较（不作验收）：** 保留窗口上 14 × ΣL 与 `actions.replacement`，两数都报出。

## 已做的工具演练（不算验收）

`make_standin.py`（`20a4db9a…452c`）生成合成输出，在其上跑完全部用例，7 项预期全部满足：`records\run_cases_standin.txt`。

## 判读

- 真实输出上 W1–W3 任一不过：保存首次输出，停下报告，不改脚本、对照值或范围。
- U1–U3 是自加的工具检查，不过只报告，不停下。
- 必须失败的用例未按预期失败：同样停下报告。
