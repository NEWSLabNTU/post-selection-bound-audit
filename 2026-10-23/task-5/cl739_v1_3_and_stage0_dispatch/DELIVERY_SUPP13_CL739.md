# CL739 r2 补充 13 交付：冻结记录 r3（未签）、引用对照表、241 只读核对

执行方：Claude Code 会话 b9b67acb。补充 12 是 Codex 会话做的；负责人确认补充 13 由本会话做。下文路径凡以 `supp13/` 开头，都相对 `v1_3_final2/attempt2/`。

## 第 0 步

- 补充 13（37172d01…）：
  - 原名回执以 `RESULT: PASS` 结尾，记的是收到的字节；C01–C08 都符。
  - 把关记录的三条行号声明也符；attempt2 代码树与 final2 包 49 个成员逐字节相同。
  - 输出 `supp13/records/check_s13_inputs_run1.out`，17 项 PASS。
- 停点：02:5x 写 `supp13/STOP_SUPP13_CL739.md`（fdc52732…），原因是第 1 条与文件有两处矛盾。
  - “补充 07”一节的 14 处 `supp07.py` 指 r3 字节。
  - 6 处版本对照句重定位后会自相矛盾。
- 裁定 `RULING_SUPP13_STOP_LINEREFS.md`（28f4148a…）：回执 `RESULT: PASS`，C01–C05 都符。裁定的做法是：历史各节一字不改，每处引用按所在一节写明的版本核对，另加一张对到 final2 的对照表。
- 有据的矛盾：裁定之后没有。
- 没有读真实收益或标签表；没有改 final2 包、r2 记录或 241 上的任何文件；没有用子代理或工作流（ultracode 提示开着，按派发约束不用）。

## 241 只读核对（补充 13 第 2 节第 2 条）

- SSH #3294，2026-11-30T02:51:06+08:00：账号 thsxw 下命令行含 `s07_watchdog` 的进程为 0。
- 脚本 `supp13/remote/s13_watchdog_ps.sh`（b746ba5c…）只列进程。原始输出在 `cl131_post_seed2_tools\phase_b\ssh_log\3294_10.4.42.241\stdout.txt`。

## 验收计划

`supp13/ACCEPTANCE_PLAN_CL739_SUPP13.md`（3ff88241…）。它与全部工具、检查脚本的摘要在首次运行前记入 `supp13/records/acceptance_plan_digest_s13.txt`（03:07:42）。运行后的回读确认它们都没变（`supp13/records/readback_s13_run1.out`）。

## 结果

| 性质 | 检查与输出 | 结果 |
|---|---|---|
| 1 每处引用在所指版本里成立，且对到 final2（裁定第 1 条） | `supp13/tools/check_lineref_table.py` → `check_lineref_table_run1.out` | 记录正文 90 处引用、对照表 90 行、规格 90 行，一一对应；999 项 PASS（其中 82 项与节里写明的文件摘要相符），0 项失败。90 处在所指版本里都成立，没有原文本身错的引用。6 处语句在 final2 里已不在，表里写“final2 中已无此语句”并给出唯一的后继行（见下） |
| 1 必须失败 | `supp13/tools/mustfail_lineref.py` → `mustfail_lineref_run1.out` | 271 例全部报不符：84 行 final2 行号改一位、6 行后继行号改一位、90 行换版本、90 行摘要改一位、删一行。未改的原文通过 |
| 2 取代说明写现状、保留历史；3 final2 证据由脚本读出；4 范围（裁定第 4 条） | `supp13/tools/scope_record_r3.py` → `scope_record_r3_run1.out` | 24 项 PASS，内容见本表下方 |
| 2–4 必须失败 | `supp13/tools/mustfail_scope.py` → `mustfail_scope_run1.out` | 16 例全部报不合：三句各删一句、v1_3 段 10 行各改一个字、`## 种子表` 加空格、证据数 2.24 → 2.25、时限常量行号改成 48。未改的原文通过 |

`scope_record_r3.py` 的 24 项核了这些：
- r3 恰为“r2 第 1–2 行 + 新说明与对照表 + r2 第 3–6 行 + v1_3 第 3–11 行（其第 12 行即 r2 第 7 行）+ r2 第 7–136 行 + final2 证据 4 行 + 其余”。
- 三句都在；新说明里写的事实都重算相符：包摘要与文件数、两份改动文件的摘要、行数 582（多 10 行）、时限常量第 49 行、#3294、r2 摘要。
- final2 证据 4 行等于检查脚本自己从两份日志重建的文字。
- `diff -u`（`supp13/records/FREEZE_RECORD_v1_3_r3_vs_r2.diff`）只有两段插入，没有删除。

语句在 final2 里已不在的 6 处（表里都写了后继行与原因）：

| 引用 | 所指版本 | 后继行与原因 |
|---|---|---|
| `DONE.json` 写出 | r4、r5 | 第 443 行 `with atomic_output(…'DONE.json')…`（补充 12） |
| `MANIFEST.json` 写出 | r5 | 第 451 行（补充 12） |
| 时限常量 `:48` | r4、r5 两处 | 第 49 行，注释在最终包改写（补充 11），值未变 |

`run_planted.py:48`（勘误句）同属这一类；它的锚点是 r5 注释里的“538 s (supp 08”，核对证实勘误说的那段旧注释确实在 r5 第 48 行。

## 我做的取舍（请审查方知悉）

1. **r2 自己的取代说明（第 3–6 行）也原样留着**，放在新说明与对照表之下，前面加一行“下面是 r2 的取代说明原文：”；其下是 v1_3 段。
   - 这样 r3 对 r2 只有插入，各版取代说明都保留，与以前各版的做法一致。
   - 新说明重写了 r2 的内容，所以这几行有重复。
   - 备选：删去 r2 的四行，但那样 r3 对 r2 就有删除。
2. **对照表的“行”是 r3 的行号**，引用写法照原文（带反引号）。表里这些写法不计入 90 处，检查跳过表格。
3. **两处“第 48 行”**（v1_3 段与“补充 09”第 6 条勘误）不是第 1 条的写法、指的是最终包，原样保留。新说明写明 final2 里时限常量在第 49 行。
4. **证据句只写日志里有的东西。** 例如最终包两处发布中断，日志只记“visible True”；半截内容 `{` 是测试断言，故障套件结果为 OK，所以句子写“目标文件都可见”，没写内容。写记录阻塞的时长（65 s）在注入脚本里、不在日志里，所以没写。

## 工具过程中的事（都只涉及我自己的工具）

- `inventory_refs.py` 第一次运行遇到 GBK 标准输出编码报错。改为 UTF-8 输出后重跑。
- `show_ref_lines.py` 第一次运行时，没点名文件的 `:508` 得到空文件名而报错。停点记录里已写。
- `mustfail_scope.py` 冒烟时，第一句的匹配同时命中 v1_3 段里旧的那一句。冻结摘要之前改为匹配“必须等于它的摘要”，冒烟通过。
- 构建工具冻结前，我用一段 python heredoc 改过它（行数改用 `splitlines`，去掉多余 import，改一处措辞）。这是编辑，不是核对。
- 草稿干跑输出都在 scratchpad 里，干跑前用 `rm -f` 清过；交付目录里没有删除。
- 一条命令里有个丢弃了输出的 `sha256sum | diff` 管道。工具是否未变以 `readback_s13.py` 的输出为准。

## 前提文件

| 文件 | 支撑哪条陈述 |
|---|---|
| `v1_3_final2/attempt2/FREEZE_RECORD_v1_3_r2.md`（0e4c5fd1…） | r3 由它插入而成；若它不同，范围检查不成立 |
| `FREEZE_RECORD_v1_3.md`（8a1c184d…） | v1_3 段逐字保留 |
| `V1_3_PACKAGE_CL739_candidate.tar`、`_r2`–`_r5.tar`（dcddc905、4b45573b、637fcb96、d31d131d、d22ab0cc） | 各版第 N 行的内容与文件摘要（性质 1） |
| `V1_3_PACKAGE_CL739_final.tar`（dc4a9af0…）、`v1_3_final2/attempt2/V1_3_PACKAGE_CL739_final2.tar`（4fda9784…） | final2 的行号与内容、两份改动文件、07 副本摘要、行数 |
| `v1_3_final2/attempt2/fetch_final2/tests_supp11.log`（bd0ca9bd…）、`faults.log`（3fa746d4…） | “补充 09”新增的 final2 证据（性质 3） |
| SSH #3294 的 `stdout.txt` | 241 无残留看门狗进程 |
| `supp13/tools/lineref_spec.tsv`（d67fd8c0…） | 每处引用的含义锚点与后继锚点（检查不读其中的版本列） |

## 会话扫描

`supp13/records/scan_session_supp13.md`，起点为补充 13 的文件名，共 81 次工具调用，没有子代理。标记项有三类：
- 写新文件的重定向（远端脚本草稿）；
- 两条对 scratchpad 干跑草稿的 `rm -f`；
- 对未发送的远端脚本草稿的 `sed -i`。

没有 kill，交付目录里没有 mv 或删除。扫描不覆盖 SSH 包装器的输出，那部分见 #3294。

## 交付物

| 文件 | SHA-256 |
|---|---|
| `v1_3_final2/attempt2/FREEZE_RECORD_v1_3_r3.md`（未签） | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c |
| `supp13/records/FREEZE_RECORD_v1_3_r3_vs_r2.diff` | a82bfec4afef55fb78207fa375ed102e223900b1280b5ea26845bd6d000afef6 |
| `supp13/records/lineref_table_r3.tsv`（对照表全文，含完整摘要） | a8bffe8ecd8be267f0aaacaa6dbcf907d2c0825d46e07ff1d57bbcd2a84678e2 |
| `supp13/records/check_lineref_table_run1.out` | 726b2d541168f906f0ea51ed409617856918022aa01c52e0e6077160d3aae7f9 |
| `supp13/records/mustfail_lineref_run1.out` | d11dcd26dc14a5cbf5ecbf563dadfdf99e04f71b6d2d6fd914703fddefe23240 |
| `supp13/records/scope_record_r3_run1.out` | ee5500fc887eb0e7e176353b592eefa40bc184b532b66305b223dd8b553db603 |
| `supp13/records/mustfail_scope_run1.out` | acec71f0d7bfa7ac5f2895ef6feb0065323db0d37aceb9551583a93b673843d4 |
| `supp13/records/make_record_r3_run1.out` | b69cc084194c2d6e6a5ed1b43f91ac8089e362ea1fea9a3fa4ef75e29ee8cd94 |
| `supp13/records/readback_s13_run1.out`（`supp13/tools/readback_s13.py` 8463be86…） | 8ee1d978625b88d584144a19d139cf9c44af2626157eb0c2a07b934a64ed1faf |
| `supp13/records/scan_session_supp13.md` | 0642e4ffb5b456e1429fbb3bb4373a389579c0e56d51645d266d3febf1173b98 |
| `supp13/ACCEPTANCE_PLAN_CL739_SUPP13.md` | 3ff88241ba86238451195b11bd20bba4e32f21041390fa7cf86c87db321eb7c4 |
| `supp13/STOP_SUPP13_CL739.md` | fdc52732d71d6262d658a7126eac3ae3b01e1f72d01bf1a617b6d75d1c4fe623 |
| 241 SSH 记录 | #3294 |
