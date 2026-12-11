# 全调用链生产模式门禁：一次汇总（仅本机源码审阅）

当前待接点都列在这里；无服务器连接、无新转换/H5。对应 E v0.12、C v1.8、D v0.26，D 修改只落新 v0.27。

| 位置 | 当前事实 | 处理所有者 / 最小动作 |
|---|---|---|
| E `run_dynamic_autobot_sample.execute` | 只接受 REAL_SNAPSHOT_ISOLATION；ledger/socket/output 必须位于 isolation tree | E：按 D_EXTERNAL_APPROVAL_CONTRACT 接正式 PRODUCTION 外部批准与精确生产路径 |
| E 同文件生成 `check_plan` | 硬编码 `mode=REAL_SNAPSHOT_ISOLATION` | E：生产 writer 必须把真实模式和同一个 d_execution 绑定交给只读 checker，不能伪称隔离 |
| E `corrected_target_gate.py` 的 CLI main | 仅允许 SYNTHETIC_ISOLATION、REAL_SNAPSHOT_ISOLATION，否则 `production mode is not authorized` | E：同步补真实生产只读 checker 的 mode/provenance 绑定；保留 synthetic target table 仅合成的约束。不能只改 writer 后让 checker 成为第二处未接门禁 |
| E `frozen_sample_expectations`、共享 sizing、adapter | 无另一套 production/isolation 模式拒绝；目标从冻结 A 算，原生 H5 自身保持配额边界 | 不需额外规则 |
| D e_writer_adapter | 先前从 E 隔离模板继承 mode；未传 D 外部批准/admission | D：增加同一 d_execution；按 D mode 明确生产/隔离模式；核对 E 回执 provenance |
| D initial preflight | 原先先预占日志再跑完整只读前置 | D：前置证据先存内存，通过后才创建运行根和计费日志 |
| D runtime binding | tiny 已有 c-bound；生产须从 A member/timestamp 映射真实 SDK 161→81，sqlite mode=ro 且显式 close | 路径已存在，不重做资格；无记录缺口时运行期只读绑定 |
| D 正式容量 | 旧 v0.25 H5 预占是成本估计，缺 index capacity | D：E limits_for 输出为唯一 writer operation cap；C index logical cap 由现有指数开销上界给出，超出失败停；scene 先前 2×分层容量政策不改 |
| C RecordingDispatcher | PRODUCTION 支持已存在，但要求 plan authorization.production/continuation true | D：只有核验外部批准后创建 C 衍生 execution view，附原计划/批准 binding；不改 C，不让待批 plan 自称获准 |
| C ledger/RPC/shared sizing | 已有服务端 v1.2 RPC 足够，无隔离限定或必要 schema 迁移 | 不重启、不升级生产调度器 |
| D exact HELD bridge | 正式实例读取原 v0.12 全行/事件/证据 hash，除此之外任何 ACTIVE/HELD 均拒绝 | 绑定原码/原配置；最终生产 admission 在隔离副本复核，不扩例外、不处理 token |
| D completed first batch | v0.26 仅逐文件 hash 验证，不应凭泛称 PASS 跳过首批 | D：明确绑定首批场景 COMMITTED/1416 身份结果与 corrected AutoBot 292/7/8 的原始证据；WF DEFERRED，不伪装共享场景全面验收 |
| D launch/resources | 单实际 CLI/单 recording worker；组件 timeout 需正式值 | D：配置真实解释器、现有 scheduler PID/start-ticks/hash、固定超时和失败退出，不启动服务，不实现并发4 |

正式 approval 仍必须由用户另批。E mode/provenance 修订交付后只做隔离授权夹具和参数接线检查，不重跑本轮已通过的四个场景/H5，不执行生产。
