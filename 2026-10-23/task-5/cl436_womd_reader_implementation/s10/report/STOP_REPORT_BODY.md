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
| `check\s04_scan_commands.py` | `0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a` | `S04_scan_preview.txt`、`S07_scan_final.txt` | 0 |
| `check\s05_scan_context.py` | `ff4b48d2e069e6f5f07dc4e045d5818d87111c255c0c38250dfc45eeabebca54` | `S05_scan_context.txt` | 0 |
| 运行器 `check\run_check.sh` | `46998e31304c7d2d66158afe1a75da76f67e90bc8d3080d2197889b4a096fd98` | 以上各输出 | — |

停止后另做过只读的 `grep` 与通读，用来定位第 2 节引用的行号；它们不作为核对结果。

## 6 破坏性命令扫描（纪律第 12 条）

范围是本会话自 13:00:00 起的全部工具调用，比上次交付（补充 09，13:05:17 发送）早约 5 分钟。原样输出附在文末。对命中的说明：

- **上次交付之前（窗口多扫出来的）：**
  - 13:04:55，对当时尚未交付的 `SURVEY_REVISION_NOTE.md` 追加一次、`sed -i` 一次；
  - 13:05:16，两个记忆文件读出后整体重写，内容为追加。
- **上次交付之后：**
  - 18:07:12，向记忆索引 `MEMORY.md` 追加一行（未覆盖）；
  - 运行器以 `set -C`（禁止覆盖）重定向写出各输出；
  - 没有执行 `rm`、`mv`、`kill`，没有改动已交付文件，也没有改动运行过的核对脚本。
- **第 2 节"脚本正文"里的其他命中：** `s07_s08_finish.py` 与 `ssh_log.py` 在窗口内只被读取、未执行（S05 A 节）。扫描按文件名配到的 `d22/womdr/release.py` 与 `exec/s07/run_s07.py` 也未执行。列为"正文未扫"的文件名都来自读取或检索命令。
- **扫描之后只剩三步：** 用 `s10\check\s06_assemble.sh` 把本文与扫描原文拼成新文件（不覆盖）、计算它的 SHA、发送。这三步不在扫描窗口内。

---

## 附：扫描原始输出 `s10\records\S07_scan_final.txt`

