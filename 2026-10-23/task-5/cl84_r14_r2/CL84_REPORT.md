# CL v0.84 报告：R14-r2、阶段 C 报告勘误、14 项映射记录重生成、评分帧断言登记（只本地）

状态：**DRAFT_NOT_FROZEN**。

- 只在本地完成，没有连服务器（没有 SSH）。
- 没有改任何冻结函数，也没有改原报告、旧规则 R14 及其旧判定。全部新内容写在新文件中。
- 本报告不作放行：14 项映射是规则修订的应用结果，不是 FILTER_CONFIRMED，也不是缺失接受。
- 交付后停止。确认外壳的部署 / 运行、dev 残留验收、A5 补写都不在本任务内，均未做。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl84_r14_r2`，`NL` = `D:\Codex\NewsLab RTX5090\数据集`。

## 0. 结果摘要

- **R14-r2**（P1）
  - 规则文件 `OUT\r14_rule_r2.py`，条文 `OUT\R14_R2.md`。
  - 只有两处改动：
    - A：新增一类允许行，即精确的 `object type … not selected` 行；
    - B：日志无逐行标识时，接受"代码结构 + 全文顺序"组合作为上下文证据。
  - 类型条件只经源码证明路径成立。证明文件 `R14_R2_PROOF.json` 中，类型条件与上下文代码两项都是 CLOSED，登记限制 L1–L5。
- **测试**
  - 旧 R14 原样重跑 PASS 28/28；输出与 CL81 证据逐字节相同。
  - R14-r2 下 28 个旧用例全部保持旧预期，**改变预期 0 例**。
  - 新增 33 例 33/33 符合预期。
  - 证明路径判别 13/13。
- **14 项映射**（`R14_R2_MAPPING_14.json`）：MAPPED 14 / NOT_MAPPED 0 / UNVERIFIED 0。
  - 11 项依赖类型证明（含限制 L1/L2）；不接受该证明时为 MAPPED 3 / UNVERIFIED 11。
  - 14 项都依赖上下文代码证明；不接受时为 UNVERIFIED 14。
- **P2 勘误**：`T5\cl75_driver_v4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`。769 / 699 / 14,689 由执行方独立复算，结果相同。
- **P3**：`SCORING_FRAMES_ASSERTION_2915.json`。
  - 2,915/2,915 的评分帧 21–50 全部有效，与 `T_in` 差异 0。
  - 差异登记 `ELIGIBILITY_DISCREPANCY_REGISTER.md`，标为"冻结评分规则前须消除，待裁定"。
- **P4 勘误附记**：`OUT\ERRATUM_CL82_REPORT_r1.md`。

## 1. 提示、附言与实际文件的绑定关系

### 1.1 两份文件的 SHA（开工前核对，交付前复核，均一致）

| 文件 | 角色 | SHA-256（本机实算） | 与派发消息 |
|---|---|---|---|
| `OUT\PROMPT_CL_v0_84_R14_r2_erratum_local.md`（4,683 B） | 提示 | `e0b552db137c321840ca02217a7a720c9f4cb441f5e83942a0e9704f277e1545` | 一致 |
| `OUT\APPROVAL_NOTE_CL_v0_84.md`（7,143 B） | 批准附言；与提示冲突时以附言为准 | `cd12c5200d4d927a2a5c308bdf8c0a86584b107dd61b89cf73b80fc84576b93d` | 一致 |

附言第 3 行绑定的提示 SHA 与上表相同。两个文件都没有改动。

### 1.2 条款 → 实际文件

| 条款 | 落实 | 文件 / 位置 |
|---|---|---|
| P1 新增允许行（同场景、同上下文、no-center 之前、精确文本） | 规则 A 部分：精确全行匹配；行段须紧接唯一 no-center 行；有逐行标识时须同标识 | `r14_rule_r2.py` 中 `evaluate` 的 R14-r2 A 段；`R14_R2.md` §2.2 |
| P1 类型值条件 → **附言第 1 条取代** | 只经源码分支证明路径（T0–T6）；不输出、不推断类型值或对象 ID；证明缺失或未闭合 → UNVERIFIED | `tools\r14_r2_proof.py` → `R14_R2_PROOF.json` `type_condition_proof`；规则中的 `type_condition` |
| 附 A 打印点唯一性独立复核 + 限制登记 | 写入进程执行的 15 个模块中精确 print 只有 B L671；另扫 vendored 上游全树 82 个 `.py`、v0_48 sources 12 个 `.py`；限制 L1–L5 | `R14_R2_PROOF.json` `print_site_scan`、`limitations`；`R14_R2.md` §3 |
| P1 其余条件不变；不作通用忽略；不硬编码 scene_id | R14 (i)–(v) 原样实现；源码不含任何 16 位十六进制 ID（测试断言） | `test_r14_rule_r2.py` 第 3 部分 |
| P1 上下文证据组合；保留"无 worker 标识" | 规则 B 部分：代码证明 C1–C4 加上规则自算的顺序证据；记录 `log_has_worker_identifier: false` | `R14_R2_PROOF.json` `context_code_proof`；映射 JSON `order_evidence` |
| P1 新增测试（正例：零条 / 一条 / 多条；反例四类） | 33 例 | `tests\test_r14_rule_r2.py` 第 2 部分 |
| P1"原 28 例须仍通过" → **附言第 2 条取代** | 旧 R14 原样重跑 28/28；R14-r2 下逐例对照，改变 0 例，原因见 §3 | `evidence\test_r14_rule_R14_original_rerun.out.json`；`evidence\test_r14_rule_r2.out.json` `part1` |
| P1 14 项映射记录（三态 + 逐条件） | 每项 13 个条件逐条给出结果；性质字段写明"规则修订的应用结果" | `R14_R2_MAPPING_14.json` |
| P2 阶段 C 报告勘误（原件保留） | 勘误正文按用户裁定原文；绑定原报告、native.log、R1 证据、驱动版本的完整 SHA；执行方复算 | `T5\cl75_driver_v4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`；`evidence\ERRATUM_COUNTS.json` |
| P3 评分帧断言 → **附言第 3 条取代归属表述** | 写"委托方已报告本地核验结果；执行方独立复算"；先核输入 SHA，再核逐行掩码长度与布尔解析；保存脚本并记 SHA | `tools\scoring_frames_assertion.py` → `SCORING_FRAMES_ASSERTION_2915.json` |
| 附 B 只作委托方报告 | 只在对照栏列出附 B 数值，不作依据；复算结果与附 B 各项相同 | `SCORING_FRAMES_ASSERTION_2915.json` `comparison_with_annex_b_report` |
| P3 资格判据差异登记（不改冻结函数） | 协议第 51 行与函数第 240 行；一般不等价；本批不影响 T、R、783；待裁定 | `ELIGIBILITY_DISCREPANCY_REGISTER.md` |
| P4 两处描述修正（不改原件） | 进程分类：不写"更严"，说明两条规则互不包含；Unpickler：逐一列出新增的 8 个内建类型，并写明不构成放宽授权 | `ERRATUM_CL82_REPORT_r1.md` |
| 附言：只本地、交付后停；不授权外壳 / dev 验收 / A5 | 未连服务器；上述三项未做 | 本报告 §7 |

## 2. 文件清单与 SHA

### 2.1 新文件（本任务写入，全部为新建）

| 文件 | 内容 | SHA-256 | 字节 |
|---|---|---|---|
| `OUT\r14_rule_r2.py` | R14-r2 规则实现 | `bc7b75fb93e7e1912df2411b0ac5cf80051a2eb8af3e3640c68418aa8d644005` | 17,068 |
| `OUT\R14_R2.md` | 条文、证明路径、测试、14 项应用 | `37290b4a2093745f8db5ac3217a98006f4131fe3b688c71a21f53fabdc5497df` | 17,598 |
| `OUT\R14_R2_PROOF.json` | 类型条件与上下文代码证明、唯一性扫描、限制、文件清单 | `c35feff4f88383185e76e48b8fd94febf8a55d1bf810dff9b4fb703e2fba12a3` | 27,209 |
| `OUT\R14_R2_MAPPING_14.json` | 14 项映射记录 | `5072a08573a1b8dcbb22f35b5698d5ebbf5c47a23dcd99c3274984378fb47484` | 74,875 |
| `OUT\SCORING_FRAMES_ASSERTION_2915.json` | 30 帧断言（逐项 + 汇总 + 差异数） | `1b26eb22d27c14283291c5e8e75aa41398ae5537664589434d0ef0f01a0ddc5f` | 957,965 |
| `OUT\ELIGIBILITY_DISCREPANCY_REGISTER.md` | 资格判据差异登记 | `4a5b1a12c71f90eab28a162c3377014f6d682b1f83860847d1a7c73a755fbc63` | 3,569 |
| `OUT\ERRATUM_CL82_REPORT_r1.md` | P4 勘误附记 | `2318db0c84afa0a5d7bc3ff7254467c37802dbf170fbbef2902442ae29493b4a` | 4,201 |
| `T5\cl75_driver_v4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` | P2 勘误 | `ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016` | 3,730 |
| `OUT\tools\r14_r2_proof.py` | 证明路径工具（AST，只读） | `152931c78d0c3de54ad7841a667e7b6af4aae6108b02435ec9f6a39688e29706` | 30,904 |
| `OUT\tools\r14_r2_mapping_14.py` | 14 项映射生成 | `527cd87375141f0d1892030a60f88a21c46f34aef793ce89630f30d6c5a54c29` | 9,368 |
| `OUT\tools\erratum_counts.py` | P2 复算 | `3ea45bee9bce2f10ecc24c28653697621a61f91abf9932b1a8f6f15d47ed141d` | 6,228 |
| `OUT\tools\scoring_frames_assertion.py` | P3 复算脚本 | `414fa420835ba0656fc43ec407e990beb4709bcac2d4b9b7b89582dcd779535e` | 7,370 |
| `OUT\tests\test_r14_r2_proof.py` | 证明路径判别测试 | `5012097b84fa6be95d3459d890751df41fe40c0777042d35192294157c738030` | 6,689 |
| `OUT\tests\test_r14_rule_r2.py` | R14-r2 测试（三部分） | `b90a20185a2f45ca30826e58399c6fd3beac945d6e4dcabb225bb5dfc55015a0` | 14,793 |
| `OUT\evidence\ERRATUM_COUNTS.json` | P2 复算输出 | `89eb6a65a1bc6ef2e72848052879353a2784df109b7e9f3042bbe562ac011ace` | 153,442 |
| `OUT\evidence\test_r14_r2_proof.out.json` | 测试输出 | `baaf8988a28fad00f2ee27b8cf7e51ed5b475298c73dcb20f833095f295adb59` | 3,739 |
| `OUT\evidence\test_r14_rule_r2.out.json` | 测试输出 | `54d7ddc33ffee72b55f09c7bb8a6670e484ad578ebcd789fa690ece02111c986` | 41,672 |
| `OUT\evidence\test_r14_rule_R14_original_rerun.out.json` | 旧 R14 测试原样重跑的输出 | `783216fa5425cd8e9d55ab779cde1b58b75bbbd5a4fc9892569a2148ee461615` | 25,006 |
| `OUT\evidence\*.stderr.txt`（3 个） | 各测试 stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（空） | 0 |

运行方式：所有脚本与测试都用本机 Python 3.9.13 的 `python -B` 运行，stdout 用 `PYTHONIOENCODING=utf-8`。结果 JSON 一律以 `xb` 新建，不覆盖已有文件。所有工具都只读输入。

### 2.2 原件与冻结对象（交付前复核 SHA，均未改动）

| 对象 | SHA-256 |
|---|---|
| `T5\cl81_dev_v1\tools\r14_rule.py`（旧 R14） | `48b7227efd9a8781bf5ca1a73ebb44ef1266deabd906e3068508a2d8395a0dca` |
| `T5\cl81_dev_v1\tests\test_r14_rule.py` | `088dc3c21889d0e496350205ed8736d94e4a9e663eaa220d6c63af838becf3d3` |
| `T5\cl81_dev_v1\evidence\R14_DRYRUN_14_DRAFT.json`（旧判定：UNVERIFIED 14） | `f7bad69cd2573bf01ca65b1916d28e9c9239bb238112867a67456754fbcfe859` |
| `T5\cl81_dev_v1\evidence\test_r14_rule.out.json` | `783216fa5425cd8e9d55ab779cde1b58b75bbbd5a4fc9892569a2148ee461615` |
| `T5\cl81_dev_v1\DEV_V1_P1_DRAFT.md` | `ed8e499b4df6d9f98d47ff6ad3bbf43eeb5cbeda8d0eb492370ddbe48e84d215` |
| `T5\cl82_dev_v1_evidence\CL82_REPORT.md` | `3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656` |
| `T5\cl82_dev_v1_evidence\R1_NATIVE_LOG_EVIDENCE.json` | `6511b82c86f9979d85b3ba026f544769316d41d7b27088210fdfb4ff57d63f2d` |
| `T5\cl82_dev_v1_evidence\R2_ELIGIBILITY_2915.csv` | `bcc3950b9e13670b368f5ade3b062855e365ab834e449084883cace53b57c2e0` |
| `T5\cl82_dev_v1_evidence\evidence\R1\attempt_01\native.log.server_copy` | `8c622822d41d997b367de68e3a30ab25949d60b0ded3780d5852423ba517d14d` |
| `T5\cl75_driver_v4\SERIAL_RUN_REPORT_v4.md` | `f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c` |
| `T5\cl75_driver_v4\serial_driver.py` | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` |
| `base_dataset_provenance.py`（3 份本地副本） | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` |
| `NL\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` |
| 协议 V1.2 | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` |

`test_r14_r2_proof.py` 前后比对证明所用 28 个文件及读取配置的 SHA，结果不变；变体只写在系统临时目录，测试结束即删除。

各目录中没有本任务产生的 `__pycache__`。`T5\cl61_h5_contract\stage0\code\__pycache__\d_parent.cpython-39.pyc` 的日期是 2026-10-28，早于本任务；证明工具只用 AST 解析该目录，不导入。

## 3. 测试结果

| 测试 | 结果 |
|---|---|
| 旧 R14 原样重跑（`cl81_dev_v1\tests\test_r14_rule.py`，不改文件） | PASS 28/28；输出与 `cl81_dev_v1\evidence\test_r14_rule.out.json` 逐字节相同（`783216fa…`） |
| `test_r14_r2_proof.py` | PASS 13/13 |
| `test_r14_rule_r2.py` | PASS，见下 |

**`test_r14_r2_proof.py`**
- 真实绑定副本：两项证明都是 CLOSED。
- 12 个变体（临时副本）各只打开针对的环：
  - T1：第二打印点；
  - T2：分支改为 `in`；
  - T1+T2：打印移到有效性分支；
  - T3：`selected_type` 被重赋值；
  - T4：读取配置集合不同、`CONFIG` 被改写；
  - C1：第二次 `process_data_chunk` 调用、进程池；
  - C3：stderr 未进日志；
  - T6/C4：守卫移除、读取放进吞异常的 `try`；
  - T0：绑定文件字节不同。
- 第二打印点同时打开 T2，因为 T2 核的是 T1 给出的唯一打印点。

**`test_r14_rule_r2.py`**
- 第 1 部分：28 个旧输入在 R14-r2 下与旧预期逐例相同（28/28）。
  - **附言第 2 条要求列出的变更：0 例。**
  - 原因：28 个输入都不含 not-selected 行，重跑时不传证明，输入与 R14 相同。
  - 逐例表见 `R14_R2.md` §5。
- 第 2 部分：33/33 符合预期。
  - 正例 6 个 MAPPED：零条、一条、13 条、紧接进度行、逐行同上下文、逐行证据为"不在集合"。
  - 反例 27 个全部不映射。
  - 朴素实现（删去含 "not selected" 的行后按 R14 判）会把其中 14 个反例判成 MAPPED。
- 第 3 部分：8 项结构检查全部通过。
  - 源码不含 scene_id；
  - R14 文件不变；
  - 13 个条件都有结果；
  - 无类型值字段；
  - 保留"无 worker 标识"。

## 4. 14 项映射记录汇总（`R14_R2_MAPPING_14.json`）

**三态计数**

| 结果 | 计数 |
|---|---|
| MAPPED | **14** |
| NOT_MAPPED | 0 |
| UNVERIFIED | 0 |

**输入**（全部先核 SHA）

| 输入 | SHA / 说明 |
|---|---|
| R1 JSON | `6511b82c…` |
| 本地日志副本 | `8c622822…`，等于 R1 JSON 的 `log.sha256` |
| 回执 | `49df3b1b…` |
| R1 实读记录数 CSV | `cdbcbcfe…` |
| 证明 | `c35feff4…` |
| 锚点索引 | 20（B L320 加 E L41） |

**交叉核对全部通过**
- 规则得到的每项原文行等于 R1 JSON `exception_14[*].lines`；
- export_name 与回执一致；
- 记录数与 R1 JSON `h5_identity_check` 一致。

**逐项情况**

| 条件 / 用法 | 结果 |
|---|---|
| (i) | 14 项均恰一对 no-center → NoneType，相邻，t = 20，在后行之前 |
| (iii) | 14 项均为 0 记录 |
| obj_idx 行 | 0 |
| (ii) 中的允许行 | 11 项共 51 行（每项 6、1、7、7、5、13、3、2、2、2、3），都在紧接 no-center 的连续段内 |
| 只用到 B | 3 项（`1b46a5cf797151ba`、`84f9f00e2e725006`、`18352e35e4ec5a1f`），无提示行 |

**顺序证据**（规则在全文上计算）
- 进度行 11 条，严格递增，分母只有 2915；
- 被引用场景 2,414 个，引用段 2,414 段，再次引用 0 次。

**敏感性**（不是判定，同一次运行中重算）

| 情形 | 结果 |
|---|---|
| 不接受类型证明 | MAPPED 3 / UNVERIFIED 11 |
| 不接受上下文代码证明 | UNVERIFIED 14 |

每项记录列出所依赖的限制：类型条件依赖 L1–L5，上下文依赖 L1、L3。

**性质**：规则修订的应用结果；裁定依据"待裁定"。不是 FILTER_CONFIRMED，不是缺失接受，不启动确认外壳。旧 R14 判定（UNVERIFIED 14）不变，也未被替换。

## 5. 勘误与登记

| 文件 | SHA-256 | 要点 |
|---|---|---|
| `T5\cl75_driver_v4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` | `ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016` | 见下 |
| `OUT\ERRATUM_CL82_REPORT_r1.md` | `2318db0c84afa0a5d7bc3ff7254467c37802dbf170fbbef2902442ae29493b4a` | 见下 |
| `OUT\ELIGIBILITY_DISCREPANCY_REGISTER.md` | `4a5b1a12c71f90eab28a162c3377014f6d682b1f83860847d1a7c73a755fbc63` | 见下 |
| `OUT\SCORING_FRAMES_ASSERTION_2915.json` | `1b26eb22d27c14283291c5e8e75aa41398ae5537664589434d0ef0f01a0ddc5f` | 见下 |

**P2 勘误**
- 勘误正文按用户裁定。
- 绑定的完整 SHA：原报告 `f283ea1c…`、native.log `8c622822…`、R1 证据 `6511b82c…`、驱动 `567968a6…`。
- 执行方复算：
  - 第 467 / 468 行模式命中 0 / 0；
  - 699 个场景、14,689 行，全部是 `object type … not selected`；
  - 逐场景计数与 CL82 R1 JSON 相同。

**P4 勘误附记**
- 进程分类：改写为"纠正账本守护进程误分类，改用明确例外名单"，并用表格说明两条规则互不包含。
- Unpickler：逐一列出新增的 8 个内建类型（int、float、str、bool、bytes、list、dict、tuple），其中实际出现过的只有 int；写明这不构成今后放宽名单的授权。
- 限制：PREFLIGHT 第 1 次和 R2 第 1 次实际送出的脚本（`f666f7a9…`、`25eb3ba5…`）没有在本地保留，相应结论按 CL82 报告原文、阶段 B 脚本与 stdout 记录写出。

**资格判据差异登记**
- 协议 V1.2 第 51 行要求 30 帧全部有效；`eligibility_v1_0_1.py` 第 240 行只要求任一帧有效。两者一般不等价。
- 本批两者结果完全相同（差异行 0），T、R 与 783 不受影响。
- 标为"冻结评分规则前须消除，待裁定"。

**30 帧断言**
- 归属：委托方已报告本地核验结果（附 B）；执行方独立复算。
- 输入先核 SHA `bcc3950b…`。逐行检查：掩码长度 81、字符只有 0/1、布尔值严格解析，以及另外三项一致性。
- 结果：
  - 2,915/2,915 的帧 21–50 全部有效；81 帧全部有效 2,915；
  - 与 `T_in` 差异 0；问题行 0；
  - 附 B 报告的 9 项数值与复算结果完全相同。
- 脚本 SHA：`414fa420…`。

## 6. 未决项（逐条待裁定，本任务不裁定）

1. **是否采用 R14-r2。** 若采用，还须裁定是否接受证明路径的登记限制：
   - L1：服务器已安装包未重读；
   - L2：`unitraj_root` 中未绑定模块的服务器副本没有计算 SHA。
   - 不接受时，11 项转为 UNVERIFIED（§4 敏感性）。
2. **B 部分的上下文证据组合**（代码结构 + 全文顺序）**是否被接受为 R14 (i)/(v) 的证据形式。** 这是 CL81 待裁定 #2 的落实方式；不接受时 14 项全部为 UNVERIFIED。
3. **14 项 MAPPED 之后的步骤。** 映射只解除"禁止启动确认外壳"。外壳的部署 / 运行、对 783 项的过滤确认、缺失接受都须另批；本任务没有做。
4. **资格判据差异 D1**：以协议第 51 行还是函数第 240 行为准（见登记文件）。
5. **CL82 R2 结果能否作为登记 T 的来源**（CL81 待裁定 #7），以及 T 的范围（#8）：本任务不涉及，状态不变。
6. **P4 附记的存放位置**：本次放在 `OUT`，没有放在 CL82 已交付目录。是否另在原目录放置副本，待定。
7. **A5、dev-v1 残留验收**（CLOSED_RESIDUAL `9e73a61c…`）：未做。

## 7. 停止点

本报告交付后停止。

本任务未做的事（各自须另批）：
- 确认外壳的部署与运行；
- dev 残留验收；
- A5 补写；
- 任何服务器读取或写入；
- 过滤缺失接受；
- C-2 续跑。
