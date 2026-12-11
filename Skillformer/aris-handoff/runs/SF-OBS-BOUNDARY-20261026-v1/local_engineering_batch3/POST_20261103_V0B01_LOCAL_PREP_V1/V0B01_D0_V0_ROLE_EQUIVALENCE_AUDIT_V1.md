# V0 与 D0 正式提取链路等价性核对 v1

状态：`PASS_LOCAL_CODE_AND_GENERATED_CONTROL_AUDIT / NO_SERVER / NOT_AUTHORIZED`。

## 1. 结论

在用户指定的 preparer v5、gate v10、runner v4、driver v13、worker v13，以及 targets、control policy roles 和正式验收器范围内，V0 与 D0 使用相同的正式提取和验收路径。核对未发现会改变工程语义的角色差异；差异仅为角色字符串、角色账本和父日志集合。因此本地准备可以继续，不需要临时修改实现。

## 2. 逐项证据

- `formal_data_extract_v5.py`：只允许 D0/V0/A；target capability 明确要求 D0/V0 有 targets、A 无 targets。D0/V0 都实例化 `NuPlanTargets`，写 targets 目录及 manifest，往返检查 inputs/targets 的 record_id 一致，并报告同一 `D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED`。
- `formal_scaleout_batch_builder_v2.py`：支持 D0/V0/A；D0/V0 的 extraction request 都写 `targets=true`，control policy 的 `roles` 精确为当前单一角色。本批 40/40 request 的 role 均为 V0、targets 均为 true，40/40 policy 的 roles 均为 `["V0"]`。
- `formal_scaleout_driver_v11.py`（由固定 SHA 的 v13 包装层加载）：D0/V0 的 `PER_RECORD_BYTES` 都是 171,208 B；同一 cutoff、硬门槛、预算公式、账本和串行 worker 路径适用于两者。本批 40/40 worker request 的 per-record 值均为 171,208 B。
- `formal_scaleout_remote_worker_v11.py`（由固定 SHA 的 v13 包装层加载）：接收 D0/V0/A，未对 D0 与 V0设置不同的 worker 分支；固定 extraction argv、门禁、supervisor 和 receipt 路径相同。
- `formal_parent_receipt_v3.py`（由 receipt v4 包装层固定加载）：D0/V0 都要求 summary 有 targets manifest，并同时核对 inputs 与 targets，future validity 采用同一 D0/V0 值。
- `validate_full_batch_acceptance_v4.py`：在 v3 的正式 D0/V0 批次验收基础上只修正父日志集合比较，不引入 D0/V0 分支差异；两者都要求逐父日志工程回执和 `records + formal_exclusions = extractor_grid`。
- gate v10 与 runner v4 只绑定 policy 里的 `approved_role`、plan、driver、账本和上传对象，不对 D0/V0 设不同授权路径。

## 3. 生成物交叉核对

- plan role 为 V0，账本为 revision 6；40 条 plan jobs 与请求父日志逐字一致、字典序且无重复。
- 40/40 extraction request：role=V0、targets=true。
- 40/40 control policy：roles=[V0]、同一 sampling rule 和工具 SHA。
- 40/40 worker request：role=V0、role output dir 为 `/V0`、target-capable extractor、同一 driver/worker/supervisor/receipt 链。
- verifier v2 与 static checker 均 exit 0；没有用 D0 特例来替代 V0 校验。

## 4. 边界

本核对只证明执行前代码路径和控制生成物在 D0/V0 间等价，不证明服务器运行成功、数据内容正确或科学结论。没有连接服务器、读取 DB/地图/mini/数组/排除内容、修改真实 policy 或使用 GPU。
