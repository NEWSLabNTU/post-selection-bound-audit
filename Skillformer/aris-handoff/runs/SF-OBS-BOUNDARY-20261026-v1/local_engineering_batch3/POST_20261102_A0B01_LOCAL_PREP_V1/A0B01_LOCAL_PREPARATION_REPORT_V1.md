# A0B01 第一批 A 本地准备报告 v1

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
结论：`LOCAL_BUNDLE_VALIDATED / NOT_REVIEWED_FOR_THIS_BATCH / NOT_AUTHORIZED`

## 1. 范围和前置结论

用户决定把批量工具与首个 D0 元数据入口分开。Claude 的批量工具范围回复 SHA-256 为 `56a0838d63b53130b64f4901d35c6956c2373b16441757368dad1968fe136827`，判定 PASS；审查者为 Claude Opus 5.5（Anthropic，cross-family，会话不是 fresh）。该 PASS 覆盖 preparer v5、bundle validator v2、A acceptance validator v2 和可重复时钟工具，但不授权本批或服务器动作。

本报告只记录本地元数据准备和严格 bundle 核对。没有连接服务器，没有读取 DB、地图、mini、数值数组或另一主线文件，没有使用 GPU，也没有初始化或修改真实 execution policy。

## 2. 父日志选择与固定输入

当前最新 A 账本为 revision 2，SHA-256 `35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c`。其中 44 个父日志为 `NOT_STARTED`；本批准确选取按字典序最前的 22 个，顺序已写入 `batch_spec.json` 与 plan。

固定输入：

- batch_sources_v3：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- 时钟记录：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`；
- request spec：`A0B01_BATCH_REQUEST_SPEC_V1.json`，SHA-256 `8facba6d1c278bad0e78dae8100bfa5be2a95e5c7706caab66c16bb288d424cb`；
- preparer v5：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c`。

preparer 在 Windows Python 3.9.13、`-I -B` 下退出 0，stderr 为空。生成：

- plan：`f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3`；
- canonical batch spec：`416d123e2ee6eef43b7d0bfa5cfa28862f148c3cc4985c8ab42977c1be450130`；
- upload list：`3764a4526c03e401fa8ccf15edf79a95dc460bde531beb26baa4a2720bf26dea`；
- control manifest：`c31d7688e8b3949f7a1d4ccfde2c8ab25bf7fb12b0f24fbc69cd098b54822a41`；
- control script：`7f3f64c32cec8e3afcdaf654ac0260059882690db43f517ad4dbac221b45be31`，476,781 B，小于 runner v4 固定的 1 MiB 上传上限。

`batch_spec.json` 是在 preparer 输出后从被固定的 request spec/plan 字段生成的 canonical JSON；preparer v5 本身不输出该文件。它已在 validator v2 中与 plan 逐字段核对。这是 Claude 前次 non-blocking #7 的显式处理，不把它描述为 preparer 产物。

## 3. 严格 bundle 核对结果

validation spec SHA-256：`fdb811378a185896f8a885faa43b973d08b988791c20a1b8abbc57a17d12d193`。固定 validator v2 SHA-256：`dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee`。

本地执行退出 0，结果 SHA-256：`a219a77449983e515c0f82a3af097e69e7ac292d5ceb76787c7f5d1e2ec0f0ca`。结果为：

- `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`；
- role A、22 个父日志、字典序为真、最新账本 revision 2；
- 每个 worker request、extraction request、control policy、worker argv、CUDA token、upload list、manifest 与脚本均通过本地重建核对；
- `CUDA_VISIBLE_DEVICES=` 每个 extraction argv 恰好一次且值为空；
- cutoff `2026-11-02T17:55:00+08:00`；
- 最长未来本机证据路径 232 字符，小于固定的 240 字符排他上限；
- `server_connected=false`、`numeric_arrays_opened=false`、`execution_authorized=false`。

Claude 已指出 validator v2 不在代码内固定 batch_sources 的 SHA。本批 validation spec 和报告显式固定 `e0a8c6af…61fd`，并要求本批有限复审再次核对；这不是对工具的无条件修复。

## 4. 时间与容量

plan 固定本地时钟口径，start deadline 18:00、next mainline action 19:30、policy expiry 18:00。driver 实际 cutoff 为 17:55。单父日志本机 SSH 上限 3,000 秒，因此最后一个实际启动父日志严格早于 18:45 返回，早于 19:30 至少 45 分钟。固定时钟记录约在当日 19:56:40 才满 24 小时，最晚上界仍在有效期内。

22 个父日志的物理读硬上限合计 `76,592,271,360 B`。沿用既有六个 D0/V0 已验收点的读盘比例作跨角色规划，预计物理读约 `39,783,292,256 B`；误差来源包括缓存状态、城市地图和 A input-only 角色差异，因此不作为门槛或保证。

无额外等待时，活动规划 `3,357 s`，加双样本最小间隔与冷却后约 `5,337 s`。门禁可使总耗时显著增加；本批不保证 22 个全部完成。

## 5. A input-only 证据边界

本批 bundle 的 extraction requests 均为 `role=A`、`targets=false`。未来工程验收必须使用固定 A acceptance validator v2，要求：只有 inputs manifest、无 targets manifest，`A_future_read=false`、`future_validity=UNCHECKED_A_INPUT_ONLY`，并且每个父日志 `records + formal_exclusions = extractor_grid`。

“无 targets”目前只能由 extractor v5 的 A 分支、新输出根、以及回执只列 inputs manifest/inputs 数值工件共同支持；回执不会枚举远端目录。因此后续报告不得只引用 `targets_absent=true`，也不得称为对远端目录的完整枚举证明。

既定方法披露继续有效：A 可以读取未来 lidar/ego-pose 时间戳元数据用于 timeline/anchor 结构；`A_future_read=false` 只排除未来坐标、朝向、物体数据和目标。跨分片时间戳冲突、非整数时间戳、缺 ego-pose 行的影响必须在验收报告中披露。

## 6. 未关闭边界和当前状态

- 本批尚未经过自己的 Claude 有限复审；执行请求仍为未批准状态。
- 未创建真实 policy 条目；control-upload、batch-extract、时钟重测、首个 D0 元数据、K、A4、训练均未授权。
- A 批次若在 cutoff 处部分完成，acceptance validator v2 只接受完整 `COMPLETE`，没有自动部分验收路径；届时须停下另行决定。
- A acceptance validator v2 仍有已披露的 non-blocking：ledger tool 未固定、rchar 公式来源由 receipt v4 间接覆盖。未在本轮擅自修改批量工具。
- 本地准备没有改变真实 policy；核对时其 SHA-256 仍为 `3344ab2eb10b7a72ffbc3c97688ae04d42848bf84496e0ba49bfbf7c9be07adb`。

这是一份工程准备报告，不是服务器授权、科学结果或角色/K 冻结结论。
