# CL739 r2 补充 13：停下报告（第 1 条性质与文件证据有两处矛盾），FREEZE_RECORD_v1_3_r3.md 未写

写于 2026-11-30 02:5x（`date` 02:51:25 起笔）。执行方：Claude Code 会话 b9b67acb（补充 01–11 的执行方）。补充 12 是另一个会话（Codex）做的；负责人 02:4x 在本会话确认由本会话做补充 13。

## 第 0 步：通过

- `supp13/tools/check_s13_inputs.py`（d17ae03c…），输出 `supp13/records/check_s13_inputs_run1.out`：17 项 PASS。
  - 本补充摘要 37172d01…；回执以 `RESULT: PASS` 结尾，记的是收到的字节。
  - C01–C08 摘要都符。
  - 把关记录的三条行号声明（C06 `s07_watchdog.py` 第 65 行、C07 `run_planted.py` 第 285 行、C14 第 462 行）都符。
  - attempt2 的代码树与 final2 包（4fda9784…）49 个成员逐字节相同。
- 241 只读核对（第 2 节第 2 条）：#3294，02:51:06。账号 thsxw 下命令行含 `s07_watchdog` 的进程为 0。脚本 `supp13/remote/s13_watchdog_ps.sh`（b746ba5c…）只列进程，不写、不发信号。

## 停下的原因：审查方的前提与文件不符（纪律 v4 A 第 9 类）

清点（`supp13/tools/inventory_refs.py`，输出 `supp13/records/inventory_r2.out`）：r2 里有 90 处反引号里的行号引用，反引号外没有。逐处指向的行见 `supp13/records/show_ref_lines_r2.out`，由 `supp13/tools/show_ref_lines.py` 生成。各引用按所在一节注明的版本读：r1、r2、r3、r4、r5。
- 指 `run_planted.py`、`s07_watchdog.py` 的有 40 处。其中 34 处是“实现位置”，可以按 final2 重定位：例如 `DONE.json` 433→443，第 3 节调用 452→462，`start_watchdog` 509→519，`os._exit` 122→129，时限常量 48→49。这几处与把关记录第 11 条一致。
- 另 50 处指其余文件。下面两处矛盾涉及其中 14 处和上面 40 处里的 6 处。

### 矛盾 1：其余文件“原引用保留”与“每一处都指向 final2 的那一行”不能同时成立

- 补充 13 第 1 节第 1 条的前提是：其余文件在 final2 里字节未变，所以原引用保留。这个前提对“补充 07”一节不成立。
- 该节第 79 行写明“行号指 r3 字节：`supp07.py` 95452607…”。final2 的 `supp07.py` 是 r4 的 2e7905a7，r3 → r4 时改过。
- 结果，该节 14 处 `supp07.py` 引用在 final2 里都指向别的行：

| r2 行 | 引用 | r3 字节中该行 | final2 中同一行的位置 | final2 中该号的内容 |
|---|---|---|---|---|
| 83 | `supp07.py:97` | `class Level:` | 98 | 分隔注释 |
| 83 | `:136` | `def center(self, raw):` | 137 | 空行 |
| 83 | `:181` | `def pairs(self):` | 182 | 空行 |
| 83 | `:62` | `class Structure:` | 63 | 空行 |
| 83 | `:206` | `def aggregate(st, pairs, vals):` | 207 | 分隔注释 |
| 83 | `:224` | `def units(st, pairs):` | 225 | 空行 |
| 84 | `supp07.py:206` | `def aggregate(…)` | 207 | 分隔注释 |
| 84 | `:351` | `def compute(…)` | 356 | `def k_of(beta_bar, A):` |
| 85 | `supp07.py:47` | `def perm_window(…)` | 48 | 空行 |
| 86 | `supp07.py:235` | `def position(real, ref):` | 239 | `units` 里的一行 |
| 87 | `supp07.py:298` | `def item6(…)` | 302 | 别的函数的 return |
| 88 | `supp07.py:310` | `def item7(…)` | 314 | 别的函数里的一行 |
| 89 | `supp07.py:333` | `def item8_beta(…)` | 338 | 空行 |
| 89 | `:428` | `elif kbar < 0:` | 433 | `kbar = k_of(bbar, A[form])` |

- “补充 08”一节的 2 处 `supp07.py` 引用（225、323）指 r4 字节，在 final2 里成立。驱动、`planted.py`、`core.py`、`readout.py`、`stage0.py` 的 34 处也成立：各自所列的行在 final2 里同号同内容。

### 矛盾 2：6 处“版本对照句”里的引用，重定位后句子不成立

- 第 22 行：“r2 所列 `run_planted.py` 的行号在 `:404`（`mark('report written')`）之前都不变，之后后移 17 行”。
- 第 24 行：“r2 在 `pre_checks` 之前插入了 `grid_check`（`run_planted.py:128`），`pre_checks` 移到 `:158`，其首个语句 `:162` 调用 `grid_check`；r1 中 `pre_checks` 之后的各行在 r2 里后移 32 行（例如派生调用 r1 `:259` → r2 `:291`）”。
- 这 6 处说的是两个指名版本之间的差别，在所指版本里都对：r2 第 404、128、158、162、291 行，r1 第 259 行。
- 照第 1 条按 final2 重写，就成了 441、148、178、182，以及“r1 `:328` → r2 `:328`”，而原句写的是“后移 32 行”。第 4 条又要求句子其余部分逐字不变，改出来的句子自相矛盾。

## 我提议的做法（等裁定，未执行）

1. 甲（建议）：14 处 `supp07.py`（r3 节）也由脚本按 final2 重定位，与 `run_planted.py` 同样核对，同样做“改回旧号必须失败”。
   - 新取代说明写一句：下文“行号指 rN 字节”一类句子对已重定位的引用不再适用。
   - 备选：保留原号，在取代说明里写明这 14 处指 r3 字节（95452607…），与 final2 差 1–5 行。签字的记录里就会留下 14 处不指向 final2 的引用。
2. 6 处版本对照句保留原号，脚本按 r1 / r2 字节核对，对照表里单列“版本对照、保留”。取代说明写明这两句说的是 r1→r2→r3 的变化。
   - 备选：照字面重定位，代价见矛盾 2。
3. 不在第 1 条范围内、我打算保留的两处：
   - v1_3 版取代说明里的“只改第 48 行”。它在第 2 条要求逐字保留的那段里，写的是最终包。
   - 勘误行的“`run_planted.py` 第 48 行”。它写的是最终包里改正的位置。两处都不是“冒号加行号”的写法。
   - 新取代说明会写明：final2 里时限常量在第 49 行。

其余部分不受这两处影响，裁定后可以直接做：第 2 条取代说明的三句与 v1_3 段逐字保留、第 3 条从原始日志读数、第 4 条范围检查。

## 工具记录

- `show_ref_lines.py` 第一次运行在第 103 行处报错停下：本行没有点名文件，`:508` 的文件名为空。改成“第 100 行起没点名的归 `run_planted.py`”后重跑，输出为现在的 `show_ref_lines_r2.out`。它是清点工具，不是核对。
- 没有读真实收益或标签表；没有改 final2 包、r2 记录或 241 上的任何文件；没有用子代理或工作流。

## 文件

| 文件 | SHA-256 |
|---|---|
| `supp13/tools/check_s13_inputs.py` | d17ae03ccf558ba8e0efbc54e5e4aacbdd42325051130877c94b63c65fec6936 |
| `supp13/records/check_s13_inputs_run1.out` | f9bf72cb6d69562cf79eb6a8279519bab8638c315928b0adaec511f9ceeee854 |
| `supp13/tools/inventory_refs.py` | f41316576d8887bc8527023745c62bc441eb9ee142f5fc1e4b60ebba2e772851 |
| `supp13/records/inventory_r2.out` | 5fcbcb613ed59df388fb8ae3305854a843340c4f0661e883db3aba0c3bb8630c |
| `supp13/tools/show_ref_lines.py` | e8de4cee5337b390f114676b0843e23fd4274956358c089b1707f20526ea6ad3 |
| `supp13/records/show_ref_lines_r2.out` | fac26e77d0fde48891bc8591f64f96adf585eb60850b684eb24c7ddfea6d92de |
| `supp13/remote/s13_watchdog_ps.sh` | b746ba5cd2ee83204e2fe8b7a103b529c016ca10c8bdb324b9cbc69333cb3dd1 |
| 241 SSH 记录 | #3294（`cl131_post_seed2_tools\phase_b\ssh_log\`） |
