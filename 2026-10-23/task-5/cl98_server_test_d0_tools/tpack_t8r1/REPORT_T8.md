# CL v0.98 T8 本地开发：报告

状态：**可审查的本地候选。** 这部分工作没有连接服务器，没有等卡、部署或运行。启动和状态读取都未批准。**启动的 stdin 还不存在。** 交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_CSHA_T8_local.md`（7e6b8e75…）、`RULINGS_2026-11-02_1034_dual_dev_approval.md`（0b90fcd5…）第③项、`PROMPT_CL_v0_98_T8_local_v1_DRAFT.md`（b16aca83…）、`RULINGS_2026-11-02_0940_v0_revision.md`（3dc61337…）。优先级：10:34 原文 > 提示。提示写的 “rev10”按附言不预设，这里没有 rev10。

## 0. 修订 r1

依据：`APPROVAL_NOTE_CL_v0_98_CSHA_r1_file_list.md`，你选了方案 A。旧交付 `tpack_t8\` 原样保留。

- **`file_list.pkl` 的 SHA 现在来自 CSHA 的结果：** `build_t8_roots.py` 去掉 `--file-lists`，从同一份结果文件取 20 个值。
- **有早先读数的要对得上：** 0007（49e20b58…）和 0008（8fd43d55…）。对不上就不生成最终表，两边都留着，不自动选。我之前说“只有 0007”不全。
- **没有动：** `job_t8.py`、`remote_t8_start.py`、`t8_readback.py`、模板，字节都没变；入口 rev9 没变；状态读取 stdin 没变。

## 1. T8 启动还差什么

| 前置 | 状态 |
|---|---|
| ② CSHA 整组通过，给出 16 批内容 SHA 和 20 个 `file_list.pkl` SHA | 工具已备（`tpack_cshar1`），未批准 |
| 本机结果登记 | 待批准 |
| 训练数据冻结签字 | 未做 |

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
| `build_t8_roots.py` | 从绑定记录生成 20 个根的表。缺值就留空，不填；最终表要 CSHA 的 `group_passed`、`file_list` SHA 和冻结记录，缺一项就不写 |

逐行差异：与 T7 的在 `tpack_t8\DIFF_t7r1_to_t8.diff`，这次修订的在 `DIFF_t8_to_t8r1.diff`。

**现在的绑定状态（`T8_ROOTS_PENDING.json`）：** 20 个根，计数合计 705,832。

| 字段 | 已有 | 还缺 |
|---|---|---|
| 根路径、token、账本状态 | 20 | — |
| 验收依据（路径和 SHA，**我提的，见申请第 8 节**） | 20 | — |
| `0.h5` 内容 SHA | 4（0001、0006、0007、0008） | 16，等 ② |
| `file_list.pkl` SHA | 2（0007、0008，早先读数，② 要再读一遍核对） | 18，等 ② |
| 冻结记录 | — | 等签字 |

## 4. 附言各项的落实

| 要求 | 怎么做的 | 测试 |
|---|---|---|
| 不为版本号改入口 | 第 2 节 | 12 个文件的 SHA 钉住 |
| 夹具只证机制 | 20 个合成根、每根 66 个样本（1,320 个，11 步，尾批 40），走真实入口；报告和申请都没有宣布真实结果 | `test_t8_entry.py` |
| 映射、5,515 步、尾批 40 用最终绑定材料核 | 启动时读真实 `file_list.pkl`；运行后按实际产出核；对不上就不是 `completed` | 约 40 种反例 |
| F-only pending | 配置规则不写；填了被拒绝 | 有 |
| 单完整 epoch，无双跑，无故意中断 | `RUNS` 只有一行，有测试 | 有 |
| 空闲卡和受干扰边界不变 | 只有 A；采样或运行后见他人就标记并停 | 变异“path B”被拦住 |
| ② 和冻结签字是前置，不阻塞开发 | 没有最终表就做不出 stdin，退出码 3 | 有 |
| 到限语义 | 停止等待，不杀进程；有测试看到进程还活着 | 有 |

## 5. 实际跑的测试

**全部在最终脚本上。**

| 范围 | 结果 | 文件 |
|---|---|---|
| 真实 rev9 入口，替身模型和 Lightning，真实账本语义（走本机回环），作业的真实读取函数和真实读回步骤 | 17 项通过 | `test_results\t8_entry.txt` |
| 远端夹具（WSL 私有 tmpfs；真实的启动、作业、状态脚本，替身入口） | 365 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 根表 | 17 项通过；变异 9 条全部拦住（第一轮 1 条没拦住，补测试后拦住） | `test_results\build_roots.txt`、`mutation_build_roots.json` |
| 变异：工具（**r1 没有重跑，** 被变异的脚本字节没变） | 82 条全部拦住，对照组干净。第一轮 4 条没拦住，补测试后拦住 | `tpack_t8\test_results\mutation.json`、`mutation_second.json` |
| 变异：读回和入口字段名（**r1 没有重跑，** 理由同上） | 17 条全部拦住，对照组干净 | `tpack_t8\test_results\mutation_readback.json` |

**没有重跑：** rev9 的全部单元测试（入口字节没变，旧结果在 `tpack_t7\test_results\`）。

**测试抓到的真问题：**

- **结算判断写错了。** 我按 `settlement.state == 'COMMITTED'` 判，但账本的 commit 回答里没有 `state`，只有 `artifact_id`、`committed_bytes`、`path`、`token`。替身入口是我写的，它不会暴露这一点；**真实入口的测试抓到了。** 要是没抓到，T8 跑完整个 epoch 后会被误判 `stopped_step`。这正是 T7 r4w 同类的问题，所以 T8 也让作业的读取函数跑在真实入口的输出上。
- **第一轮变异的 4 条缺口：** exposure 行本身的字段没有反例；读回有问题但退出 0 没有反例；账本在启动和预占之间变化没有反例；作业是否独立会话只测了运行进程。都已补。
- **夹具的竞态：** 上一个夹具的替身账本线程可能接到下一个夹具的 socket，偶发。是测试问题，已修，② 的夹具同样修了。

## 6. 本地列示

| 工具 | 结果 |
|---|---|
| `run_t8.py` | **退出码 3：** `T8_ROOTS_FINAL.json does not exist yet`。这是预期的，见 `test_results\listing_start.txt` |
| `run_t8_status.py` | stdin `ab843e4ac98f5f4cfa8e9c47cdf1aabc044b24dadd90fa465c8f10e8b7b6f636`，退出码 5，2 项绑定相符 |

没有 SSH，没有 attempt 目录。

## 7. 没有证明的

- **全量索引和采纳清单的映射、真实加载后的 5,515 步、尾批 40：都没有验证。** 705,832 仍是待冻结登记值。
- **19 个根的 `file_list.pkl` 从未在服务器上这样读过：** 键形式我在本地记录里见过 0001、0006、0009 的样子，其他是按同一规则推的。不符就不启动，不会误跑，但会用掉这次启动。
- **真实 Lightning 和 GPU 上的跨根运行没有跑过。** 读回步骤也没有在服务器上跑过。`perf_counter` 与作业时钟对齐是按 Linux 行为推的，对不上就不出计时数字。
- **耗时：** 没有估计。8 小时只是等待上限。
- **主机内存：** 没有估算依据。

SHA：`FINAL_SHA_T8.txt`。清单：`DELIVERY_MANIFEST_T8.sha256`。
