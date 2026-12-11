# CL436 补充 10A 停止报告：原字节 C02 在 dev31 上再次失败

2026-11-22（+08）。依据补充 10A（`76e38df30053c702a5a923d45fd99378f033cf32b6d9b76ce342c676db280152`）第 3 条"再失败就停"与核对纪律 v2 第 1 条。**本文件不是补充 10 的交付报告。** 相对路径以 `cl436_womd_reader_implementation\` 为根；代码行号指 `s10\stage\dev31\`。未使用工作流与子代理。

## 0 结论

- **dev31 已按方案 A 建成**（`a641b53b648e86196df7eefc308ecf8c713c9f9e017057116cd4465e8e22d758`）：对 dev30 改 3 个文件，另 94 个成员不变。
- **C02 原字节重跑，再次失败：** 计入 238 项，失败 1 项，仍是 `coordinate_system`，退出码 1。已停：未改 C02，未部署，补充 10 的测试一项都没跑。
- **责任在我上一份停止报告（`472b61fd…`）：我提的通过条件不可能成立。** C02 不分用途地扫描 `projection_bindings.py` 里的全部关键字参数名，而方案 A 必须把这个键留在该文件的 `release_identity()` 里。我提议"方案 A + 原字节 C02 通过"时没有拿脚本对照方案，审查方的裁定因此建立在我的错误前提上。
- 这一点在建 dev31 之前已看出，并先写入 `s10\records\P01_prediction_before_C02_dev31.md`（`25586a70…`），随后照 10A 原样执行。没有用搬移、拆写或运行时拼出键名的办法让 C02 通过。
- 停下后通读代码，另见两处需要裁定（第 4 节）。它们都牵涉规格修订，最好在跑测试之前一并裁定，免得测完再重建。

## 1 请裁定

| # | 问题 | 建议 | 其他选项 |
|---|---|---|---|
| 1 | C02 怎样了结 | **甲：** 另存新核对 C03（内容见第 3 节），先报 SHA，审查方同意后再运行 | **乙：** 裁定这一项为预期命中，两次失败输出原样保留，产物键名改由测试 3（真实 Writer）把关 |
| 2 | 产物里有规格修订没列出的字段（4.1） | 另存修订新稿，把这些身份与状态字段列进去 | 从产物删去这些字段 |
| 3 | 伴随表小格子仍写出动作数（4.2） | 照宿主 `addendum_cell` 的口径压掉 `actions`，修订第 3 节同步写明 | 维持现状，在修订里明说动作数属于可保留的 count |

第 2、3 项若采纳建议，需要新的修订文件与 dev32（修订摘要已被绑定），并且需要解除 10A"规格修订不改"的限制。

## 2 已执行的两步

### 2.1 dev31（10A 第 1、2 条）

| 文件 | 改动行 | 内容 |
|---|---|---|
| `womdr/projection_bindings.py` | −2 +7 | 新增 `product_bindings()`（第 33–35 行），只取以 `_sha256` 结尾的项；两个适配文件的摘要随之更新 |
| `womdr/projection_sign.py` | −1 +1 | 第 220 行改用 `product_bindings()` |
| `womdr/projection_sign_joint.py` | −2 +2 | 第 59、119 行改用 `product_bindings()` |

- 依据：`s10\records\B02_build_dev31.txt`（脚本 `26e1351c…`，退出码 0）。它比了 97 个成员，并在建包前后各核一次 dev30 的 tar、摘要表与目录三者一致。完整 diff 见附一。
- 与我上一份报告第 3 节的一处差别：那里写的是"去掉 `coordinate_system`"，会留下非摘要项 `stage`。10A 第 1 条写"只带摘要"，所以 `stage` 也不进产物；它仍在放行身份里。
- `release.py:219` 未动。

### 2.2 C02 重跑（10A 第 3 条）

| 项 | dev30（首次） | dev31（本次） |
|---|---|---|
| 脚本 SHA，运行前后 | `b3e5558a…` | `b3e5558a…` |
| 原始输出（`s10\records\`） | `C02_static_dev30.txt`（`b02b3ce8…`） | `C02_static_dev31.txt`（`37aa6c2a…`） |
| 计入 / 失败 | 238 / 1 | 238 / 1 |
| 失败项 | `coordinate_system \| womdr/projection_bindings.py` | 同左 |

两份输出各 252 行。除参数、时间与适配文件的摘要字符串外没有不同的行（`S12_locate_and_state.txt` A 节）。**也就是说，C02 分不出有缺陷的 dev30 和已改的 dev31。**

失败项的出处（S12 B、C 节，范围是两个树里全部 `.py` 文件的文本）：

- `coordinate_system` 在 dev31 只出现一次：`womdr/projection_bindings.py:29`，在 `release_identity()` 内。
- dev31 中调用 `release_identity()` 的是 `release.py:219`、替身放行构造三处（`cohort.py:962`、`969`，`rehearse_real.py:110`）和 `product_bindings()` 本身（第 35 行）。两个 S1 产物模块不再调用它。

这是失败项的定位清单，**不是替代 C02 的通过结论**。

## 3 选项甲：C03 的内容（未写、未运行）

- **为什么改：** C02 看的是名字在源码里出现与否，看不出它是否进入产物。
- **沿用：** C02 的 A、B、C 三部分，范围与规则不变。
- **唯一例外，按位置绑定：** `womdr/projection_bindings.py` 中 `release_identity()` 内的关键字 `coordinate_system`。同名出现在任何别处仍算失败。
- **新增三项：**
  1. 求出 `product_bindings()` 的返回值，递归地用写出器原正则核对全部键名，并核对每个值都是摘要；
  2. `release_identity()` 必须仍含坐标系确认；
  3. 两个产物模块不得调用 `release_identity()`。
- **对照：** 先在 dev30 上跑，必须失败；再在 dev31（或 dev32）上跑。两份输出都留存。
- **仍不覆盖：** 其他运行时拼出的键名与真实写出。测试 3 照做。

不建议、也没有做：把键搬到 C02 不扫描的文件，或拆写键名。两者都只是绕过核对。

## 4 通读另见的两处（读代码所得，未运行，未改）

### 4.1 产物字段超出规格修订所列

补充 10 约束 7 要求输出只走修订新增的行，v0.3 第 439 行也禁止"any other unlisted payload"。修订（`79406ee0…`）第 273–285 行的 Fields 栏没有列出以下字段：

| 产物 | 未列字段 | 代码 |
|---|---|---|
| 种子产物 | `analysis`、`seed`、`site_index` | `projection_sign.py:215`、`220` |
| 种子失败记录 | `analysis`、`seed` | `projection_sign.py:235`；`hooks.py:15` |
| 跨种子产物 | `analysis`、`n_passing`、`final_list_sha256`、`site/windows_aligned`、`site/suppressed` | `projection_sign_joint.py:86`、`108`、`116-119` |
| 跨种子产物里各种子 | `status`、`category`；`donor_sequence`（属第 285 行，而第 284 行只说带 273–281 行） | `projection_sign_joint.py:76-81` |
| 跨种子失败记录 | `analysis` | `projection_sign_joint.py:135`；`joint_main.py:312` |

修订自身还有一处不一致：第 1 节说第 285 行的路径相对于种子产物，第 2 节又把它列入两个跨种子文件。新稿要一并改正。

### 4.2 伴随表小格子的动作数

- 主表在支持场景不超过 4 个时，连 `losses`、`actions` 一起压掉（`projection_sign.py:25`、`99`）。
- 伴随表在同样情形只压比率与相关，各符号格与各组的 `actions`（动作数，不是场景数）仍会写出（`projection_sign.py:121-133`）。
- 宿主对附录小格子的实现 `writers.addendum_cell` 只留 `n`、`units`、`level` 与 support 类计数，不留 `actions`。
- 修订第 3 节逐项所列与现代码一致，所以这是修订草案本身比宿主口径松。v0.3 第 439 行只写"count"，没有说明是哪一种计数，我不自行解释。

### 通读的范围

- **读了：** 三个新模块、`entry_counted`、两个冻结核心（`cl485`、`cl474`）、`seed_main.run_seed`、`joint_main`、`item12`、`hooks`、`writers`、`entry`、`environment`、`common`、`Ledger`，以及 `release` 中验放行与比清单的部分。
- **没读或只检索过：** `arms`、`noise`、`readings`、替身流程各检查项的内部，以及 `womdr` 的其余模块。
- 通读不能代替测试；**不据此声称没有别的缺陷。**

## 5 现状

| 项 | 状态 | 依据 |
|---|---|---|
| dev30 与 C02 首次输出 | 原样保留 | B02；S12 E 节 |
| dev31 | 已建，未部署，未运行 | B02；扫描第 5 节 |
| 测试 1–4、冻结核心测试、替身全流程 | 未做 | S12 D 节：`s10/tests` 不存在 |
| 补充 10 报告、冻结候选、代码摘要表 | 未写 | S12 D 节 |
| 241 与真值 | 收到补充 10 以来，本会话没有远端执行，也就没有在 241 上读任何东西；本地只读代码、文档与记录 | 扫描第 5 节（其中唯一的 `ssh_log` 命中是本地读包装器源码） |

本次脚本（运行前后 SHA 相同，均经 `run_check.sh` `46998e31…`）：

| 脚本（`s10\`） | SHA-256 | 输出（`s10\records\`） | 退出码 |
|---|---|---|---:|
| `build\build_dev31.py` | `26e1351ca7cec80f9ef461a03b104748b1c47d74bb361e4fd733d62536fc1711` | `B02_build_dev31.txt` | 0 |
| `check\c02_static_keys.py` | `b3e5558a12843bfe8662a425e30a188c06c6831699f6cd68bc5c9d2540e5b748` | `C02_static_dev31.txt` | **1** |
| `check\s12_locate_and_state.py` | `a40e50cb6a32214e6f7a1ec9fa309e7455a60e346988eb55ce961bed93c7c1c2` | `S12_locate_and_state.txt` | 0 |
| `check\s04_scan_commands.py` | `0bffee40785ae88651f3acf7881bf51fda6bf09c2de0969d6ab08ed58810297a` | `S13_scan_10A.txt` | 0 |

## 6 破坏性命令扫描（纪律第 12 条）

沿用原字节的扫描脚本，窗口是 13:00:00 至运行时刻，完整覆盖上次交付（补充 10 停止报告，约 18:10）以来的全部工具调用。原文见附二。

- **上次交付以来的写入：**
  - 以独占方式新建 dev31 各文件、脚本、记录与报告；
  - 新建一个记忆文件，并向记忆索引 `MEMORY.md` 追加一行。
- **上次交付以来没有：** `rm`、`mv`、`kill`、覆盖写，以及对已交付文件或核对脚本的改动。
- 窗口里 18:10 之前的命中已在上一份报告第 6 节说明。脚本正文中的命中含未执行的脚本与包装器里的文字。
- 扫描之后只有三步不在窗口内：`s10\check\s14_assemble_10A.py` 把本文、diff 与扫描原文拼成新文件（输出记入 `S14_assemble_10A.txt`），计算 SHA，发送。

---
