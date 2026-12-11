# CL436 补充 10 停止报告：静态核对 C02 失败

2026-11-22（+08）。依据核对纪律 v2（`56103a64…`）第 1 条。**本文件不是补充 10 的交付报告**，`REPORT_CL436_SUPPLEMENT_10.md` 尚未写。下文相对路径均以 `cl436_womd_reader_implementation\` 为根，代码行号均指 `s10\stage\dev30\`。

## 0 结论与请示

- 18:01:35 对 dev30 运行静态核对 C02：**计入 238 项，失败 1 项，退出码 1**。失败项是字段名 `coordinate_system`（`womdr/projection_bindings.py:29`），它命中读取器写出器的禁用字段规则（`womdr/writers.py:44`）。
- 按代码推断（未运行），dev30 的 S1 分析在每颗种子和跨种子两处都写不出结果。dev30（`38d84eb4d6d4a77c880fa364b514012e37c299ca96e036a67a3879a6ddcf72f0`）不能作为冻结候选。
- 已停。没有建 dev31，没有改 C02、写出器或 dev30，补充 10 的四项测试一项都没跑，也没有部署到 241。

请审查方裁定两件事：

1. **修复方案：** 第 3 节的方案 A（建议）、方案 B，或另行指定。
2. **复核方式：** 是否同意在新建的 dev31 上用原字节的 C02（`b3e5558a…`）再跑一次，输出另存 `s10\records\C02_static_dev31.txt`，首次输出原样保留；通过后继续派发里的四项测试。纪律第 1 条禁止改输入后重跑到通过，而修代码就会改变 C02 的输入，所以这一步不自行决定。

## 1 失败的核对

| 项 | 内容 |
|---|---|
| 脚本 | `s10\check\c02_static_keys.py`，运行前后均为 `b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748` |
| 对象 | `s10\stage\dev30`（只解析源码，不运行读取器） |
| 首次原始输出 | `s10\records\C02_static_dev30.txt`，`b02b3ce810a7b6b3157b30224c9a02a6c1cbbedf8e8705cc7aa3c957e380561a` |
| 不一致的项 | `FAIL coordinate_system \| womdr/projection_bindings.py`，只有这一项 |

C02 的范围（分项计数出自 `s10\records\S03_stop_state.txt` A 节）：

| 部分 | 比了什么 | 通过 | 失败 | 未比 |
|---|---|---:|---:|---:|
| A | 五个文件中形如标识符或路径的字符串常量与关键字参数名，对照禁用字段规则。五个文件是 `projection_sign`、`projection_sign_joint`、`projection_bindings`、`cl485_core`、`cl474_core` | 214 | 1 | 3（`probs`、`traj`、`truth`，视为输入名） |
| B | 措辞正则：5 条与模块中的一致，8 条在包内登记文本中各命中一次 | 13 | 0 | 0 |
| C | 替身计数器要包裹的模块属性是否存在 | 10 | 0 | 0 |

C02 **没有**覆盖：

- 含空格、`>`、`|` 等字符的键名，以及运行时拼出的键名；
- `hooks.py` 与 `joint_main.py` 两处兜底失败记录的键名；
- 读取器其他文件的键名；
- 真正经过 `Writer` 的写出。

A 部分有一项是预先声明的例外：`zero_error_window_frames` 预期命中，写出前改名，计入通过。脚本文档串写"six wording patterns"，实际比的是上表所列，脚本未改。

**先后顺序：** 这个缺陷是 18:00 建包后我通读代码时先看到的，C02 是之后写的（18:01:29），所以 C02 不是一次盲检。我原打算直接建 dev31 修掉；C02 报失败后按第 1 条改为停下。

## 2 原因与影响

**原因（读代码所得）：** v0.10 第 1.2 节要求确认坐标系，我把这项放进了 `release_identity()`（`womdr/projection_bindings.py:27-29`），又把同一个字典原样当作产物里的 `bindings`：

- `womdr/projection_sign.py:220`：种子产物；
- `womdr/projection_sign_joint.py:59`：跨种子读入时的比较；
- `womdr/projection_sign_joint.py:119`：跨种子产物。

`Writer.json` 对每个键名套用禁用规则（`womdr/writers.py:93`、`179`）。`coordinate_system` 命中其中的 `coordinates?`，随即被拒。

**影响（均为推断，未运行）：**

| 位置 | dev30 会发生什么 | 依据 |
|---|---|---|
| 每颗种子 | `PROJECTION_SIGN.json` 被拒；写出 `PROJECTION_SIGN_FAILURE.json`，阶段 `write`，类别 `forbidden_field` | `projection_sign.py:232-238` |
| 跨种子 | 各种子记为 `seed_record_absent`；合并产物同样带 `bindings`，也被拒，只剩 `joint/PROJECTION_SIGN_FAILURE.json` | `projection_sign_joint.py:50`、`119`、`132-137` |
| `run/RELEASE.json` | 不受这个键影响：它只写放行摘要，摘要不含 identities | `release.py:64-66`、`250`；`seed_main.py:82` |
| item12、arms、noise | 按失败隔离的写法应照常完成。这一点正是测试 2、4 要验的，**尚未验证** | `projection_sign.py` 的 `run` 捕获异常 |

若带着这个缺陷进入正式读取，S1 分析会整体失败，而登记第 7 节第 4 条不允许重读。

## 3 修复方案（未实施）

**A（建议）：产物只带摘要，放行身份不变。**

- `projection_bindings.py` 增加 `product_bindings()`，即 `release_identity()` 去掉 `coordinate_system`。
- 上面三处改用 `product_bindings()`。
- 放行侧（`release.py:219`）继续要求完整身份，坐标系确认仍由放行绑定。
- 写出器的禁用规则不动，规格修订（`79406ee0…`）也不用改：第 285 行对 `bindings` 只要求 binding digests。
- 用新脚本从 dev30.tar 建到新目录 dev31，重算两个适配文件的摘要，附对 dev29 的 diff。

**B：改键名，产物与放行都用新名。**

- 坐标系确认会留在产物里，但它不是摘要，超出第 285 行的定义，规格修订要改并重新绑定。
- 改名只是让同一内容不再命中守卫，所以不建议。

## 4 现状

| 项 | 状态 | 依据 |
|---|---|---|
| 绑定核对 C01 | 比 152 项，差异 0，退出码 0；未比 `cl474_core.py`、`cl240_core.py` 的 staging 副本（没有这两份副本） | `s10\records\C01_bindings.txt` |
| dev30 构建 B01 | 退出码 0；97 个成员，改 10、增 10、未改 77；`womdr/`、`standin/` 以外改动 0 | `s10\records\B01_build_dev30.txt` |
| dev30 | 已被本次失败否定，原样保留，未运行 | B01、C02、S04 第 5 节 |
| 规格修订草案 | 已写，`79406ee0…`，未交付 | `s10\src\` |
| `src\projection_sign_joint.py` | 未入包的作废草稿（`cbf788fc…`），原样保留；入包的是 `_r2`（`77e50b4a…`） | B01、S03 D 节 |
| dev31、`s10\tests`、冻结候选、补充 10 报告 | 停止时都不存在 | S03 C 节 |
| 测试 1–4、冻结核心的 8 项测试、替身全流程 | 未做 | 无相应记录 |
| 与摸查"待定"8 条的逐条对照 | 留待补充 10 报告 | — |
| 此前交付的 10 个文件 | 按交付时记下的摘要前缀比 10 项，差异 0；只比这 10 个 | S03 E 节 |
| 远端与真值 | 收到派发后的 shell 命令里没有远端执行，唯一提到 `ssh_log.py` 的一条是本地读它的源码；因此补充 10 期间本会话没有在 241 上读过任何东西 | S04 第 5 节、S05 C 节；范围限于本会话的工具调用 |

## 5 本次用到的脚本

| 脚本（`s10\`） | SHA-256（运行前后相同） | 输出（`s10\records\`） | 退出码 |
|---|---|---|---:|
| `check\c01_bindings.py` | `c1934c7e199434f6d792733ab6ee88740357b48fee8d7badfa6a28489c672d12` | `C01_bindings.txt` | 0 |
| `build\build_dev30.py` | `8de9f5f68e0856655b1a5678c845c45df22d17779426ce4659aaf21d03fbbfa5` | `B01_build_dev30.txt` | 0 |
| `check\c02_static_keys.py` | `b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748` | `C02_static_dev30.txt` | **1** |
| `check\s03_stop_state.py` | `59d903e04296c27c46dabb5974b2ec4cab431dff1610f344c0660b81a5ddf768` | `S03_stop_state.txt` | 0 |
| `check\s04_scan_commands.py` | `0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a` | `S04_scan_preview.txt`、`S07_scan_final.txt`、`S10_scan_final.txt` | 0 |
| `check\s05_scan_context.py` | `ff4b48d2e069e6f5f07dc4e045d5818d87111c255c0c38250dfc45eeabebca54` | `S05_scan_context.txt` | 0 |
| `check\s08_window_commands.py` | `ee847a6ffd1dcfe3db9b80dbdbba8ad82dc88237736acb3bb5bb623618157057` | `S08_window_commands.txt` | 0 |
| 运行器 `check\run_check.sh` | `46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98` | 以上各输出 | — |

停止后另做过只读的 `grep`、`awk` 与通读，用来定位第 2 节引用的行号；它们不作为核对结果。

## 6 破坏性命令扫描（纪律第 12 条）

范围是本会话自 13:00:00 起的全部工具调用，比上次交付（补充 09，13:05:17 发送）早约 5 分钟。原样输出附在文末。对命中的说明：

- **上次交付之前（窗口多扫出来的）：**
  - 13:04:55，对当时尚未交付的 `SURVEY_REVISION_NOTE.md` 追加一次、`sed -i` 一次；
  - 13:05:16，两个记忆文件读出后整体重写，内容为追加。
- **上次交付之后：**
  - 18:07:12，向记忆索引 `MEMORY.md` 追加一行（未覆盖）；
  - 运行器以 `set -C`（禁止覆盖）重定向写出各输出；
  - 没有执行 `rm`、`mv`、`kill`，没有改动已交付文件，也没有改动运行过的核对脚本。
- **第 2 节"脚本正文"里的其他命中：** `s07_s08_finish.py` 与 `ssh_log.py` 在窗口内只被读取、未执行（S08 列有 13:06 之前各命令的全文，S05 A 节列有全部命令的开头）。扫描按文件名配到的 `d22/womdr/release.py` 与 `exec/s07/run_s07.py` 也未执行。列为"正文未扫"的文件名都来自读取或检索命令。
- **扫描之后只剩三步：** 用 `s10\check\s09_assemble_r2.py`（取代从未运行的 `s06_assemble.sh`，输出记入 `s10\records\S11_assemble.txt`）把本文与扫描原文拼成新文件（不覆盖）、计算它的 SHA、发送。这三步不在扫描窗口内。

---

## 附：扫描原始输出 `s10\records\S10_scan_final.txt`

~~~~text
script s04_scan_commands.py sha256 before 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a
runner sha256 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
args 
start 2026-11-22 18:09:35 +0800
===== output
window 11-22 13:00:08 to 11-22 18:09:32 +0800 | tool calls 77 | unreadable lines 0
tools {'mcp__ccd_turn__update_plan': 9, 'Bash': 45, 'Write': 20, 'SendUserFile': 1, 'mcp__ccd_turn__wrap_up': 1, 'Read': 1}
## 0 supplement 10 received ['11-22 17:46:08']
## 1 shell commands scanned 45
11-22 13:04:55 REDIRECT | { echo '```python'; sed -n "/^S = 'SURVEY_PROJECTION/,/^R = 'REPORT_CL436/p" "$F" | sed '$d'; echo '```'; } >> SURVEY_REVISION_NOTE.md
11-22 13:04:55 OVERWRITE | NOW=$(date +%H:%M); sed -i "3s/13:0x/$NOW/" SURVEY_REVISION_NOTE.md
11-22 13:05:16 OVERWRITE | open(p,'w',encoding='utf-8',newline='\n').write(s)
11-22 13:05:16 OVERWRITE | open(q,'w',encoding='utf-8',newline='\n').write(t)
11-22 18:07:12 REDIRECT | printf '%s\n' '- [CL436 supp 10 stopped at C02](cl436-supp10-stopped-c02.md) — dev30 key hits writer guard; no dev31 and no tests until reviewer rules' >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/MEMORY.md"
## 2 distinct script bodies scanned 14
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/build/build_dev30.py 8de9f5f68e0856655b1a5678c845c45df22d17779426ce4659aaf21d03fbbfa5
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/c01_bindings.py c1934c7e199434f6d792733ab6ee88740357b48fee8d7badfa6a28489c672d12
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/c02_static_keys.py b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/run_check.sh 46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98
   REDIRECT | } > "$OUT" 2>&1
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s03_stop_state.py 59d903e04296c27c46dabb5974b2ec4cab431dff1610f344c0660b81a5ddf768
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s04_scan_commands.py 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a
  (this scanner: its own patterns are not printed again)
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s05_scan_context.py ff4b48d2e069e6f5f07dc4e045d5818d87111c255c0c38250dfc45eeabebca54
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s06_assemble.sh 01b8778960af3b8b161bcdf19a9c8dcdaa8b703f39688d8f6ec38f7d80a36b5b
   REDIRECT | } > "$OUT"
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s08_window_commands.py ee847a6ffd1dcfe3db9b80dbdbba8ad82dc88237736acb3bb5bb623618157057
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check/s09_assemble_r2.py 65aa024a51f75c1933c1fdef2a95a2b2a873b540d368527e06697ebe433cc83b
# D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/exec/s07/run_s07.py 9f49e7e18d0e66b10e3586c9d983d0434cf6615674df2bdc7da1573947f8f6df
# C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5fb93c94-6156-4b8b-95ec-a6e74bfd5adf/scratchpad/s07_s08_finish.py 42481b3012643e7cd359212846b5cbeaaa37745c9f0aa00c79c132312819f2bf
   OVERWRITE | open(path, 'w', encoding='utf-8', newline='\n').write(s)
   OVERWRITE | with open(S, 'a', encoding='utf-8', newline='\n') as f:
   OVERWRITE | with open('SUPP02_NOTES.md', 'a', encoding='utf-8', newline='\n') as f:
# C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5fb93c94-6156-4b8b-95ec-a6e74bfd5adf/scratchpad/d22/womdr/release.py 9d6d2d5d4bdcc05266ebf54a978ef19c2d1ce7248b5c531c6e828db30fbe0da5
# D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
   DELETE+KILL | Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
   KILL | ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
   KILL | checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
   DELETE | print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
   OVERWRITE | (d / 'request.txt').write_text(text, encoding='utf-8')
   OVERWRITE | (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
   OVERWRITE | (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
   OVERWRITE | with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
named in a command, body not scanned: ['census.py', 'cl485_core.py', 'cohort.py', 'common.py', 'dev_spine.py', 'entry.py', 'environment.py', 'harness.py', 'harness_more.py', 'harness_s02.py', 'harness_s04.py', 'harness_supp.py', 'hooks.py', 'inputs.py', 'items18.py', 'joint_main.py', 'projection_sign.py', 'projection_sign_joint.py', 'provider.py', 'readings.py', 'ref_core.py', 'rehearse_real.py', 'report.py', 'run_anchor.py', 'run_stage.sh', 'scan_commands.py', 'seed_main.py', 'test_cl485_core.py', 'writers.py']
## 3 file-writing tool calls 20
11-22 13:04:51 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\SURVEY_REVISION_NOTE.md
11-22 13:05:07 Write created C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\never-rewrite-delivered-files.md
11-22 13:05:11 Write created C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\never-loosen-a-failing-check.md
11-22 17:47:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\run_check.sh
11-22 17:47:22 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\c01_bindings.py
11-22 17:56:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md
11-22 17:56:44 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\projection_sign.py
11-22 17:57:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\projection_sign_joint.py
11-22 17:57:57 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\projection_sign_joint_r2.py
11-22 17:58:16 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\src\entry_counted.py
11-22 17:59:59 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\build\build_dev30.py
11-22 18:01:29 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\c02_static_keys.py
11-22 18:06:47 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s03_stop_state.py
11-22 18:07:06 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s04_scan_commands.py
11-22 18:07:10 Write created C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\cl436-supp10-stopped-c02.md
11-22 18:07:38 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s05_scan_context.py
11-22 18:08:49 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\report\STOP_REPORT_BODY.md
11-22 18:08:51 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s06_assemble.sh
11-22 18:09:12 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s08_window_commands.py
11-22 18:09:30 Write created D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s10\check\s09_assemble_r2.py
## 4 stop or agent tools 0
## 5 remote calls and commands naming dev30, after the brief
11-22 17:50:37 ssh_log | cd "/d/Codex/2026-10-23/task-5" && sed -n 1,200p cl131_post_seed2_tools/phase_b/ssh_log.py
11-22 18:00:00 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check" && sha256sum ../build/build_dev30.py ../src/* && bash run_check.sh B01_build_dev30.txt ../build/build_dev30.py
11-22 18:01:30 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/check" && sha256sum c02_static_keys.py && bash run_check.sh C02_static_dev30.txt c02_static_keys.py ../stage/dev30 | grep -v "^ok "
11-22 18:05:35 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation" && date '+%F %T %z' && echo '## tree' && ls -la . s10 s10/* && echo '## uses' && grep -rnE "release_identity|coordinate_system|product_bindings" s10/stage/dev30 && echo '## wr
11-22 18:05:36 dev30 | cd "/d/Codex/2026-10-23/task-5" && cat cl308_womd_noise_controls_presealing/wave2/supp03/scan_commands.py && echo '## runner' && cat cl436_womd_reader_implementation/s10/check/run_check.sh && echo '## build record' && cat cl436_womd_reader_
11-22 18:05:49 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10/stage/dev30" && echo '## RELEASE writes' && grep -nE "RELEASE\.json|RELEASE'|_check_fields|replace_json\(" -r womdr standin && echo '## every writer json call' && grep -nE 
11-22 18:06:09 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10" && echo '## admin copy' && sed -n 50,80p stage/dev30/womdr/release.py && grep -nE "verified\[|verified =" stage/dev30/womdr/release.py && sed -n 76,90p stage/dev30/womdr/s
11-22 18:07:12 dev30 | printf '%s\n' '- [CL436 supp 10 stopped at C02](cl436-supp10-stopped-c02.md) — dev30 key hits writer guard; no dev31 and no tests until reviewer rules' >> "/c/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/MEMORY.md" cd "/
11-22 18:08:07 dev30 | cd "/d/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s10" && grep -nE "summary = \{|def record\(|return dict\(self\.summary\)" stage/dev30/womdr/release.py; grep -nE "_check_fields\(obj\)|raise Stop\('forbidden_field'|^FORBIDDEN_
## counts {"1:OVERWRITE": 3, "1:REDIRECT": 2, "2:DELETE": 2, "2:KILL": 3, "2:OVERWRITE": 7, "2:REDIRECT": 2, "3:created": 20, "5:dev30": 8, "5:ssh_log": 1}
===== end rc 0 2026-11-22 18:09:37 +0800
script sha256 after 0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a
~~~~
