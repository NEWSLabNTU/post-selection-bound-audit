# CL v0.81 r2 报告：阶段 C 收尾后的本地准备

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有连实验室服务器，没有任何 SSH，没有用 GPU，没有启动云端任务；
- 没有对 14 项做任何放行；
- 没有部署任何东西。

本报告交付后停止。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`V4` = `T5\cl75_driver_v4`，`NL` = `D:\Codex\NewsLab RTX5090\数据集`。

## 0. 提示核对

| 项 | 值 |
|---|---|
| 提示 `T5\cl81_local_prep\PROMPT_CL_v0_81_local_preparation.md` | SHA-256 `c1daf8f694c780b93b584119c3505e40763a2d8ac35e36ce36ef9a845e54c45b`，10,154 B：**与派发消息一致**；执行的是 r2，不是旧版 a7214074… |
| 提示依据，本地实算 | 全部与提示所引前缀一致，逐项如下 |

| 文件 | SHA-256 |
|---|---|
| `V4\SERIAL_RUN_REPORT_v4.md` | `f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c` |
| `V4\HANDOFF.json` | `9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322` |
| `V4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json` | `49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6` |
| `V4\stage_c\evidence\receipt_reads\progress.jsonl.server` | `074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0` |
| `V4\stage_b\evidence\PAYLOAD_MANIFEST.json` | `2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f` |
| `V4\stage_b\SERIAL_CONFIG_v4_BOUND.json` = `V4\stage_b3\evidence\files\serial_config_v4.json` | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |
| `T5\cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md` | `c045bb80d7750cf3296aecc10622430d1214962c43421e13c736e1792b4abf86` |
| `T5\cl76_supplement_6_7\STAGE_A_REPORT.md` | `3977a22a04db44b55e969fe92dbdeb0eda0829de7f4c8415676f02fe5ae963a6` |
| 修订 v0.74 | `b1022060…`：只经配置的 `approved_contract_sha256` 与 `v4_rules` 引用，未读改 |

## 1. 未改动核对

- 开工时对 `V4\`（含 `stage_b`、`stage_b2`、`stage_b3`、`stage_c`）与 `T5\cl76_supplement_6_7\` 的 173 个文件做了 SHA 基线。
- 收尾复核：173 个文件逐字节相同，没有新增或缺失。两处都没有生成 `__pycache__`：导入这些目录代码的测试一律用 `python -B`。
- 新工作只写入 `cl81_dev_v1\`、`cl81_c2_resume\`、`cl81_b0_supplement\`、`cl81_local_prep\`。
- WSL 演练只写 `/var/tmp/cl75_b3`、`/var/tmp/cl76_landlock`、`/var/tmp/cl81_b0_refs`，用后均删除。

---

## 2. 文件清单与 SHA

### P1 + P4：`T5\cl81_dev_v1\`

| 文件 | SHA-256 |
|---|---|
| `DEV_V1_P1_DRAFT.md`（P1 (a)–(g) 说明） | `ed8e499b4df6d9f98d47ff6ad3bbf43eeb5cbeda8d0eb492370ddbe48e84d215` |
| `SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md`（P4） | `28f05207c71fdbb3b75de5463424d6ea22d17ee2ac421cf53120477cbfc0ed79` |
| `tools\r14_rule.py` | `48b7227efd9a8781bf5ca1a73ebb44ef1266deabd906e3068508a2d8395a0dca` |
| `tools\r14_dryrun_14.py` | `552bf737ff670253f868a006a5e8eee7f1c5ab3c148591978069ca5c313b862a` |
| `tools\handoff_binding.py` | `a2d2dac008af279ed8a44994a41ac6a5b0b4fc734fdebea4df9449fdb5a125f4` |
| `tools\identity_join_783.py` | `06156547cdad7b5ee73552a69e41257e309f6140bbcbeeb5b79563d163762b5c` |
| `tools\dev_confirm_standalone_draft.py` | `8d8eecf10c26ac9ad21c311ec45d759f0ee0c795d274baf2e63f3dafca74bb2d` |
| `tests\test_callchain_binding.py` | `5c1a5751a61cd329cfd1a8cb9cf489a10a5e35286867be19e562741a7606cd07` |
| `tests\test_r14_rule.py` | `088dc3c21889d0e496350205ed8736d94e4a9e663eaa220d6c63af838becf3d3` |
| `tests\test_handoff_binding.py` | `ae0badfeafed88563db4a2aee9bc3c32181741b573db0f54a9128ad8f1b5a784` |
| `tests\test_dev_confirm_standalone.py` | `114dec1ea6465e7e17c0455da9fba67444dd0dc7a47f1e18b403eb2b6e29bb97` |
| `evidence\test_callchain_binding.out.json` | `a1203fea03afded322bcce2dda494d3a878d6f9227fe91f2b8ed751513c19602` |
| `evidence\test_r14_rule.out.json` | `783216fa5425cd8e9d55ab779cde1b58b75bbbd5a4fc9892569a2148ee461615` |
| `evidence\test_handoff_binding.out.json` | `782eb6c7b68e0c019bf134d9b256cd29585def70f1817d3224f30e2bb03635a2` |
| `evidence\test_dev_confirm_standalone.out.json` | `5d20047fd93825af7ac4888b19d2911210cd801e77522cff0b695f31debc43f3` |
| `evidence\R14_DRYRUN_14_DRAFT.json` | `f7bad69cd2573bf01ca65b1916d28e9c9239bb238112867a67456754fbcfe859` |
| `evidence\IDENTITY_JOIN_783_DRAFT.csv`（783 行逐项表） | `617d1d2c1aa0e447c57e470acd3aff1972f0b62616a2a38293dbbf670690120f` |
| `evidence\IDENTITY_JOIN_783_DRAFT.json` | `e8107cb1f96e2cca388ced8b8de20c3b0725ced26b183a3ce67fdce1b164f82e` |

上表中 4 个测试的 `*.stderr.txt` 均为空（`e3b0c442…`）。

### P2：`T5\cl81_c2_resume\`

| 文件 | SHA-256 |
|---|---|
| `C2_LAUNCH_NOTES_DRAFT.md` | `4e2357fefca95078a1912b1daab8658ba526b05b03e7deb688d55a2347c4d9b5` |
| `SERIAL_CONFIG_C2_DRAFT.json`（**C-2 配置**） | `3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02` |
| `CONFIG_DIFF_C2.json`（逐键对照） | `d44c8aef71f53652b046a5bef8300ba619838f539a03259e623d5b70c27b3f90` |
| `build_c2_config.py` | `c336af2a9a6a6ab2e04a4c7ee88ce221adc4548525481f44cc9decd194f6a1f1` |
| `remote_decide_c2_draft.py`（C-2 预检判据草案，未发往服务器） | `6362fff98d95baa3741484971b643b9ff866c518b1f004760b9a149a7cbe3d01` |
| `tests\test_c2_local.py` | `5b9fd76fbca1e44412f2cf5683e1e93aca6e489113f07f4b3aee14caf4ab8c4f` |
| `tests\rehearse_c2_wsl.py` | `3d646cf5d7440a94761e2de9510aee3c46931fab9e8e025a44ef12c4e4c18fd1` |
| `evidence\test_c2_local.out.json` | `169f73f68ae260b7d4b44a54235b6191e3cb721f7a10111555d8598f98ca196a` |
| `evidence\rehearse_c2_wsl.out.json` | `d419456fb3c27e2daf8bf0b94c4dd701c2dd96bb50e6b24df71fe40337fc4a02` |
| `evidence\regression_cl75_test_decide_c.out.json` | `7e99a5230a873dabdb5436e2147c022f5e1b524d037fc1db7a7b8915ca55f56a` |

上表中 3 个测试的 `*.stderr.txt` 均为空。

### P3：`T5\cl81_b0_supplement\`

| 文件 | SHA-256 |
|---|---|
| `supplement_committed.py`（**B-0 工具**） | `fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e` |
| `config\SUPPLEMENT_CONFIG_v1_B0.json`（**B-0 配置**） | `2f0ac88873d00173d5b5500896316c7831ce316318e437adfe85daee59e98241` |
| `config\build_b0_config.py` | `8c2fa43a8b2da2715bc0fd6522ad93633ec2093139a622acacea10a436ac9497` |
| `PAYLOAD_MANIFEST_B0.json` | `81bc83a0ebd34bf4e6019e4b68d53860cdec019ae280087d45de5bc53ffe4df2` |
| `SHA_MAP_OLD_TO_NEW.json` | `19102cc38a97ae336a606e193241aedbe6e8f0f2b02a13778fee6350133a00d8` |
| `local_ledgers_supplement.py`（原样副本，供测试；不部署） | `e7d111b5af435233e151e080dbad8e1bb534f322fb259f9e422d73dd33417366` |
| `deploy\task_CL76_supplement_v1\`（16 文件暂存集） | 见 §4.3 |
| `tests\test_supplement_flow.py`（cl76 原测试 + 3 例 B-0） | `b553fa1db4883947912afae6bd83108473f1bbc21b46b4a58957a76fede0141f` |
| `tests\test_checker_nonsuccess.py`（原样副本） | `c12bb77c1f29c0ac752cdde461b1fa8024b88f9521f7d8724aa82137006251dd` |
| `tests\test_local_register.py`（原样副本） | `ee9d8cfb2ef3d47d5977dddfaf2dfbdbd42cd4ef31e2d776ef3b0a300307f510` |
| `tests\test_supp_shell_landlock_wsl.py`（只改 WSL 拷贝路径） | `f523ecc9c086c6b855e1e1a2e9f8fb3bae4a5d2fff3d5076cbf81a7ae5d38589` |
| `tests\test_b0_product_reference_wsl.py`（新增） | `cb753118e8b1fb74f4748c2138fde6279a9473a62898cb07ed38e35febec1b0f` |
| `evidence\test_supplement_flow.out.json` | `0ea29c59475a30dc826ec81249f0879bb1e4798149fde4d031031b83dfb663b5` |
| `evidence\test_checker_nonsuccess.out.json` | `3e31fdd79b8d44c1216a366d569cc0a6d96774d1feef0b02483c58c8ada23598` |
| `evidence\test_local_register.out.json` | `28bdab8b34fe20f42f13d39d7babcd085b9a2d6cbec433caccec60b0bc1423c2` |
| `evidence\test_supp_shell_landlock_wsl.out.json` | `5fd3e33b71f988b77e76b73298347f065a582a86b6f1a58a23c1d21f85b85bd3` |
| `evidence\test_b0_product_reference_wsl.out.json` | `1788db39d514b039487bd424a4de79bec533a8ab7d82a860db06f2e9a9329329` |

上表中 5 个测试的 `*.stderr.txt` 均为空。

---

## 3. 本地测试结果

所有"通过"都只是本地 / 夹具 / 快照演练意义上的通过。

| 包 | 测试 | 结果 | 要点 |
|---|---|---|---|
| P1(a) | `test_callchain_binding.py` | PASS | 见下方说明 1 |
| P1(c)(d) | `test_r14_rule.py` | 28/28 | 全部反例见 §3.1 |
| P1(c) | `r14_dryrun_14.py`（14 个真实项，本地证据） | MAPPED 0 / NOT_MAPPED 0 / UNVERIFIED 14 | native.log 全文不在本地；不构成放行 |
| P1(e) | `test_dev_confirm_standalone.py` | PASS（7 组） | 见下方说明 2 |
| P1(f) | `identity_join_783.py` | 生成 | 见 §3.2 |
| P1(g) | `test_handoff_binding.py` | PASS | 取 `stop.close_held.residual.tree_state_sha256` = `c9257f7b…`；"把 null 当作无需绑定"判为失败 |
| P2 | `test_c2_local.py` | PASS（快照演练 / 夹具测试通过） | 见下方说明 3 |
| P2 | `rehearse_c2_wsl.py` | PASS（快照演练 / 夹具测试通过） | 见下方说明 4 |
| P2 | `V4\stage_c\test_decide_c.py` 原样回归 | PASS | — |
| P3 | `test_supplement_flow.py`（B-0） | 13/13 | 见下方说明 5 |
| P3 | `test_b0_product_reference_wsl.py` | PASS | 见下方说明 6 |
| P3 | `test_checker_nonsuccess.py` | 3/3 | (i) 第 8 批真实 checker 输出；(ii) 真实 worker + 替身；(iii′) 真实 checker + h5py 替身 |
| P3 | `test_supp_shell_landlock_wsl.py` | PASS | 产物目录六种写入全被拒 |
| P3 | `test_local_register.py` | PASS | — |

**说明**

1. **P1(a) 调用链**
   - 派生：`dbb15c61` + `2464fb2d`（偏移 +7）= `c190bd89`，差异只在补丁版第 65–67 行。
   - 实际执行的副本 `8eb457b6` 相对 `c190bd89` 只有插入：36 行，引用行文本逐行相同。
   - 真实代码上，`postprocess(None)` 抛 `TypeError: 'NoneType' object is not iterable`。
   - 真实 `process_data_chunk` 循环中，`no center objects` 行在 NoneType 行之前。
2. **P1(e) 独立确认外壳草案**
   - 启动闸：真实干跑 → 不启动（14 个问题）。
   - 请求覆盖全部 783 项；plan 写域只有控制目录。
   - `filter` 与 `anchor_step` 分开记录，可同时成立。
   - 无结果时 783 项全阻断。
3. **P2 `test_c2_local.py`**
   - v4 驱动拒绝 C-2：`load_config` 报 `resume start must be the registered train-s02-batch-0009`；`start_problems` 唯一非本机问题是 dev-v1 覆盖。
   - 现有 `decide()` 拒绝 C-2 观测。
   - C-2 判据草案：夹具全过；17 个单判据变体各只停一项；3 个静态变体；4 个闸门分支。
   - 四闸手算与 `shared_budget` 读数相等。
4. **P2 `rehearse_c2_wsl.py`**：在 WSL 中跑真实 v4 驱动。
   - 原样 C-2 配置：在 `load_config` 停，退出码 1，没有账本调用。
   - `resume.start` 放回第 9 批：在 `start_problems` 停，退出码 3，写 `START_REFUSED`，账本只收到 `status`。
5. **P3 `test_supplement_flow.py`（B-0）**
   - cl76 原有 10 例全过。
   - 新增 3 例：
     - 有进程引用 → 不启动外壳、无记录、退出码 4；
     - 无引用 → 照常 CONSISTENT，记录空列表；
     - B-0 两行与 v4 第 1254、1263–1264 行一致，且位于 layer (a) 之后、外壳之前。
6. **P3 `test_b0_product_reference_wsl.py`**：真实 `/proc` 扫描（`cross_stage_ledger` `81af7620`）。
   - 另一进程持有 `0.h5` 的读句柄，路径不在其命令行上，扫描原因为 `fd:3` → `BLOCKED_PRODUCT_REFERENCED`，run 报告无 `result`，不进外壳。
   - 无持有者时，以及持有者退出后：外壳可启动。

### 3.1 R14 反例

全部不映射。每项均为 NOT_MAPPED，另有注明者除外。

**提示列出的反例**
- 异常文本不同的 NoneType：`not subscriptable`；`has no attribute`。
- export_name 不匹配；scene_id 不匹配。
- 缺 no-center 行；缺 NoneType 行。
- 该场景另有异常行；另有 traceback；另有 `obj_idx … not valid` 行。
- 两行来自不同 worker 上下文。
- 两行之间夹有其他 export_name 的行（两种写法）。
- t ≠ 锚点索引。
- 该场景记录 1；记录 12。
- 同一场景重复警告对：两对；三对；仅 no-center 重复；仅 NoneType 重复。
- **日志缺少上下文信息 → UNVERIFIED**。

**附加保守路径**
- 先后颠倒 → NOT_MAPPED；
- 两行之间有无法归属的行 → UNVERIFIED；
- 记录数未知 → UNVERIFIED；
- 日志不可得 → UNVERIFIED；
- 日志 SHA 不符 → NOT_MAPPED；
- 无上下文且记录 ≥ 1 → NOT_MAPPED；
- FILTER_SILENT → NOT_APPLICABLE。

**正例**：1 个 MAPPED，映射记录 (iv) 字段齐全。

**判别力**："找到一对即可"的朴素实现会把两对、三对判为找到。本实现检查的是"恰有一行"。

### 3.2 T/R 身份连接（本次 dev 锚点范围内）

| 集合差 | 确定缺口 | 可能缺口上界 | 未知 |
|---|---:|---:|---:|
| T ∖ H（登记来源 `eligibility_v1_0_1` 的 dev 输出：**未找到**） | 0 | 783 | 783 |
| R ∖ H（v0.79.1 §4 历史可用性：转换后场景的历史掩码不在本地） | 0 | 783 | 783 |
| T ∖ H（替代来源：Task B 选取规则，**待裁定**是否即 T） | 783 | 783 | 0 |
| R ∖ H（替代来源：Task B DB 侧 ego 有效性） | 783 | 783 | 0 |

- **H** = 2,132，与回执相等。
- **T ⊆ 2,915**：登记来源下未证明。Task B 记录 29,427 个合格窗口，入选 2,915 个。所以这**不是**完整 T/R 覆盖报告。
- "未知"一律没有写成"不属于"。

---

## 4. 新 SHA 对照

### 4.1 C-2 配置（P2）

| 文件 | 旧 | 新 |
|---|---|---|
| 串行配置 | `serial_config_v4.json` `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` | `SERIAL_CONFIG_C2_DRAFT.json` `3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02` |

**逐键对照**（全文见 `CONFIG_DIFF_C2.json`，概要见 `C2_LAUNCH_NOTES_DRAFT.md` §2）
- `status`：`BOUND_FOR_STAGE_B` → `DRAFT_NOT_FROZEN`；
- `revision`：改写；
- `resume.start`：第 9 批 → 第 2 批；
- `resume.prior_committed`：追加第 9–20 批 12 条；
- 新增 `resume.stopped_pending_ruling`（dev-v1）；
- 新增 `c2`；
- `sources`：加 4 项；
- 其余 34 个顶层键逐键相同，含 `sequence` 与 `code_sha256`。

### 4.2 B-0 工具与配置（P3）

| 文件 | 旧（`cl76_supplement_6_7\`，保留不动） | 新（`cl81_b0_supplement\`） |
|---|---|---|
| `supplement_committed.py` | `f7b0efb9ddc98b4b7e9109e99c4a3baf43816f048a52957de2a96de70febd610` | `fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e` |
| 配置 | `SUPPLEMENT_CONFIG_v1.json` `81332d9c14c3bd275cf0386e0c6f69c8184a895c292ba965a6a68b651ae580fd` | `SUPPLEMENT_CONFIG_v1_B0.json` `2f0ac88873d00173d5b5500896316c7831ce316318e437adfe85daee59e98241` |
| 配置差异 | — | 只有 `code_sha256['supplement_committed.py']`：`f7b0efb9…` → `fa3c6266…`。旧配置可原样往返序列化，构建脚本已断言 |
| `local_ledgers_supplement.py` | `e7d111b5…` | `e7d111b5…`（相同） |

**B-0 的代码改动**（相对 `f7b0efb9`，`diff` 全文见 `SHA_MAP_OLD_TO_NEW.json` 所指两文件）
1. 文档串补一段 B-0 说明。
2. `TOOL_VERSION`：`cl76-supplement-v1` → `cl76-supplement-v1-b0`。
3. 新常量：`EXIT_PRODUCT_REFERENCED = 4`、`PRODUCT_REFERENCED`。
4. `supplement_batch`：layer (a) 通过之后、外壳之前，插入 v4 `accept_residual` 第 1254 行的表达式和第 1263–1264 行（原文）。
   - 命中 → 写 run 报告（无 `result`）→ 返回 `BLOCKED_PRODUCT_REFERENCED`。
5. `run()`：该返回值 → 退出码 4；原 BLOCKED 仍为 1。

### 4.3 16 文件暂存集：旧 → 新逐文件映射

`deploy\task_CL76_supplement_v1\`，服务器目标目录同为 `P/code/task_CL76_supplement_v1/`；部署时由用户另批选择版本。

| 文件 | 旧 SHA | 新 SHA | 变化 |
|---|---|---|---|
| `base_dataset_provenance.py` | `8eb457b6…` | `8eb457b6…` | 否 |
| `d_parent.py` | `1f6d777b…` | `1f6d777b…` | 否 |
| `dev_filter_confirm.py` | `c2751410…` | `c2751410…` | 否 |
| `expected_set.py` | `99d29000…` | `99d29000…` | 否 |
| `inputs/a_ego_exclusions.json` | `069876ae…` | `069876ae…` | 否 |
| `inputs/batch1_scene_manifest.json` | `cdc893d8…` | `cdc893d8…` | 否 |
| `inputs/dev_scene_manifest.json` | `31a32838…` | `31a32838…` | 否 |
| `inputs/dev_targets_ego.csv.gz` | `b8437ddb…` | `b8437ddb…` | 否 |
| `ledger_client.py` | `b048aabe…` | `b048aabe…` | 否 |
| `run_full_autobot_h5.py` | `e7f999e0…` | `e7f999e0…` | 否 |
| `serial_driver.py` | `567968a6…` | `567968a6…` | 否 |
| `shared_budget.py` | `69d650f2…` | `69d650f2…` | 否 |
| `supervisor.py` | `4c741ed7…` | `4c741ed7…` | 否 |
| `supplement_committed.py` | `f7b0efb9…` | `fa3c6266…` | **是** |
| `v4_rules.py` | `a3b31653…` | `a3b31653…` | 否 |
| `verify_full_h5.py` | `a379a0df…` | `a379a0df…` | 否 |

另有：
- `PAYLOAD_MANIFEST_B0.json` `81bc83a0…`：16 个文件 + 配置 SHA；
- 全 SHA 映射 `SHA_MAP_OLD_TO_NEW.json` `19102cc3…`。

---

## 5. 待裁定清单

| # | 包 | 事项 |
|---|---|---|
| 1 | P1(c) | R14 本身（条文、实现取舍、映射记录字段）是否采用 |
| 2 | P1(b)(c) | 是否承认"生成代码的单上下文结构"作为 worker / 调用上下文证据，见下方说明 a |
| 3 | P1(c) | 两行之间出现其他 **scene_id**（而非 export_name）的行，现给 UNVERIFIED；是否改为 NOT_MAPPED |
| 4 | P1(c)/(a) | 观测：`no center objects` 之前若有 `obj_idx … not valid` / `object type … not selected` 行，按 R14 (ii) 原文不能映射。是否维持 |
| 5 | P1(e) | 独立确认外壳入口的形态（工具 / 子命令），以及确认结果的登记方式 (A)/(B)/(C)，见下方说明 b |
| 6 | P1(e) | `anchor_step` 的类型条件取自 summary type；`get_interested_agents` 实际用的 `track_infos.object_type` 未被部署 worker 记录。是否需要新 worker 记录它（会改部署件） |
| 7 | P1(f) | 登记 T 的来源：`eligibility_v1_0_1` 的 dev 输出未找到。是否以 Task B 选取规则作 T，或在服务器上只读运行 `ego_evaluation_eligibility` 生成 |
| 8 | P1(f) | T 的范围：是否只限 2,915 个冻结锚点。若 T 是全部合格 dev 窗口（29,427），则本次只能报告锚点范围内的缺口 |
| 9 | P1(a) | `common_utils.py` 未在 v4 配置中 SHA 绑定（本地副本 = 上游 LF `f26f3866`）；是否补绑定 |
| 10 | P2 | 执行 C-2 的驱动改动：方案 1（v4.1，`RESUME_START` + `stopped_pending_ruling` 核对）或方案 2（C-2 专用顺序）；均为新的续跑语义 |
| 11 | P2 | C-2 配置 `schema` 沿用 `cl75-serial-config-v4`；若换驱动版本是否改 schema |
| 12 | P2 | 新增键 `resume.stopped_pending_ruling` 与 `c2` 的名称和语义 |
| 13 | P2 | C-2 预检判据草案（24 项），以及控制目录的期望状态（各文件 SHA 待服务器预检） |
| 14 | P3 | B-0 的位置与优先级，见下方说明 c |
| 15 | P3 | B-0 的 `TOOL_VERSION` 改为 `cl76-supplement-v1-b0`，会写进记录的 `driver_version`；是否接受 |
| 16 | P3 | 部署哪一版：旧 `f7b0efb9` / 新 `fa3c6266`。两版共用服务器目标目录名 `task_CL76_supplement_v1` |
| 17 | P3 | v0.76.2 阶段 A 的原待裁定 1、2、4、5 不受本任务影响，仍未决 |
| 18 | P4 | 方案 Y（`only_train_on_ego=True` 的独立写入器变体）还是其他；产物根与 task_id；补写清单构成；验证 V1 是否本地做；评分器多源接口形态 |

**说明**
- a. 依据：E 写入器只直接调用 `process_data_chunk(0)`；stdout 与 stderr 进入同一个 StringIO；manifest 顺序串行。若承认，须修订 R14 文本，本草案不默认采用。
- b. (A) 只写控制目录文件；(B) 新记录 + 本机登记簿；(C) 合同例外。(B)/(C) 属新增登记 / 账本语义。
- c. 现实现：只在 layer (a) 通过后检查；layer (a) 与引用同时出问题时，退出码为 1。

## 6. 需另批只读读取清单

本任务均未执行。共同约束：
- 先 `nvidia-smi`；
- SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`；
- 远端脚本经 stdin（`python3 -B -I -S -`），命令行不带产物路径；
- 不写服务器；账本只用 RPC `status`，文件读取用 `immutable=1`。

| # | 目的 | 路径 / 命令要点 | 要记录的哈希与计数 |
|---|---|---|---|
| R1 | R14 (i)(ii) 与 14 项、769 项全文核查；零记录的 H5 索引复核 | `P/data/h5/dev-v1-autobot-full/native.log`（服务器上 3,447,955 B，`poll_020` 09:07:41 CST）、`file_list.pkl`、`provenance.jsonl`、`0.h5`（只读 h5py，只列组名并读每组 `scenario_id` / `center_objects_id`），见下方说明 1 | 见下方说明 2 |
| R2 | P1(f) 的 R 判定；如裁定需要，再加 T 与 ego 位移 | 783 个场景文件（dev manifest `path`），见下方说明 3 | 每个场景 SHA（对 manifest）；输出 JSON 的 SHA；`eligibility_v1_0_1.py` `0de57301…` |
| R3 | C-2 实时预检（属部署前预检，可与部署另批合并） | 按 `C2_LAUNCH_NOTES_DRAFT.md` §5 实时项、§6 判据 | 配置 SHA `3dd2951a…`（或改后版本）；代码目录 15 个文件 SHA 与 mode；控制目录列表与 SHA；隔离账本 stat 前后 |

**R1 说明**
1. 读取内容：
   - 14 个场景：按 scene_id 与 `sd_nuplan_v1.1_<scene_id>.pkl` 全文检索，记录每行行号与原文、两行之间夹有的全部行、两行出现次数、相邻的 `N/2915 data processed` 行号；
   - 769 个 FILTER_SILENT 场景：任何引用行的计数与行号；
   - H5 索引：按 manifest 序号 `cnt` 统计组名前缀 `dev-v1_sample-0-<cnt>-` 的组数。
2. 要记录：
   - `native.log` 的 SHA-256、字节数、行数，读前读后 stat 不变；
   - `file_list.pkl`、`provenance.jsonl` 的 SHA-256；
   - 产物 `tree_state`，必须等于 `c9257f7b…`；
   - 输出 JSON 的 SHA。

**R2 说明**
3. 读取内容：
   - 逐个核 SHA 后只读 pickle；
   - 取 `metadata.sdc_id` 轨迹 `state.valid` 前 21 帧（R：历史窗内是否有一对连续有效帧）；
   - 取 `object_summary[sdc]` 的 `moving_distance` / `valid_length` / `track_length`；
   - 如裁定以 `eligibility_v1_0_1` 为 T 来源，还要对 51 帧切片运行 `ego_evaluation_eligibility`。

## 7. 停止点

本报告交付后停止。下列事项各自另批，本任务不含：
- 服务器部署：B-0 或旧版补证工具、C-2 驱动 / 配置；
- C-2 续跑；
- dev 确认：独立确认外壳的实现与运行、R14 的裁定与应用；
- dev-v1 残留验收；
- 上表 R1–R3 的只读读取。
