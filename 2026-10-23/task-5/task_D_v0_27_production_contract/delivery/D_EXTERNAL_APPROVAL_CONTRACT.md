# D → E：复用现有外部批准契约（v0.27）

本文件冻结接口，不授予生产权限。D 已运行 v0.26 的 `production_cli.authorize()` 是现有契约来源；不要另造 E 专用“approved=true”来替代它。正式运行计划的所有 authorization 标志保持 false；只有用户另批后提供的独立、完整 SHA 绑定批准文件能授权运行。

## 已存在的 D CLI

```text
PYTHON -B D/production_cli.py run --plan PLAN --plan-sha256 FULL_PLAN_SHA --approval APPROVAL --approval-sha256 FULL_APPROVAL_SHA
```

`validate --plan ... --plan-sha256 ...` 不授权执行。生产预占/转换只在 `run` 读取且验证批准后进行。

## 外部批准 JSON 的实际字段

所有字段均由现有 D authorize 使用，E 应读取同一文件，不重新生成副本或更换含义：

```json
{
  "approved": false,
  "mode": "PRODUCTION",
  "plan_sha256": "待最终执行计划完整SHA，发布时绑定",
  "batch_ids": ["train-s02-batch-0002", "...按计划原顺序至0020..."],
  "endpoint": {"kind": "unix", "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"},
  "scheduler_config_sha256": "1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3",
  "output_namespace": "由最终D计划精确绑定的新运行根",
  "cpu_processes": 1,
  "internal_threads": 1,
  "load_data_workers": 1,
  "wayformer": false,
  "full_h5": false,
  "training": false,
  "retry": false,
  "scheduler_restart": false,
  "close_held": false
}
```

这里是说明例子，不是可执行批准。实际待批模板由 D 构建完整 batch_ids，不使用省略号；`approved` 仍 false。契约不要求增加 schema 字段，不以文件名代替内容校验。

接受规则：approved 必须严格为 true；mode、plan_sha256、完整 batch_ids 数组（含顺序）、endpoint、scheduler_config_sha256、output_namespace 与完整 D 计划一致；三个资源整数均 1；六个禁止动作字段均严格 false。缺失、不符、隔离批准与生产 mode 混用全部拒绝。外部批准文件自身由 `--approval-sha256` 或下面的 binding 校验，不接受前缀。

## D 传给 E 的最小接合字段

保留 E 原 CLI `--plan --plan-sha256 --batch-id --reservation-token`，不要增加第二套 reserve。E runtime plan 增加如下 provenance：

```json
{
  "d_execution": {
    "plan": {"path": "完整D执行计划", "sha256": "完整SHA"},
    "approval": {"path": "上述同一外部批准文件", "sha256": "完整SHA"},
    "admission": {"path": "本批D admission.json", "sha256": "完整SHA"},
    "batch_id": "当前精确批号"
  }
}
```

D `ereq` 将传同一 `plan`、`approval`、`admission`；adapter 原样绑定到 E plan 的 d_execution。E 生产 runtime `mode=PRODUCTION`，cohort_kind=FORMAL_20；E runtime authorization 仍全部 false。本轮隔离 runtime 保持 `REAL_SNAPSHOT_ISOLATION` + REGISTERED_TINY；不得因为 d_execution 存在就把隔离批准解释成生产批准。

E 对 PRODUCTION 应校验：

1. D plan bytes 与 d_execution.plan SHA 相符，D plan.mode=PRODUCTION；D 外部批准按上节完全匹配。当前 batch_id 属于完整获批 batch_ids，且 d_execution.batch_id/CLI/batch 三者一致。
2. 当前 E 文件/所有依赖代码 hash、read_config、UniTraj root/source hashes、共享余量和 checker，均与 D plan.native_E / corrected_checker / shared_reservation_function 绑定相符。D plan 的 formal_plan 仍是冻结 v0.24 完整 SHA；当前 batch sample/A/identities/AutoBot expected table 沿 E 原有 FORMAL_20 检查。
3. E ledger_config 的 path/hash 等于 D plan.scheduler_config，文件 endpoint 等于 D plan.endpoint，再等于批准 endpoint；不打开新生产 SQLite，不重启服务。
4. E writer_output_root 必须精确为 `D.output_namespace / batch_id / autobot_sample`；C batch_artifact_root 为 `D.output_namespace / batch_id / scenes`；reader root 是这个 artifact_root 的 index。保留现有非 symlink/hardlink、manifest/mapping、唯一新输出检查。
5. admission binding 可读且 hash 正确，state=ADMITTED，next_batch_id 当前批，plan_sha256=d_execution.plan.sha256。此证据不是独立授权；不能绕过批准、实时 RPC 预算或 writer 配额检查。
6. 成功 receipt 保留 writer/plan/checker/commit 原字段，并带 `d_execution` 的完整绑定证明；D 会核对。这只是记录证据，不新增生产权限。

上述为 D 现有外部批准模式的接线；E 如需不同键名或不能支持某项，请指出具体最小差异，由父会话协调，不并行发明第二契约。

## 已发现的其他 D 侧生产参数修复（D 独占，不要求 E/C 修改）

- 生产开头必须先完成只读 scheduler identity/fuser、旧 HELD、预算检查，再申请控制文件预占；当前 v0.26 先写计费的 preflight 证据，v0.27 调整顺序，不放宽门槛。
- 将 E operational `limits_for()` 用到正式各批；不用旧 v0.25 的预估 H5 预占替代 writer 上限。
- 正式 C sidecar 补每批 index logical ceiling、真实 DB/map 路径、逐 recording 容量和 exact old HELD bridge；不存在整批额外预占。
- D ereq 增加同一批准/admission binding；E mode 不再无条件沿用隔离模板。
- 精确生产 config/endpoint、现有 scheduler 身份、正式计划逐 hash relocation、首批既有验收证据、停止规则都进入新执行计划。

不改变 C/E 所有权，不改冻结科学规则，不修改已通过 E2E 证据，不进行真实生产调用。
