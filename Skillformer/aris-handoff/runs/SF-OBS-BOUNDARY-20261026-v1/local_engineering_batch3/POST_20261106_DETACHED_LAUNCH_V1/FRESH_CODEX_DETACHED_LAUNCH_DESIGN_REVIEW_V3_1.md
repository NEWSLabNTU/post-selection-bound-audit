# 脱离式 launch 与 readback V3 + V3.1 · 独立设计复审

**VERDICT: BLOCK。** V3.1 关闭了 watchdog 误杀自身的原阻断。进程实例绑定和 watchdog 撤销条件仍有两项阻断。按派发停在设计复审，交 Claude 修订。

审查者为 fresh OpenAI Codex 子智能体 `/root/raw_detached_design_v3_1_review`，未继承作者或执行会话。派发参数为 GPT-6-Astra / high，实际 served-model 与 effort 未获独立核验。相对设计作者 Claude Opus 5.5（Anthropic）为 cross-family，相对 Codex 执行者为 same-family provisional。执行会话整理归档，结论只覆盖设计。

| 已核验文件 | SHA-256 |
|---|---|
| `DETACHED_LAUNCH_AND_READBACK_DESIGN_V3_1_DELTA.md` | `4551d642612ed0a69af613735a12a458bd0ab9dd00897069c9a173c2cb5f0f05` |
| `DETACHED_LAUNCH_AND_READBACK_DESIGN_V3.md` | `db1dbc4158a2f63dcfe349bb5a8626842481ae2e303016e35644387b9a7d466d` |
| `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V3.md` | `384292d689e8bdee78203d327af2235c21847bca0badbdb1658bc96a9a495d7d` |

## Blocking

1. **发送信号还未绑定到已认证的进程实例。** V3.1 第 14 行规定发信号前复读 `/proc/<pid>/stat` 的 starttime，并将一致作为 PID 复用时不会误杀的依据。目标仍可能在最后一次检查后退出，其数字 PID 在信号发送前被另一个进程复用。须规定信号作用于不会重新指向其他实例的已认证进程引用，或提供等效、可证明的生命周期保证。具体 API 可由实现决定。测试须覆盖最后一次身份检查通过之后、信号发送之前的退出和复用。
2. **watchdog 可在独立复扫仍有未知状态时撤销。** V3.1 第 27 行明确监督进程遇到 unreadable 时不通知，但第 28 行允许 watchdog 自己复扫只要「除监督进程以外命中为 0」便写 `NOT_NEEDED` 并退出。这次复扫还须有 0 unreadable 和 0 未解决的身份认证失败。早先的监督进程扫描不能证明新出现的未知条目与本任务无关。证据不足时须拒绝撤销并继续既定硬时限路径。后续 readback 的 `UNRESOLVED` 能保留占用，无法恢复已经退出的 watchdog。测试须覆盖监督进程此前已确认清场、watchdog 复扫零命中但仍有未知状态的反例。

## 前审逐项对照

| 项目 | 结论 |
|---|---|
| B5 · watchdog 自我例外 | 设计层关闭。TERM、KILL 和复扫一致排除自身，写证据后退出。独立 readback 的最终扫描包含 watchdog。 |
| B5 · 正常结束仍留孤儿 worker | 部分关闭。已识别的孤儿有清场路径，监督进程清场未证实时保留 watchdog。watchdog 自己撤销时的未知状态仍是阻断 2。 |
| 旧 raw 版本出处 | 已修正为 runner v6 内嵌 remote v6，后者设置了 task-root HOME/TMPDIR。保留本地 SSH stderr 与远端任务 stderr 的区别及历史 unknown 字段。 |
| 运行时代码闭包 | 设计层满足。保留 boundary v5 的确切 SHA 并加入 v6，保留旧文件字节和 codec producer 证据。具体清单仍需实现验收。 |
| 数据授权、raw 范围和 U | 设计层满足。原样传递已验真的 `scope["data"]` 和 `scope["hashes"]`，诊断开关仅用于本次 raw。诊断结果不进入 U，正式 raw 另行决定和批准。 |
| `/proc` 读取范围 | 设计层满足。每次 readback 批准须明列判断性读取本账号所有进程的 environ，非命中内容不回传、不保存。 |
| 进程实例和有界清场测试 | 尚未满足。已增加类别，仍须覆盖阻断 1 的具体竞态和阻断 2 的撤销反例。 |
| B1、B3 及继承的 B2、B4 | 环境 marker、占用保留、stage 单一 startup 创建者、独立 readback 和历史证据保护未见回退。 |

非阻断实现要求是将复扫次数、每轮耗时和写证据的预算纳入同一个 `origin/remote_hard`。`UNVERIFIED` 应准确表示清场未获证明。

本轮只做本地只读审查及本记录归档，未开始实现或 WSL 测试。真实 policy 前后 SHA-256 为 `3906a2b9139df5087bcfedb8b5f81a04d422ea17edede6e4d21a3e05c9364bf7`，hold 继续有效，U 未冻结。
