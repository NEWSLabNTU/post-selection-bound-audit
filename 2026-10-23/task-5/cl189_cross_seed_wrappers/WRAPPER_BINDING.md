# CL189 WRAPPER_BINDING（最终版，冻结）

- 2026-11-14，+08:00。依据：派发 `PROMPT_CL189_cross_seed_wrappers.md`（`96b2d49b…25cb8`）与补充 01 `PROMPT_CL189_SUPPLEMENT_01.md`（`ea890acb…82bc`）。
- 本文取代第 1 版（`92487250c48acc7f0a33d0a4f511da0acae0059542478e2dc47f62732870c41a`，记在 `SHA256SUMS_CL189_STOP_01.txt` 里）。第 1 版的写死取值清单原样保留在 §2，只在末列补上处理方式。
- 四项测试全部通过（§5）。下面这些文件从此冻结，CL183 直接使用。

## 1. 冻结的文件

| 文件 | SHA-256 | 作用 |
|---|---|---|
| `wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` | `cl168_cross.py` 的包装脚本 |
| `wrap_cl176.py` | `73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf` | `cl176_cross.py` 的包装脚本 |
| `cl189_compare.py` | `63698a606ca5d7389000ad1ef4f9e3a0dc7bfd2e5556bfddbe97ea9f7448571b` | 回放与角色互换的比较函数 |
| `tests/test_wrappers.py` | `f97ddf69af7e8e1310b24ca21d8b4832adf71090c37541fe42082b9d6ee89de8` | 合成数据测试（9 项） |
| `cl189_real_tests.py` | `787c33e06f2a4822aa840fdbb6271abe3793d70f295b36b446fcee6466ddb1d5` | 241 上的真实数据测试 |

所包装的原脚本都没有改，也没有复制改写：

| 原脚本 | SHA-256 |
|---|---|
| `T5\cl168_cross_seed_s2_s3\cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `T5\cl176_cross_seed_additivity\cl176_cross.py` | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` |
| `T5\cl172_additivity_and_cheap_estimators\cl172_run.py`（不需要包装，见 §2.3） | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` |
| `cl172_analysis.py`、`cl172_sampler.py` | `60965bf6…6b0f`、`e4afc1bb…9d08` |

包装脚本在载入原脚本之前，都先核对原脚本的 SHA（`CL168_SHA`、`CL176_SHA` 常量）。

## 2. 写死取值清单与处理方式

### 2.1 `cl168_cross.py` → `wrap_cl168.py`

| 原脚本行 | 内容 | 处理 |
|---|---|---|
| 36–39 | `REGISTERED` 中两颗种子的 `actions`/`windows` 共 4 个 SHA | 替换。期望值从"期望 SHA 来源"读取，见 §3 |
| 41 | `SEED_S, SEED_T` | 替换为 `--seed-a`、`--seed-b`。第 223、258、333、390、396 行在运行时读取，方向标签与对账键由种子标识生成 |
| 43–44 | `RECON`（H̄、H̄^del） | 替换。值从各种子的 `T1_B1.csv` 按列名 `value` 读取：行条件为 `item` = `H (oracle headroom)` 或 `H^del (policy-legal deletion oracle)`，`metric` = Top-1 ADE，`stratum` = all，`stat` = day-equal mean |
| 45 | `M_MM` | 替换为必填参数 `--m-mm`（不设默认值；种子 1 两对用什么值由 CL183 决定） |
| 108 | `classify` 的默认参数 `m=M_MM`（定义时绑定） | 替换 `classify.__defaults__`。包装脚本断言模块的 `M_MM`、`classify` 默认值、`RUN_CHECKS.json` 的 `m_mm` 三者相等，不等就以 rc 5 退出，正式输出目录不写任何文件 |
| 442、474 | 默认参数 `registered`、`recon` | 调用 `main(argv, registered, recon)` 时显式传入 |
| 1、476、478 | 文档字符串与 help 文字里的种子号 | 不影响输出，不处理 |
| 228–248、436–437 | 列名后缀 `_s`/`_t`、方向键 `st`/`ts`/`ss`/`tt` | 是位置角色，不含种子号，不处理 |
| 457–466 | 对账失败时照样写出全部结果（rc 3） | 原脚本写到暂存目录；只有 rc 为 0 时才逐字节复制到正式输出目录，并写 `WRAPPER_VALUES.json`（补充 01 第 2 项） |

### 2.2 `cl176_cross.py` → `wrap_cl176.py`

| 原脚本行 | 内容 | 处理 |
|---|---|---|
| 35–41 | `REGISTERED` 的 7 个输入 SHA：store、窗口表、B7、CL168 表 3 | 替换。期望值从"期望 SHA 来源"读取，见 §3 |
| 43 | `SEED` | 替换为 `{'2': seed_a, '3': seed_b}`。第 289、312 行在运行时读取 |
| 45 | `TARGET` | 替换：23、32 取该种子对的 CL168 `T3_oracle_transfer.csv`，按方向标签与 `value` 列；22、33 取两颗种子的 `T1_B1.csv` 中 H̄ 一行 |
| 46 | `SAME_A_TARGET` | 替换：取 CL168 `T4_supplement_posthoc.csv` 第 1 项（`direction` = both，`stat` = windows）的 `value` |
| 330–343 | `read_t3`，其中第 336 行的方向字典写死了种子号 | 替换为同构函数，见 §4（补充 01 第 4 项） |
| 309、375、430 | 默认参数 | 调用 `main(argv, registered, targets, same_target)` 时显式传入 |
| 274–275、370–372 | 输出条目文字 `alpha/beta seed 2/3 constant` 与列名 `*_2`/`*_3` | 输出不改。`WRAPPER_VALUES.json` 的 `role_map` 写明 role 2、role 3 各对应哪颗种子（补充 01 第 3 项） |
| 49、342 | `DIRS` 与 `{'23': '33', '32': '22'}` | 只用位置角色键，不处理 |
| 325 | 要求 `windows_tied_max == 0` | 是对数据的要求，不处理 |
| 原脚本失败时 | 只写 `RUN_CHECKS.json`，rc 3 | 同 CL168 的暂存与复制方式 |

### 2.3 `cl172_run.py`：不写包装脚本

- 第 469–471 行：store、窗口表、种子标签、输出目录都由命令行传入。
- 第 473–475 行：只绑定抽样器 SHA，三颗种子共用。
- 第 476–480 行：对账在逐窗内进行，比较的是该种子自己的窗口表。
- `cl172_sampler.py` 第 17 行的 `REG_SEED = 20261113` 是登记的抽样器种子，三颗种子共用。
- 详见第 1 版 §3。

## 3. 期望 SHA 的来源（可配置）

每个输入各给一个来源说明，有两种格式：
- `list::<SHA 清单文件>::<条目名>`：在清单里找 `<sha>  <条目名>` 这一行。必须恰好命中一次，否则停。
- `json::<记录 JSON>::<点号键>::<SHA 清单>::<条目名>`：先按清单核对 JSON 文件本身的 SHA，再取该字段的值。

种子 2、3 用的来源（`cl189_real_tests.py` 中的 `specs()`）：

| 输入 | 来源 |
|---|---|
| 种子 2 `actions.csv` | `json::cl169…/results/t1/cl155_wrap.json::seed_values.registered.actions::SHA256SUMS_CL169.txt::…/t1/cl155_wrap.json`（JSON `b5241cf9…`） |
| 种子 3 `actions.csv` | 同上，取 `…/s3/cl155_A.wrap.json`（`cf476c17…`） |
| 种子 2 / 3 `windows.csv` | `SHA256SUMS_CL151.txt` / `SHA256SUMS_CL167.txt` |
| `store_s2/s3.npz` | CL169 `results/store/store_s2.sha256` / `store_s3.sha256` |
| 两颗种子的 `window_quantities.csv` | `SHA256SUMS_CL152.txt` / `SHA256SUMS_CL167.txt` |
| B7 逐窗表 | `SHA256SUMS_CL172.txt`（`s2_r1`、`s3_r1` 条目） |
| CL168 表 3 | `SHA256SUMS_CL168.txt` |

种子 1 将来改用 `SHA256SUMS_CL182.txt` 的 `list::` 条目，包装脚本不需要改（补充 01 第 1 项）。

对账目标的来源文件不按清单核对：测试 2 需要用改错的副本触发对账失败。它们的路径与 SHA 都写进 `WRAPPER_VALUES.json`。

## 4. `read_t3` 的替换（补充 01 第 4 项）

- 替换函数写在 `wrap_cl176.py` 第 40–53 行，编译时绑定到原模块 `cl176_cross` 的全局命名空间（`bind_read_t3`）。
- 所以 `read_csv`、`SEED` 解析的都是原模块里的对象。其余函数一律只替换取值。

原函数源码（`cl176_cross.py` 第 330–343 行）：

```python
def read_t3(path):
    """CL168 table 3: transfer means (2->3, 3->2) and destination H-bar (self targets)."""
    t = {}
    for r in read_csv(path):
        if r['stat'] != 'day-equal mean':
            continue
        key = {'20261007 -> 20261008': '23', '20261008 -> 20261007': '32'}.get(r['direction'])
        if key is None:
            continue
        if r['item'].startswith('oracle-action transfer'):
            t[key] = float(r['value'])
        elif r['item'] == 'H-bar of the destination seed':
            t[{'23': '33', '32': '22'}[key]] = float(r['value'])
    return t
```

替换函数源码（`wrap_cl176.py` 第 40–53 行）：

```python
def read_t3(path):
    """CL168 table 3: transfer means (2->3, 3->2) and destination H-bar (self targets)."""
    t = {}
    for r in read_csv(path):
        if r['stat'] != 'day-equal mean':
            continue
        key = {'%s -> %s' % (SEED['2'], SEED['3']): '23', '%s -> %s' % (SEED['3'], SEED['2']): '32'}.get(r['direction'])
        if key is None:
            continue
        if r['item'].startswith('oracle-action transfer'):
            t[key] = float(r['value'])
        elif r['item'] == 'H-bar of the destination seed':
            t[{'23': '33', '32': '22'}[key]] = float(r['value'])
    return t
```

逐行差异（`difflib.unified_diff`，在 241 上由 `cl189_real_tests.py` 生成，记在 `REAL_TESTS.json` 里）：只有第 7 行这一处，就是方向字典。

```
--- cl176_cross.read_t3 (original)
+++ wrap_cl176.read_t3 (replacement)
@@ -7 +7 @@
-        key = {'20261007 -> 20261008': '23', '20261008 -> 20261007': '32'}.get(r['direction'])
+        key = {'%s -> %s' % (SEED['2'], SEED['3']): '23', '%s -> %s' % (SEED['3'], SEED['2']): '32'}.get(r['direction'])
```

等价性：种子标识取 (20261007, 20261008) 时，替换函数对真实的 CL168 表 3 返回的字典与原函数完全相同：`{'22': 63.99400844873285, '23': 36.88089981754878, '32': 33.17751691969761, '33': 70.34919138811323}`。

## 5. 测试结果

| 测试 | 本机（合成数据） | 241（真实数据） |
|---|---|---|
| 1. 回放 | 通过 | 通过。CL168：7 个文件中 6 个逐字节相同；`RUN_CHECKS.json` 只有 `checks/started`、`checks/finished` 不同，排除这两项后完全相同。CL176：6 个文件全部逐字节相同 |
| 2. 改错 | 通过 | 通过。两个脚本都以 rc 3 退出，正式输出目录没有建立 |
| 3. 角色互换（CL168） | 通过 | 通过，容差 0 |
| 4. 角色互换（CL176） | 通过 | 通过，容差 0 |
| `read_t3` 等价与差异 | 通过 | 通过 |
| `M_MM` 三者一致（m = 5 的合成例） | 通过 | 回放中三者都是 3.2495481599264366 |

明细见 `REPORT_CL189.md` §3 与 `results/REAL_TESTS.json`（`5f1fa152…3a15`）。
