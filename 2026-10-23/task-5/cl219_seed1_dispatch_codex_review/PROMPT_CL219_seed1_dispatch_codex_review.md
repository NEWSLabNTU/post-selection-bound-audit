# CL219：种子 1 三份新版派发（CL181 v3、CL182 v4、CL183 v4）的复审（只读，本机）

执行方：Codex（新会话）。审查方派发，2026-11-15。

`T5` = `D:\Codex\2026-10-23\task-5\`。

## 背景（只用于定位）

CL217（Claude Code）复查了旧版派发，提出 3 个甲项、6 个乙项。审查方按它给的替换文字逐条改出了新版。请你判断：**新版是否真正解决了这 9 项，且没有引入新的矛盾或无法执行之处**。你不修改任何派发文件。

## 输入（先逐个重算 SHA，任何一个不符就停下报告）

| 文件 | SHA-256 |
|---|---|
| `T5\cl181_seed1_labelfree_and_gate\PROMPT_CL181_seed1_labelfree_and_gate_v3.md` | `5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075` |
| `T5\cl181_seed1_labelfree_and_gate\PROMPT_CL181_seed1_labelfree_and_gate_v2.md`（旧版） | `e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c` |
| `T5\cl182_seed1_scoring_store_b6\PROMPT_CL182_seed1_scoring_store_b6_v4.md` | `a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be` |
| `T5\cl182_seed1_scoring_store_b6\PROMPT_CL182_seed1_scoring_store_b6_v3.md`（旧版） | `1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29` |
| `T5\cl183_seed1_cross_seed_and_slices\PROMPT_CL183_seed1_cross_seed_and_slices_v4.md` | `15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96` |
| `T5\cl183_seed1_cross_seed_and_slices\PROMPT_CL183_seed1_cross_seed_and_slices_v3.md`（旧版） | `fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f` |
| `T5\cl217_seed1_dispatch_recheck\REPORT_CL217.md` | `84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc` |
| `T5\cl217_seed1_dispatch_recheck\REVIEW_CL217_BY_REVIEWER.md` | `0c817d9c5548c67e17cca9591ac2ec6c30a3492e7e3c7706b15dc6466e13058b` |
| `T5\cl185_seed1_consistency_review\REPORT_CL185.md` | `35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156` |
| `T5\cl189_cross_seed_wrappers\WRAPPER_BINDING.md` | `79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d` |
| `T5\cl189_cross_seed_wrappers\wrap_cl168.py`、`wrap_cl176.py` | 以 WRAPPER_BINDING 为准 |
| `T5\cl178_b6_ego_vs_nonego\cl178_b6.py` | `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` |
| `T5\cl107_formal_v3\evidence\formal\status_read_08\attempt_01\PAYLOAD.json`（核对 243 路径用） | `fcbf27a4ddc31adbc27844aba02642f1ac6df950a98a0dbb0b2c12680022f631` |
| `T5\cl107_formal_v3\evidence\formal\status_read_08\attempt_01\FORMAL_JUDGEMENT.json`（同上） | `64bc023ba1d293199efb508c00abe078c7381a5a2d768d9ff9759e1e909e0d8e` |

需要时可以打开新旧版派发引用的其他本机文件（CL165、CL166、CL167、CL168、CL169、CL172、CL176 的派发、报告、脚本与模板）。

## 只回答下面 4 个问题

1. **新旧版逐行比对**：列出 v2→v3、v3→v4 的全部改动行。确认改动只有 REVIEW_CL217 写明的那些，没有其他改动。
2. **9 项是否解决**：对 CL217 的甲-1、甲-2、甲-3、乙-1～乙-6，每项写"已解决 / 未解决 / 部分解决"，并给出新版的行号和代码行号证据。特别核对：
   - 甲-1：CL181 v3 列出的每一类 243 文件，在 CL185 第 212–214 行和第 8 次状态读取的 PAYLOAD.json、FORMAL_JUDGEMENT.json 中的实际位置，是否都落在 v3 允许的两个目录里。
   - 甲-3：CL183 v4 第 0 节写的期望 SHA 来源，与 `wrap_cl168.py`、`wrap_cl176.py` 每一个 `--expect-*` 参数一一对应；每个参数都有一个可行的 `list::` 或 `json::` 来源，且条目名能恰好命中一次。中间清单 `SHA256SUMS_CL183_STAGE.txt` 在第 4 节读取之前一定已经写好（看第 1、3、4 节的顺序）。
   - CL182 v4 第 6 节要求列进清单的 241 产物，是否覆盖 CL183 v4 第 0 节要从这份清单读取的每一项。
3. **新矛盾**：新版内部或三份之间，有没有因这次修改产生的新矛盾（例如执行顺序、写域、真值访问次数、"不重跑"条款、选卡与等待条款）。
4. **遗漏**：CL217 报告里有没有审查方漏改的地方。

## 约束

- 只写 `T5\cl219_seed1_dispatch_codex_review\`（报告和你的核对脚本）。不修改任何已有文件。
- 不连接任何服务器，不联网，不运行训练、评估或包装脚本本身（可以读源码、可以用 Python 解析参数定义）。
- 不读真值、confirmation 或 sealed 数据。
- 不做本文没有列出的测试，不扩大范围，不评价研究设计本身。
- 不确定的地方标"丙"，不要猜。

## 回报

写 `T5\cl219_seed1_dispatch_codex_review\REPORT_CL219.md`：
- 一页结论：三份新版各自"可以派发 / 需改后派发"。
- 发现按 甲（会导致失败、数值变化或缺结果）/ 乙（文字不清但不改变结果）/ 丙（无法确认）分级，每项给文件和行号证据；甲、乙项附原文和建议的替换文字。
- 附读过的文件及 SHA 清单。
在回复里给出报告的完整 SHA-256 和一页结论。
