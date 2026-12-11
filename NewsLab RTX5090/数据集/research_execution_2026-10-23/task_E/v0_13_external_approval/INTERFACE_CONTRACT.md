# E v0.13：复用 D 外部批准的 AutoBot 样本 writer

## 交付状态

只实现、只本机测试。正式续跑未获批准，本包不创建任何真实 `approved=true` 文件。
`config/D_EXTERNAL_APPROVAL.template.json` 保持 false；它就是 D v0.26 的批准字段，没有另一套 E 审批。

## 唯一授权链

外部用户批准文件 → 最终 D executable plan **完整 SHA256** → 该计划绑定的 E entry / 全部 7 个代码文件 / checker / read config / template / UniTraj 源码 / 固定样本与 A 表 / scheduler config 与 endpoint / 输出 namespace / 逐批额度。

E 单批 runtime plan 在 C 产物生成后派生，不能冒充预先批准的最终 D plan。E 同时读取已绑定 D request，重新构造 runtime 并逐字段完全比较；动态 C 文件只能位于所选批次 `scenes/index`，原 `native_inputs` 仍在完整 `scenes` artifact root 下校验合法兄弟 `../recordings/...`，不复制场景。

`authorize()` 与 D v0.26 `production_cli.py` **AST 完全相同**。D 源 SHA 为 `9a7fbc178fb796b1ffb7f37ec2927896208cbbc31480a552a74c02fff0dd1876`，保留于 upstream 供复核。外部批准精确绑定：approved 必须 true、D plan hash、完整有序 batch_ids、mode、endpoint、scheduler config hash、output namespace；WF/full_h5/training/retry/scheduler_restart/close_held 必须 false；CPU/threads/load_data_workers 各 1。AutoBot-only 由完整 D plan 中 execution.model=autobot、原生配置、精确冻结样本与模型表继续约束。`full_h5=false` 不阻止这条已登记的每批固定 **样本 H5** 链，不授予全量 H5 权限。

## D 接入差异（本任务没有编辑 D/C 文件）

1. 在最终 D 计划绑定本包 E entry、7 文件 hash、生产 template、**新版 checker hash**、原 read config；native_E.artifact_root_field=`batch_artifact_root`。D 的 controller/adapter 修改后也必须纳入最终计划完整 hash，之后才请求用户批准。当前未形成/批准最终生产计划。
2. D 原有 authorize 通过后，在 production 的 ereq 增加：

   ```python
   ereq['external_approval'] = {'path': str(args.approval), 'sha256': args.approval_sha256}
   ```

3. 在 `run_writer` 内，用 D **既有 AccountedFiles / write_new** 将完整 ereq 保存为 `work/e_writer.request.json`（全新文件，不覆盖，先计费授权）。构造 runtime 的其它逻辑保持 v0.26；仅 production 增加：

   ```python
   runtime['controller_plan'] = request['plan']
   runtime['controller_request'] = binding(request_path)
   ```

   `runtime.mode=PRODUCTION`、`cohort_kind=FORMAL_20`、授权标志均 false；实际 runtime.replace_before_run=false。模板 true 表示模板本身不可运行。推荐 native_E.plan_overrides={}，不要覆盖 limits；D v0.26 计算限额使用 template.limits。

4. D 仍 reserve **一次**，E 接收该 token，不新增 reserve；production 的 E argv 追加原批准文件与 hash：

   ```text
   <unitraj_cu128/python> -B <E/code/run_dynamic_autobot_sample.py>
     --plan <accounted e_runtime_plan.json>
     --plan-sha256 <E runtime完整SHA>
     --batch-id <本批ID>
     --reservation-token <D本次预占token>
     --approval <与D CLI相同的用户批准文件>
     --approval-sha256 <该批准文件完整SHA>
   ```

5. D 应继续检查真实退出码、writer/checker code SHA、checker plan SHA 和 token/commit root。新增 receipt.external_authorization 包含 mode、controller_plan_sha256、controller_request_sha256、approval_sha256、有序 approved_batch_ids、endpoint、scheduler_config_sha256、output_namespace；这些是验证证据，不是新批准。

## 必须精确一致的运行数据

`controller_plan` 和 `controller_request` 都是 `{path,sha256}`；不得用仅截断 hash、未计费临时 JSON 或未固定内存 dict 替代。

request 沿用 D v0.26 `task-d-autobot-request-v1` 的所有字段，加 external_approval；batch 必须等于 D formal_plan 的原始批次对象。E 与 D 相同方式使用 relocations 将 sample / identities / a_targets / 各模型表定位到 hash 相同的文件。request.read_config 保持 source.read_configs.autobot，runtime.read_config 为 native_E.read_config，两者 hash 必须同冻结配置。

每批路径：`work=<D output_namespace>/<batch_id>`；artifact_root=`work/scenes`；scenario_root=`work/scenes/index`；output_root=`work/autobot_sample`；cache_root=`work/cache`；work_root=`work/gate_work`。后两项是 D 请求的保留字段，E 实际所有写入临时/cache 仍在已计费 `autobot_sample/.work` 中。scene_manifest/conversion_binding/dataset_mapping/batch_index 都为 hash 绑定且严格位于该 index 下的文件；身份和 canonical SDC 校验不变。

正式批次沿用 D 当前批准契约：20 批固定顺序、batch0001 已完成，批准的有序范围必须是从 batch0002 开始的连续前缀；本批必须包含在批准范围内。该限制与 D v0.26 一致，不授权跳批或重跑。REGISTERED_TINY 仍仅隔离模式，不能用于生产。

production 的 output namespace、ledger_path、Unix socket 必须位于项目内且不在 isolation 子树；具体 ledger_path 由完整 scheduler config hash 绑定，endpoint 另与批准精确比对。所有新路径拒绝链接/越界，已有 H5 output/cache 根拒绝。隔离模式继续要求 ledger/socket/output 同属独立隔离根，不接受 production approval 参数。

## 限额和失败语义不变

N 是 A 精确目标数。H5 逻辑工程上限=`N*1048576+65536`；auxiliary=`67108864`；总 logical 为二者之和且 ≤2147483648。预占由未改动 C 共享函数 `ceil(logical/4096)*4096+65536` 得到；不是成本预测。E 按实际 A 重算，并与 approved D batch_limits 的 logical/reservation **分别**核对。未添加自动提额、重试、回收或删除。

缺批准、false、错 hash、错/越界批次、派生关系或账本边界不符：真实 CLI exit **2**，writer_started=false；未建 writer session、未发 E RPC、未 mkdir。若 D 已先 reserve，沿用现有 `D_MUST_HOLD_EXISTING_TOKEN_NO_AUTOCLOSE`；D 只在确认子进程已退出且 token ACTIVE 后置 HELD，不 close/retry。

进入写入事务后失败仍 exit **1**，由原 handler 尝试 HELD；不确定则 HELD_UNCONFIRMED_STOP_AND_RECONCILE。成功仍 exit **0**，原 checker 与 commit 通过。无任何生产启动授权。

## 改动与不重复测试范围

- 新 external_approval_contract.py：只读批准与派生/路径校验，无 RPC、写文件或测试 bypass。
- run_dynamic_autobot_sample.py：写前入口/新 CLI 参数、7文件绑定、授权证据回执、checker 模式标签；原生预处理、`native_write`、`BoundedFile`、`Quota`、`limits_for`、`native_inputs`、`validate_gate`、`validate_cohort` 均 AST 未变。
- corrected_target_gate.py：仅允许新的 `READ_ONLY_PRODUCTION` 标签，不再把真实生产产物标为隔离；`evaluate()` 完全未变。此只读模式不授权 writer/ledger。
- frozen_sample_expectations、ledger_client、native_h5_ledger_adapter、reservation_semantics 四文件 byte-for-byte 未变。

本机 18 项测试（含参数化反例、5 次实际 CLI 拒绝调用）通过。positive 仅批准校验的合成夹具；假批准只在 TemporaryDirectory，夹具 formal hash 不等于登记 hash，显式证明不能通过 writer.validate_cohort。没有成功 writer、H5、RPC、GPU 或服务器调用。D v0.26 已通过的原生 H5/fileobj/前向不重测；本次无前向测试必要性。

隔离继续用原 v0.12 tiny 配置与登记文件，更新 code_sha256 为本版 7 文件及新 checker；mode 保持 REAL_SNAPSHOT_ISOLATION、独立账本、新输出，**不传新增 approval 参数**。既有源与产物不改。

## 待办边界

D 按上述契约接合并固定最终 executable plan；真实用户另行明确批准才能续跑。E 本版只完成实现与本机验收，不声称已部署、已用生产 endpoint 验证或已有用户批准；旧 HELD/动态资源闸仍由 D 原规则处理。
