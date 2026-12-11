# CL v0.98 T8 本地开发：报告

状态：**可审查的本地候选。** 这部分工作没有连接服务器，没有等卡、部署或运行。启动和状态读取都未批准。**启动的 stdin 还不存在。** 交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md`（7e6b8e75…）、`RULINGS_2026-11-02_1034_dual_dev_approval.md`（0b90fcd5…）第③项、`PROMPT_CL_v0_98_T8_local_v1_DRAFT.md`（b16aca83…）、`RULINGS_2026-11-02_0940_v0_revision.md`（3dc61337…）。优先级：10:34 原文 > 提示。提示写的 “rev10”按附言不预设，这里没有 rev10。

## 0. 修订 r2：冻结后的最终根表和启动 stdin

依据：训练数据身份冻结记录 `plan_2026-10-31_first_training\freeze_candidate\TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md`（2026-11-02 16:36 签署）。开工前核对：冻结记录 ea217f1d…、候选 JSON 8669193a…、结果登记 246d26cd…、依据表 f2fbfd9d…，四项完整 SHA 全部相符。旧交付 `tpack_t8r1\` 原样保留。本次只做本地工作，没有连接服务器。

| 交付 | 值 |
|---|---|
| 最终根表 | `T8_ROOTS_FINAL.json`，`8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67` |
| 逐项核对 | `VERIFY_T8_ROOTS_FINAL.json`，`fa16a289c49aa4001890f5d6c70489e2402b2753500e724e1aeb6bba20c080e2`：**340 项，0 项不一致** |
| T8 启动 stdin | `6d5cc27806c8e3ab8ce0b646131a9306164101f74187a88979d6315010e4eeed`（行 `批准 CL v0.98：T8 等卡脱离执行`） |
| T8 状态读取 stdin | `ab843e4ac98f5f4cfa8e9c47cdf1aabc044b24dadd90fa465c8f10e8b7b6f636`（未变） |
| 执行申请 | `T8_EXECUTION_REQUEST_DRAFT.md`（r2） |
| 差异 | `DIFF_t8r1_to_t8r2.diff` |

**生成命令：** `build_t8_roots.py --csha <CSHA_STATUS_JUDGEMENT.json，c59d2bd4…> --csha-results <results.jsonl，459ad071…> --freeze <冻结记录> --basis-table <tpack_t8r1\T8_ROOTS_PENDING.json>`。你点名了 `--freeze` 和 `--csha-results`；生成器还要求整组判定文件（`--csha`，用来确认 `group_passed`），用的是同一次读取的判定。`--basis-table` 是这次新加的，原因见下。

### 改了什么

- **验收依据只从冻结绑定的依据表取：** 新增 `--basis-table`。每根的路径、SHA、类别取自该表，同时必须等于本地记录推出的值，不等就拒绝生成。表里的 `status`、`pending_per_batch` 和空字段都不带入；根表状态是 `FINAL`。
- **根表绑定冻结记录：** `run_t8.py` 钉住冻结记录的路径和 SHA（ea217f1d…）；根表写别的冻结记录就做不出 stdin。根表还记了依据表、CSHA 判定和结果文件的路径与 SHA。路径都相对 task-5 根。
- **根表每根多记 S、A、类 I，** 供核对；入口仍只读 `h_count`。
- **新增 `verify_t8_roots_final.py`：** 和生成器分开的核对代码。签署原文指出生成器的 `--freeze` 只绑路径和 SHA、不验证签署内容，所以“生成器运行成功”不当作冻结证明，以这个核对为准。
- **没有动：** `job_t8.py`、`remote_t8_start.py`、`t8_readback.py`、模板、入口 rev9，字节都没变。

### 核对结果（全部相符，没有任何自动选值）

| 核对项 | 项数 | 不一致 |
|---|---|---|
| bound freeze plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md | 1 | 0 |
| bound candidate plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_CANDIDATE_v1.json | 1 | 0 |
| bound registration plan_2026-10-31_first_training/freeze_candidate/LOCAL_RESULT_REGISTRATION_CSHA_v1.json | 1 | 0 |
| bound basis_table cl98_server_test_d0_tools/tpack_t8r1/T8_ROOTS_PENDING.json | 1 | 0 |
| bound results cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl | 1 | 0 |
| table status FINAL, no pending carried | 1 | 0 |
| freeze record named: path | 1 | 0 |
| freeze record named: SHA ea217f1d... | 1 | 0 |
| basis table named | 1 | 0 |
| CSHA results named | 1 | 0 |
| 20 roots in both, same order | 1 | 0 |
| root | 20 | 0 |
| token | 20 | 0 |
| S | 20 | 0 |
| A | 20 | 0 |
| H = S | 20 | 0 |
| class I | 20 | 0 |
| 0.h5 SHA = candidate | 20 | 0 |
| provenance.jsonl SHA = candidate | 20 | 0 |
| file_list.pkl SHA = candidate | 20 | 0 |
| file_list.pkl SHA = CSHA result | 20 | 0 |
| file_list.pkl SHA = registration | 20 | 0 |
| basis = basis table | 20 | 0 |
| basis kind as the freeze section 1 says | 20 | 0 |
| 0.h5 SHA = CSHA result | 16 | 0 |
| 0.h5 SHA = registration | 16 | 0 |
| provenance.jsonl SHA = CSHA result | 16 | 0 |
| provenance.jsonl SHA = registration | 16 | 0 |
| registration covers the 52 current reads | 1 | 0 |
| N = 705,832 = candidate N | 1 | 0 |
| A total = 705,826 | 1 | 0 |
| class I total = 6 | 1 | 0 |
| steps and tail are the arithmetic of N | 1 | 0 |

**说明：** 每根 0.h5、provenance、`file_list.pkl` 的 SHA 都与候选 JSON 比；其中当前读取的 52 个值还分别与 CSHA 结果文件和结果登记比。四批既有的 0.h5、provenance 值只与候选比（候选标明来自本地台账）。0007、0008 的 `file_list.pkl` 与早先读数相同（报告 CSHA read_01 已列）。

### 最终根表

| 批 | 根 | S | A | 类 I | 0.h5 | provenance | file_list | 验收依据 |
|---|---|---|---|---|---|---|---|---|
| 0001 | 0001-autobot-full | 15,772 | 15,772 | 0 | `0f6540fe243d…` | `7d70c5130e75…` | `29deab0ecae6…` | PASS 验收记录 `2a3c203d…` |
| 0002 | 0002-autobot-full | 37,292 | 37,291 | 1 | `38ed09cc00e7…` | `b4a8b70dd3a9…` | `330bfde26dee…` | 批次回执 `c00634d7…` |
| 0003 | 0003-autobot-full-r2 | 37,194 | 37,193 | 1 | `60718cd2d574…` | `98d8165bb364…` | `76bf0bea0156…` | 批次回执 `1e9216e1…` |
| 0004 | 0004-autobot-full | 33,900 | 33,900 | 0 | `19e8ae355554…` | `f8380d9a51be…` | `74c39920fbc1…` | 批次回执 `6d53a703…` |
| 0005 | 0005-autobot-full | 34,287 | 34,286 | 1 | `12e6bf9a6784…` | `d4a1f8d335e6…` | `0177b7dccd12…` | 批次回执 `1a7f7686…` |
| 0006 | 0006-autobot-full-r2 | 41,600 | 41,600 | 0 | `6949ea9a724f…` | `f385d5e23c34…` | `3c817b6f746e…` | 补充台账已提交回执 `a4e760c5…` |
| 0007 | 0007-autobot-full | 38,063 | 38,063 | 0 | `5d446292ce0b…` | `381b8502285e…` | `49e20b586daa…` | 补充台账已提交回执 `2cf74cfa…` |
| 0008 | 0008-autobot-full | 33,590 | 33,589 | 1 | `1ed3a7641578…` | `d56943a1a20d…` | `8fd43d5523e9…` | PASS 验收记录 `e85e1ae1…` |
| 0009 | 0009-autobot-full | 35,485 | 35,485 | 0 | `2dcb76cd108c…` | `c4a26d476234…` | `6e573e21e984…` | 批次回执 `d0693641…` |
| 0010 | 0010-autobot-full | 35,179 | 35,179 | 0 | `1a20998144a0…` | `11f29abbc11b…` | `30ea4b5258cf…` | 批次回执 `acf035d7…` |
| 0011 | 0011-autobot-full | 34,902 | 34,902 | 0 | `9355374a45d4…` | `8faa710fff67…` | `ddac7e43fb82…` | 批次回执 `c76028dd…` |
| 0012 | 0012-autobot-full | 35,005 | 35,005 | 0 | `a3a46426b2e6…` | `9bf50cb73e18…` | `33e36b57facf…` | 批次回执 `2635996c…` |
| 0013 | 0013-autobot-full | 33,947 | 33,946 | 1 | `fec0a79cb911…` | `fd2d78b55b6b…` | `c36c94281245…` | 批次回执 `f64ef8ea…` |
| 0014 | 0014-autobot-full | 35,426 | 35,426 | 0 | `45c39bd1c8f0…` | `62b134639b72…` | `0e615704cd1c…` | 批次回执 `970a1190…` |
| 0015 | 0015-autobot-full | 43,764 | 43,764 | 0 | `d38b6bbf30b4…` | `41d370a166be…` | `b9485ff81d82…` | 批次回执 `c5ee5ee1…` |
| 0016 | 0016-autobot-full | 31,464 | 31,464 | 0 | `2a1ab746d405…` | `e46b992eb2f3…` | `3e9a3d41df87…` | 批次回执 `c3490a6a…` |
| 0017 | 0017-autobot-full | 42,567 | 42,567 | 0 | `28bcd6ca6453…` | `eed6476bc981…` | `e2b60303b9d5…` | 批次回执 `122842c4…` |
| 0018 | 0018-autobot-full | 37,754 | 37,754 | 0 | `94e1e48cf90c…` | `9143e8153023…` | `cd1b1f96b6b2…` | 批次回执 `06f9b62a…` |
| 0019 | 0019-autobot-full | 37,185 | 37,184 | 1 | `fbc77d8e5537…` | `5a3761b844ee…` | `c73c499aef53…` | 批次回执 `15e76a2a…` |
| 0020 | 0020-autobot-full | 31,456 | 31,456 | 0 | `7d5f4be27154…` | `79bb1eb1b328…` | `9f6414405cb9…` | 批次回执 `f0a44036…` |

合计 N＝705,832，A＝705,826，类 I＝6；预期 5,515 步、尾批 40 是**算术预期**，要等 T8 实际验证。

### 证据限制（照冻结记录原样保留）

- 0002–0005 的部分依据来自轮询原件记录的 PASS、COMMITTED 和回执绑定，不写成已独立检查回执全文。
- 0008 的历史 `file_list` 只有报告来源，不写成独立历史验证。

### 测试（r2）

| 范围 | 结果 |
|---|---|
| 根表测试 | 19 项通过（`test_results\build_roots.txt`） |
| 根表生成器变异 | 11 条全部拦住，对照组干净（`test_results\mutation_build_roots.json`） |
| 核对脚本的反例 | 22 种不一致各自被抓到，真实根表通过（`test_results\verify_final.txt`） |
| 远端夹具 | 365 项，0 失败 |
| 真实 rev9 入口 | 17 项通过 |
| 本地列示 | `run_t8.py` 退出码 5，13 项绑定相符，stdin 6d5cc278…；没有 SSH，没有 attempt 目录 |

**没有重跑：** 作业、启动、读回脚本的变异（字节没变，结果在 `tpack_t8\test_results\`）。

## 1. T8 启动还差什么

| 前置 | 状态 |
|---|---|
| ② CSHA 整组通过 | 完成（read_01，`group_passed`） |
| 本机结果登记 | 完成（`LOCAL_RESULT_REGISTRATION_CSHA_v1.json`） |
| 训练数据冻结签字 | 完成（16:36） |
| **T8 执行批准和现场确认** | **未批准**；申请第 0 节的待审项也未通过 |

## 2. rev9 能否表达 T8：能，入口字节不变

按附言③先查 rev9。**结论：一个 epoch、全量索引绑定、batch 128、checkpoint epoch 1，现有 segment 路径都能表达，没有具体阻点，所以没有 rev10。** `run_t8.py` 里按 SHA 把入口 12 个文件钉在 T7 跑过的字节上（来源：T7 配置里的 `entry_code_sha256`）。

| 要表达的 | rev9 依据 | 结果 |
|---|---|---|
| 不走 train 流程 | `entry_config.py` 第 521–522 行拒绝 server_test + train | 用 `--mode segment`，不受这条影响。全长限制没有放宽 |
| 段规格 | 第 96–107 行 `_check_segment`：`max_epochs` 正整数，索引文件 `{path, sha256}`，`compare_checkpoint_epochs` 在段内 | `1`、全量文件、`[1]` 都通过 |
| batch 128 | 第 504 行 `SEGMENT_GPU_BATCH_SIZES`，第 530 行 | 通过；256 仍被拒绝 |
| accumulate、缩放 | 第 532–535 行 | 1 和 false 通过；其他仍被拒绝 |
| formal | 第 519–520 行 | 仍被拒绝 |
| 20 个根 | 第 72–93 行 `_check_roots`；`entry_determinism.py` 第 123–136 行一个根一次 shuffle；`entry_samples.py` 第 103–134 行按根核成员 | 都是按多根写的，T7 只用过一个根 |
| 全量索引 | `train_entry.py` 第 551–559 行，第 666–668 行，第 323–328 行（`Subset`） | 接受 705,832 个整数。**入口不检查是否覆盖全部，** 所以 T8 由工具核（第 3 节） |
| 恰好一个 epoch | `train_entry.py` 第 772 行取 `segment.max_epochs`；配置里 `max_epochs` 仍是 100 | 符合 |
| checkpoint epoch 1 | `entry_checkpoint.py` 发布器每 epoch 保存 | 符合。**`compare_checkpoint_epochs` 入口只校验，不读，** 按裁定写 `[1]`，它不是开关 |
| F-only | `entry_config.py` 第 398–403 行 | 保持 pending，有测试 |

**必须变的只有配置值，不是入口：**

- **`budget_log_reserve_bytes` 要从 64 MiB 提到 320 MiB。** 全量的 `sample_manifest.jsonl` 约 143 MB，T7 的 64 MiB 会在第一次写入时停（`test_the_t7_reserve_stops_at_the_manifest`）。
- 预占从 1 GiB 提到 2 GiB。估算见 `CONFIG_GENERATION_RULE_T8.md` 第 3 节。

**模板的 4,096 说明（F10）：** 更新在 `RUN_CONFIG_TEMPLATE_T8.json`，与 rev9 模板只差这一句来源说明，有测试。**`entry_config.py` 第 261 行里同一句旧说明没改，** 因为改它就动了入口字节。入口只读字段值，不读说明，所以不影响运行。下次入口因别的原因升级时再改。

## 3. 工具

| 文件 | 内容 |
|---|---|
| `remote_t8_start.py` | 由 T7 的启动脚本派生。改动：20 个根的账本行和 `file_list.pkl`、跨根重复、`h5_path`、4 TB 底线、索引按规则生成并核 SHA |
| `job_t8.py` | 由 T7 的作业派生。去掉候选、选择、比对、恢复；加验收核对（曝光、映射、事件、谱系、预算）和三段计时；运行后读一次账本 |
| `t8_readback.py` | **新增。** CPU 步骤：用入口自己的 `recovery_state_problems` 回读恢复字段；从种子重放每个根的 shuffle，和记录的 numpy 状态、清单逐个比对。不恢复，不写文件 |
| `run_t8.py`、`run_t8_status.py` | 由 T7 的 runner 派生。状态读取的远端脚本就是 T7 那份，字节不变 |
| `build_t8_roots.py` | 从绑定记录生成 20 个根的表。缺值就留空，不填；最终表要 CSHA 的 `group_passed` 判定和结果、冻结记录、依据表，缺一项就不写 |
| `verify_t8_roots_final.py` | **r2 新增。** 与生成器分开的核对：根表对冻结记录、候选、结果登记、CSHA 结果和依据表逐项比 |

逐行差异：与 T7 的在 `tpack_t8\DIFF_t7r1_to_t8.diff`；r1 的在 `tpack_t8r1\DIFF_t8_to_t8r1.diff`；这次的在 `DIFF_t8r1_to_t8r2.diff`。

**现在的绑定状态（`T8_ROOTS_FINAL.json`）：** 20 个根，计数合计 705,832。

| 字段 | 已有 | 还缺 |
|---|---|---|
| 根路径、token、账本状态 | 20 | — |
| 验收依据（路径和 SHA，冻结记录第一节采纳） | 20 | — |
| `0.h5` 内容 SHA | 20（4 批既有值，16 批 CSHA 当前读取） | — |
| `file_list.pkl` SHA | 20（CSHA 当前读取；0007、0008 与早先读数相同） | — |
| 冻结记录 | ea217f1d…（已签署） | — |

## 4. 附言各项的落实

| 要求 | 怎么做的 | 测试 |
|---|---|---|
| 不为版本号改入口 | 第 2 节 | 12 个文件的 SHA 钉住 |
| 夹具只证机制 | 20 个合成根、每根 66 个样本（1,320 个，11 步，尾批 40），走真实入口；报告和申请都没有宣布真实结果 | `test_t8_entry.py` |
| 映射、5,515 步、尾批 40 用最终绑定材料核 | 启动时读真实 `file_list.pkl`；运行后按实际产出核；对不上就不是 `completed` | 约 40 种反例 |
| F-only pending | 配置规则不写；填了被拒绝 | 有 |
| 单完整 epoch，无双跑，无故意中断 | `RUNS` 只有一行，有测试 | 有 |
| 空闲卡和受干扰边界不变 | 只有 A；采样或运行后见他人就标记并停 | 变异“path B”被拦住 |
| ② 和冻结签字是前置，不阻塞开发 | 两项都已完成，最终表和 stdin 已生成；表必须指向签署的冻结记录 | 有 |
| 到限语义 | 停止等待，不杀进程；有测试看到进程还活着 | 有 |

## 5. 实际跑的测试

r2 的测试见第 0 节。下面是 r1 及以前的结果，r2 没有改变被测的作业、启动和读回脚本。

| 范围 | 结果 | 文件 |
|---|---|---|
| 变异：工具 | 82 条全部拦住，对照组干净。第一轮 4 条没拦住，补测试后拦住 | `tpack_t8\test_results\mutation.json`、`mutation_second.json` |
| 变异：读回和入口字段名（Windows，真实 numpy、torch） | 17 条全部拦住，对照组干净 | `tpack_t8\test_results\mutation_readback.json` |

**没有重跑：** rev9 的全部单元测试（入口字节没变，旧结果在 `tpack_t7\test_results\`）。

**测试抓到的真问题：**

- **结算判断写错了。** 我按 `settlement.state == 'COMMITTED'` 判，但账本的 commit 回答里没有 `state`，只有 `artifact_id`、`committed_bytes`、`path`、`token`。替身入口是我写的，它不会暴露这一点；**真实入口的测试抓到了。** 要是没抓到，T8 跑完整个 epoch 后会被误判 `stopped_step`。这正是 T7 r4w 同类的问题，所以 T8 也让作业的读取函数跑在真实入口的输出上。
- **第一轮变异的 4 条缺口：** exposure 行本身的字段没有反例；读回有问题但退出 0 没有反例；账本在启动和预占之间变化没有反例；作业是否独立会话只测了运行进程。都已补。
- **夹具的竞态：** 上一个夹具的替身账本线程可能接到下一个夹具的 socket，偶发。是测试问题，已修，② 的夹具同样修了。

## 6. 本地列示

| 工具 | 结果 |
|---|---|
| `run_t8.py` | stdin `6d5cc27806c8e3ab8ce0b646131a9306164101f74187a88979d6315010e4eeed`，退出码 5，13 项绑定相符，见 `test_results\listing_start.txt` |

没有 SSH，没有 attempt 目录。工具只在 `evidence\local_scan\` 写了一份本机扫描记录。

## 7. 没有证明的

- **全量索引和采纳清单的映射、真实加载后的 5,515 步、尾批 40：都没有验证。** 705,832 是冻结值，5,515 和 40 是它的算术预期。
- **19 个根的 `file_list.pkl` 从未在服务器上这样读过：** 键形式我在本地记录里见过 0001、0006、0009 的样子，其他是按同一规则推的。不符就不启动，不会误跑，但会用掉这次启动。
- **真实 Lightning 和 GPU 上的跨根运行没有跑过。** 读回步骤也没有在服务器上跑过。`perf_counter` 与作业时钟对齐是按 Linux 行为推的，对不上就不出计时数字。
- **耗时：** 没有估计。8 小时只是等待上限。
- **主机内存：** 没有估算依据。

SHA：`FINAL_SHA_T8.txt`。清单：`DELIVERY_MANIFEST_T8.sha256`。
