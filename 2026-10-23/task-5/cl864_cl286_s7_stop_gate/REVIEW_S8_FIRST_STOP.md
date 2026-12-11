# S8 首次停止：错误定位与接收状态
Tier 1 - 把检查器异常记为完整通过会误判恢复证据；保留原始结果并保持验收未完成。
Action: none
Written: 2026-12-01 23:45
Release: cl635_skills_release_active；research-core 当前版本直接读取，沿用 S8 的科学范围。[C01]

结论：已核实核验器索引了持久应答不存在的 run_id；本记录接受这一错误定位，不签发新的远端执行授权，也不将 S8 全部检查升级为独立验收通过。[C02][C03][C04]

| 项目 | 已读来源 | 结论 |
|---|---|---|
| 交付身份 | 原报告全文及相邻回执 | 当前报告摘要匹配回执；回执仍为 REFUSE，两项源码路径拒绝和两处标签问题均真实存在。[C02] |
| 首次失败 | F4a.stderr、完整 f4_predicates.py、FIRST_FAILURE_DIAGNOSIS | 失败位于对 durable record 应用四字段 ID；不是候选返回的 KeyError。[C03][C04] |
| 原生记录生产 | 候选 run_truth_stage 函数全文、保存 witness | 原函数的 identity 只有 freeze/bindings，写入持久应答时增加 role/acknowledgement；原始 witness 的 A1、A2 符合该结构。[C03][C05] |
| 运行到达状态 | 原始 witness_g1.stdout | 第一代 capacity_refused，spawn 为 A1/A2，两者 completed 且各一开一关，应答序号 3/4；A3 的七类证据为空。退出观察 pid/group/starter 均为 false。这些是执行时保存的观察，不是审查方当前服务器查询。[C05] |
| 当前文件身份 | CLOSEOUT 清单及逐项重新哈希 | 41 个候选和 21 个本地续作固定输入重新哈希匹配；旧目录保全数量在本记录中仅沿用执行方陈述，没有将其独立重新验收。[C02][C06] |
| 其余本地检查、全会话审计 | 本报告的各项披露 | 未在本次错误定位中独立签收全部结果；完整 F4、后续代际、主模块见证仍不能记为通过。[C02] |

此前 S8 继承了这个检查器；我在前次审查中未发现持久应答与四字段身份元组不一致，这是前次审查遗漏。[C01][C04]
修正方向是按各记录真实结构保留完整身份链，而不是删除 run_id/mode 的全局检查；信封和传输应答仍承担运行身份，持久应答应核对其实际身份字段、角色、完整 acknowledgement 及摘要关联。须先用保存的第一代输出检验修正，并有单字段破坏反例，才能评价其是否保持原属性。本段为审查意见，不是运行派发。[C03][C04][C05]
报告门禁的路径拒绝针对源码文件名，不等于发现访问了真实标签；它也不能作为跳过源码绑定的理由。原报告与首次回执应保留，任何修订另存并如实记录证据来源。[C02]
已读角色：报告/回执全文、诊断全文、核验器全文、原生生产函数全文、原始见证完整结构；其余 S8 全部工具与全会话活动没有在本记录中声称闭合。真实标签、正式日志、封存判断未读，未连接服务器。[N01]

```claims
C01 | sha | T5\cl864_cl286_s7_stop_gate\SUPPLEMENT_CL849_S8_GUARD_AND_PREPARED_RESUME_r4.md | a10206afdcc15be094b909666c7e2837b722a95d896925155933e89e3a9da83a
C02 | sha | T5\cl286_noise_controls_execution\c849\s8_f4_01\REPORT_CL849_S8_GUARD_PASS_F4_ACK_STOP.md | 91b864799e8b32f8087a78c292db2e8aa9c94f3ae263a303a5161e70dedc251a
C03 | sha | T5\cl286_noise_controls_execution\c849\s8_f4_01\records\FIRST_FAILURE_DIAGNOSIS.json | 849b46c1a4a6a2088047208c55b1331e64cb53d983b15223f6655a4a57d04b82
C04 | line | T5\cl286_noise_controls_execution\c849\s8_f4_01\f4_predicates.py | 58 | contains "require(all(dur[k]==t[k] for k in ID)"
C05 | sha | T5\cl286_noise_controls_execution\c849F4aS8\records\witness_g1.stdout.txt | 4f39a1853de814f694cdf84d75f36aa84129ea565b8cc60cb8ba12d1114a9a8d
C06 | sha | T5\cl286_noise_controls_execution\c849\s8_f4_01\records\CLOSEOUT.json | 250f65d8ab9e069642ce9bb4f1f400d99a2d8dd0f6dcc12c28f12123203a5876
N01 | nocode | Explicit reading and review limits, no new run authorization or complete S8 acceptance
```
