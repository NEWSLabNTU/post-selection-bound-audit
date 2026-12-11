# E v0.13 结果

外部批准入口已实现；本机 **18/18** 项测试通过，5 类真实 CLI 拒绝均 exit 2，未启动 writer、未建输出或账本。**没有正式续跑批准、服务器连接或生产写入。**

- 复用 D v0.26 同一批准文件与原判定函数，AST 一致。批准绑定最终 D 计划完整 hash；运行期 E 单批计划需独立核对与它的派生关系。
- 绑定有序批次范围、AutoBot-only、writer/checker/全套代码、配置、冻结样本/A 目标、scheduler config/endpoint、路径、逻辑额度/预占额度。缺批准/false/错 hash/越界批次及隔离→生产混用均写前拒绝。
- 模板授权仍 false。合成 true 批准仅在临时测试夹具中，不留可执行批准文件，夹具本身也不能通过固定 formal-plan hash 门控。
- 原生 AutoBot 预处理、fileobj、Quota、C 账本事务和 HELD 处理未变；源码非回归核对通过。checker 仅新增显式生产产物只读模式，身份核验函数未变。没有重做不受影响的 H5/前向测试。

接口与 D 最小接合步骤：`INTERFACE_CONTRACT.md`。本任务未编辑 D/C。D 需保存计费后的单批 request、透传同一批准、绑定本版代码与 checker/template；最终 D 计划固定后，**仍须用户另行批准**。

| 关键产物 | 完整 SHA256 |
|---|---|
| code/run_dynamic_autobot_sample.py | 5139a1c87e1457383bb0391b14f667817acc050cdccd7f571373a6685d9d7d1f |
| code/external_approval_contract.py | e580c43c98dbc63d4a1b91e117206053a499b2b45caa438080cd95dc4d7c23bc |
| code/corrected_target_gate.py | dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f |
| config/runtime_production.template.json | 1835d400c84e6cd44194b7b59d1837fd7b64361e258ac21c94d71c6631e5e9b3 |
| config/D_EXTERNAL_APPROVAL.template.json | 3edafe8beb0f3022c81c81d770d0a2322b785cc3095becc844eec3d9246fe26b |
| tests/test_external_approval.py | 598bf881168d00ae4f553e8245c99775881a6e5a22d4d441b46399aa7ce83d7f |

测试结果：`outputs/LOCAL_TEST_RESULT.json`。旧入口改动补丁：`ENTRY_DELTA_FROM_V012.patch`；新增批准模块在 code 中。全部代码 hash 见 HANDOFF，完整交付清单见 SHA256SUMS.txt。

此前真实 E2E 依据是 D `task_D_v0_26_actual_adapters/HANDOFF.json` 与 reports/REPORT.md，非本次重新执行：两微批 42/36，4 场景，native fileobj H5 通过。E v0.12 与所有旧版本保留。

剩余项状态：**PENDING**——D 最终计划接合/固定与外部用户批准，非拒绝、非执行结果不确定。本机实现与正反例已完成；生产续跑、WF、全量 H5、训练均未授权。
