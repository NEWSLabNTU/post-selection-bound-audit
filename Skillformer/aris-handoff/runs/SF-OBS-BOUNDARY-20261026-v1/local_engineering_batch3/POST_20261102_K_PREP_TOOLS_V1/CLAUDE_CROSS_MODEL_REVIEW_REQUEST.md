# Claude 跨家族复审请求：POST_20261102 K 前工具与 batch guard

合同：`SF-OBS-BOUNDARY-20261026-v1`。  
请求状态：`ONE_REVIEW_REQUEST / NO_SERVER_OR_REAL_DATA_AUTHORIZATION`。  
工作目录：`D:\Codex\Skillformer`。  
审查目录：`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1`。

请使用 fresh Claude 会话做一次只读跨家族代码复审。记录实际返回的模型、模型家族、会话是否 fresh、是否运行过命令、是否读取过任何工程证据。不要连接服务器，不要读真实/mini 数据、数组、排除产物或 `SCALEOUT_BATCHES_20261031`，不要改文件。

## 一、治理和范围

用户 2026-11-02 决定三级处理：

- 一级纯本地一次交付，不单独多轮复审；
- 二级以后会上服务器或决定通过与否的工具，代码和测试一起交 Claude 一次；若 BLOCK，执行者可直接修一轮并交回同一 Claude，不等用户；仍 BLOCK 才停；
- 三级保持逐项用户批准和独立复审：服务器/真实数据、数据角色、K 规则和过滤、统计方法、合同/预注册、A/B 接触、训练、影响另一主线的事项。

本包中普通计数/核对/验收工具和 batch guard 按二级审；K/filter 接线按更严三级审。任何 PASS 只表示代码复审通过，不授权上传、服务器、真实读取、K、A4、训练或 policy 修改。

## 二、基准决定

请对照：

- `aris-handoff/AMENDMENT_REQUEST.md` 的 K 最终解释、A lidar 代理决定、逐 anchor 比较义务和缺 `ego_pose` 行决定；
- `aris-handoff/tools/formal_a_lidar_filter_v2.py`（审计来源）；
- reviewed `formal_a_lidar_filter_v4.py`，SHA
  `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3`；
- 旧包 `POST_20261101_K_A4_LOCAL_PREP` 的报告/设计/Claude rereview，注意它明确未接 K 入口。

不要提出修改 K 科学规则、合同、预注册或数据角色。

## 三、主要受审文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `formal_missing_ego_pose_count_v1.py` | `609837a852e70c27c120590c7b677963c7448c7737b94d66d0a74b678b096cbb` |
| `formal_anchor_rule_compare_v1.py` | `766e3f92028a27223ce2022811d46bff1ee3ef2b24fed997d9a6ca985991d861` |
| `formal_exclusion_reason_counts_v1.py` | `a657b34b9a1187df52f1f305f05bf66a266d0e4db96fb2d4d16a80b02c7b890b` |
| `formal_k_boundary_v5.py` | `3a377d8e15f55e4da3bb520c561d8ae07515f2debe58b91a64b9816b7e84e9a6` |
| `formal_k_filter_bridge_v3.py` | `6fa4efcf34f0e11584ce0aa28c99656e5055a9efbe66a0e903e7035961829ed4` |
| `formal_k_run_v5.py` | `92539221c89bc0a7bf7b6963c472650ba2d06212359589adc6c3dddb7670ba1c` |
| `formal_batch_source_guard_v1.py` | `e52b2d282b0217d3b54e7193043d002b3edacadd711b4d99b89788cabb67a603` |
| `run_synthetic_positive_v1.sh` | `c0e33ee94404f40adc29b38d2f6bb34841e102472643db2c36293cdc2408c3d6` |
| `run_synthetic_fault_injection_v1.sh` | `a1c16f70d7deb0ab9e796ce8f629f26dc6f0abe675799088732023a40e24d972` |
| `synthetic_fixture_builder_v1.py` | `a80a361ee7eef8543e68a091bd69d422ec7714fa9fd32f6c15f6eb916869ca9d` |
| `SERVER_ACTION_PACKAGING_V1.md` | `b5bb3b308eb799a7c8002c80986bd19d81076559a754ea16e78b4f8dd018f32d` |
| `K_PREP_TOOLS_REPORT_20261102.md` | `b5372dd319ba97ff4ea1442cfe769f31f5ddd6dfc83fb841fcdf870252acbae1` |
| `SAME_FAMILY_CODE_REVIEW_20261102.md` | `7c09c5d33371dd5c70fb08df85a6937151ee24de898a4fdab630a160de2d4bf1` |

固定旧 K 依赖：

- `formal_k_math_v2.py` SHA `536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5`
- `formal_k_select_v3.py` SHA `3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc`

## 四、测试证据

最终封套：

- `LOCAL_SYNTHETIC_TEST_ATTEMPT4/summary.json`
- SHA `fe41124db451bbb16ca697ab05dd7d50fe1752bb233d47a154980fcafef47c76`

两条 shell 链都 exit 0、stderr 空，并实际调用工具入口。故障链要求精确非零退出，覆盖：

- dangling/NULL ego_pose token 完整逐项报告并 exit 3；
- spec/timeline SHA 篡改；
- A 角色越界；
- duplicate parent/grid；
- batch production 固定 SHA 失败；
- D0 禁止父日志；
- expiry 比 cutoff+3000 少 1 秒。

正向链还覆盖合法 anchor 差异报告、真实 filter hook、固定 K math/select 已核验源码字节 loader 和 batch guard synthetic 正向。早期 WSL sandbox 拒绝与系统 Python 无 NumPy 失败记录在 `LOCAL_TEST_FAILURE_NOTE_20261102.md`，没有抹去。

## 五、请重点检查

1. 缺行工具是否真正只读、资源有界、所有 nonzero findings（含 NULL token）逐项输出并非零退出；spec scope 是否足以在未来与用户批准绑定。
2. anchor 比较是否只支持 D0/V0、逐条报告全部差异、不偷偷定义 materiality；是否明确 inventory 完整性仍需上游来源核对。
3. 排除统计是否拒绝 A，且输出只含按 reason/parent 的计数。
4. K v5 是否在 `select_k` 前真正使用 reviewed real filter；是否只验证 selected A body；是否执行已核验源码而非 pyc；是否保持原 K 规则、失败关闭、资源边界和 actual-K-not-frozen。
5. production K boundary 是否要求 clear missing-pose 报告及获批 scope、冻结 D0/V0 全父日志比较、差异继续决定和 exact request/policy；是否存在绕过或 policy 初始化。
6. shell 是否真跑入口、真注入故障、精确检查非零退出，并有 wall/CPU/memory 上限。
7. batch guard production 是否硬编码：
   - `batch_sources` SHA = `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`
   - D0 不含 `2021.05.14.00.01.18_veh-30`
   - `policy_expires_at >= cutoff + 3000s`
   任一失败是否非零；synthetic override 是否只能在明确 synthetic 子命令中使用。
8. 报告是否准确列出离真实 K 的剩余条件，没有把本地 PASS 写成执行授权。

## 六、输出格式

请只给一个总判定：`PASS` 或 `BLOCK`。

- `BLOCKING`：按严重性列出精确文件/行、可复现路径和最小修复。
- `NON-BLOCKING`：只列清单，不要求进入当前修复轮。
- `VERIFIED POSITIVES`：明确哪些边界实际正确。
- `IDENTITY`：实际模型、家族、fresh 与否、是否运行测试/读取已存工程证据。

若本轮 BLOCK，执行者只修一轮 blocking 并交回同一 Claude；non-blocking 不进入该轮。修后仍 BLOCK 才停下问用户。

