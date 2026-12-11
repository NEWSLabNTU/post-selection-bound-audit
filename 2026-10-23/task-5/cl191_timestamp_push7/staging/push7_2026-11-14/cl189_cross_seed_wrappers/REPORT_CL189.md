# REPORT CL189：跨种子分析脚本的包装脚本（种子 2、3）与种子 2、3 checkpoint 中转

- 派发 `PROMPT_CL189_cross_seed_wrappers.md`，实测 SHA `96b2d49be3d2143cc230178d125e90905fb4debd33608f8c252b60f853025cb8`。
- 补充 01 `PROMPT_CL189_SUPPLEMENT_01.md`，实测 SHA `ea890acb5300dfc7a000939f8968feb45df08e4ef2289cb0365e3a740a8382bc`。
- 两个 SHA 都与用户消息一致。2026-11-14，+08:00。
- 第一次停止：`REPORT_CL189_STOP_01.md`（`147d812d…b61f`）提出五项歧义。补充 01 全部按甲裁定，本次照此完成。
- **结论**：四项测试全部通过，包装脚本已冻结。两个 checkpoint 复制到本机后，重算的 SHA 与记录一致。访问记录追加了两条。
- 没有启动多代理工作流。

## 1. 绑定核对（派发 §0）

全部一致：
- 五个脚本：`cl168_cross.py` `ed64ad2a…`、`cl176_cross.py` `20dabc5a…`、`cl172_run.py` `33310765…`、`cl172_analysis.py` `60965bf6…`、`cl172_sampler.py` `e4afc1bb…`；
- `cl152_desc.py` `072fa085…`；`stat_inference.py` `f102a34b…`；城市表 `8998cbaa…`；
- 补充说明 5 `ee328110…`、补充说明 6 `a4c6ea02…`；
- 输入数据：由原脚本与包装脚本在运行时重算 SHA，并与期望值比对，见 §3。

241 上被引用的 CL168 运行目录 `/home/thsxw/cl131/cl168_cross_seed/` 中的辅助文件，部署时重算了 SHA，都与登记值一致：`cl152_desc.py`、`stat_inference.py`、城市表、`ego_scorer.py`；`tools_sha256` 是 `914a27ae…`。

## 2. 写死取值清单

逐行清单与处理方式见 `WRAPPER_BINDING.md`（最终版）§2。摘要如下：
- **CL168**：
  - 替换的取值：第 36–39 行的 4 个输入 SHA、第 41 行的 `SEED_S`/`SEED_T`、第 43–44 行的 `RECON`、第 45 行的 `M_MM`，以及第 108 行 `classify` 的默认参数（定义时绑定）。
  - 第 457–466 行"失败也写结果"，用暂存目录处理。
- **CL176**：
  - 替换的取值：第 35–41 行的 7 个输入 SHA、第 43 行的 `SEED`、第 45 行的 `TARGET`、第 46 行的 `SAME_A_TARGET`。
  - 第 336 行 `read_t3` 内的方向字典，用同构函数替换。
  - 第 274–275 行与第 370–372 行输出里的 "seed 2/3" 是位置角色，输出不改，写明角色映射。
- **CL172**（`cl172_run.py`）：没有种子专属的写死取值，不写包装脚本。依据是第 469–475 行，以及 `cl172_sampler.py` 第 17 行的登记抽样器种子。
- CL185 §4.2 列出的各项都在清单里。它没有列出、本次补上的是：
  - CL168 第 108 行 `classify` 的默认参数，以及第 457–466 行失败时也写出结果；
  - CL176 第 274–275 行与第 370–372 行的角色文字。

## 3. 四项测试

**本机（合成数据）**：`tests/test_wrappers.py`，9 / 9 通过。数据沿用 CL168、CL176 各自测试里的合成构造。

- 首次运行时临时文件写到了系统临时目录；测试结束时已自行删除。
- 最终一次本机运行把临时目录设在本任务目录的 `tmp/` 下，同样 9 / 9 通过（`results/tests_local.log`）。

**241（真实数据）**

- 部署到新目录 `/home/thsxw/cl131/cl189_wrappers/`（ssh_log #173，19:12），全程只用 CPU，`nice -n 19`。
- 部署前的 `nvidia-smi`：GPU0 上有一个其他用户的进程（`sf_server_cu128`，约 7.4 GB），GPU1 空闲。本任务没有碰任何进程。
- 241 上先跑同一套合成测试（9 / 9），再运行 `cl189_real_tests.py`，用时 39.9 s，rc 0。
- 每次调用包装脚本都启动一个新的解释器。

| 测试 | 结果 |
|---|---|
| 1. 回放（CL168） | 与原交付 `/home/thsxw/cl131/cl168_cross_seed/out/` 比较：`T1`–`T4`、`BANDS.json`、`window_cross.csv` 共 6 个文件逐字节相同。`RUN_CHECKS.json` 只有 `checks/started`、`checks/finished` 两行不同（运行时刻），排除这两个字段后完全相同。**被排除的字段只有这两个** |
| 1. 回放（CL176） | 与原交付 `/home/thsxw/cl131/cl176_cross_seed/run/r1/` 比较：6 个文件**全部逐字节相同**，没有排除任何字段 |
| 2. 改错（CL168） | 把 CL152 `T1_B1.csv` 复制一份，H̄ 加 1e-6（副本 `d9ab5800…`）。原脚本对账失败返回 rc 3，包装脚本以 rc 3 退出。正式输出目录没有建立，暂存目录保留 |
| 2. 改错（CL176） | 把 CL168 `T4_supplement_posthoc.csv` 复制一份，第 1 项 193 改为 194（副本 `4dbfe94d…`）。结果同上：rc 3，正式输出目录没有建立 |
| 3. 角色互换（CL168） | 种子 3 放在第一个位置。表 1 的 2 行、表 2 的 6 行、表 3 的 6 行（两个方向对调）、表 4 的 30 行都相同，容差 0；`BANDS.json` 相同。另外按 `_s`↔`_t` 对调列后，`window_cross.csv` 的 2,915 行也相同 |
| 4. 角色互换（CL176） | 23↔32、22↔33 对调。表 1 的 35 行（"seed 2/3" 条目按角色映射）、表 2 的 36 行、表 3 的 2 行都相同，容差 0；`BANDS.json` 的 23 个带相同。逐窗 2,915 行按列对调后相同。`RUN_CHECKS.json` 按键对调后相同 |
| `read_t3` 等价与差异 | 种子标识取 (20261007, 20261008) 时，替换函数与原函数对真实表 3 返回同一个字典。逐行差异只有方向字典一行，见 `WRAPPER_BINDING.md` §4 |
| `M_MM` 三者一致 | 回放中模块的 `M_MM`、`classify` 默认值、`RUN_CHECKS.json` 的 `m_mm` 都是 3.2495481599264366。合成测试用 m = 5 验证了替换生效：分类计数与条目文字都随之改变 |

- 原交付在 241 上的文件 SHA 与本机交付清单逐个一致（`REAL_TESTS.json` 的 `original_outputs_sha256`）：
  - CL168 的 7 个文件，与 `SHA256SUMS_CL168.txt` 一致；
  - CL176 的 6 个文件，与 `results/r1.sha256` 一致。
- 取回的 79 个文件与 241 上的 SHA 逐个一致（ssh_log #178；完整清单 `results/fetch_full.sha`）。

`WRAPPER_VALUES.json` 示例（回放与互换的四次成功运行各写一份）：
- 种子 2 `actions.csv` 的期望 SHA `c7aebaa9…` 来自 CL169 `results/t1/cl155_wrap.json`，该 JSON 本身的 SHA 已按 `SHA256SUMS_CL169.txt` 核对（`b5241cf9…`）。
- CL176 互换运行的角色映射是 role 2 = 20261008、role 3 = 20261007。

## 4. 种子 2、3 的 checkpoint（派发 §4，按补充 01 第 5 项）

| 种子 | 241 源文件（只读） | 本机 `ckpt\` | 字节 | SHA-256（复制后重算） | 记录 |
|---|---|---|---|---|---|
| 2 | `/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt` | `seed2_epoch=100-b32f9d9371c094e85.ckpt` | 18,228,455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` | `REPORT_CL135.md` 第 9、19 行，一致 |
| 3 | `/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt` | `seed3_epoch=100-b64f61b32ff894cdf.ckpt` | 18,228,519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` | 派发给出的全长 SHA，路径见 `REPORT_CL165.md` 第 21 行，一致 |

- 复制方式：经 ssh_log 以 base64 读出（#175、#176），服务器上的文件没有改动。
- 传输用的中间文件放在 `results/ckpt_transfer/`，`ckpt\` 里只有这两个 checkpoint。

## 5. 访问记录

`T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加了两条：
- **第 17 条**：补记审查方 17:4x 的查看。
- **第 18 条**：本任务的回放与角色互换测试。

追加后的完整 SHA-256：`984c853bbcfd2b8de9d62ca3faaadc7e654d4465ac143192c2b84595b326b340`。

## 6. 过程与约束

| ssh_log | 时间 | 内容 |
|---|---|---|
| #172 | 19:11 | 部署尝试：VPN 断开，连接超时，没有执行任何命令 |
| #173 | 19:12 | VPN 重连后部署：先 `nvidia-smi`；tar 与清单核对通过；合成测试 9/9；真实测试启动 |
| #174、#177 | — | 状态 |
| #175、#176 | — | 只读复制种子 2、3 的 checkpoint |
| #178 | 19:13 | 取回结果 |

- 只连 241，没有连 243。全程只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）。
- 没有用 sudo，没有碰任何进程，没有向已有终端发送输入。
- 241 上只写了新目录 `/home/thsxw/cl131/cl189_wrappers/`，其余文件只读。
- 没有碰种子 1 的任何文件；没有读真值，没有解锁；没有读或列出 confirmation 与 sealed。
- 没有改动或删除任何已有文件，访问记录只追加。
- `WRAPPER_BINDING.md` 按补充 01 的要求从第 1 版更新为最终版，第 1 版的 SHA 留在 `SHA256SUMS_CL189_STOP_01.txt` 里。
- 本机只写了本任务目录，加上访问记录的两条追加。
- 原脚本没有改，也没有复制改写。
- 包装脚本里只有一个函数替换：按补充 01 第 4 项获准的 `read_t3`。
- `wrap_cl168.py` 的 `run`/`main` 带一个只在 Python 层可用的测试参数 `_test_common`，命令行里不暴露。只有合成测试用它，目的是换入合成的城市表 SHA（这是三颗种子共用的取值）。真实运行没有使用它，`WRAPPER_VALUES.json` 里记为 `null`。

## 7. 交付

- `REPORT_CL189.md`（本文件）。
- `WRAPPER_BINDING.md`（最终版）。
- 包装脚本与测试：`wrap_cl168.py`、`wrap_cl176.py`、`cl189_compare.py`、`cl189_real_tests.py`、`tests/test_wrappers.py`。
- 部署：`build_deploy.py`、`s_launch.template.sh`、`deploy_cl189.tar`（`dc88c6c4…`）、`deploy_manifest.sha256`。
- 结果：`results/`。
- `ckpt\` 下的两个 checkpoint。
- 全部文件的 SHA 见 `SHA256SUMS_CL189.txt`，含 ssh_log #172–#178。
