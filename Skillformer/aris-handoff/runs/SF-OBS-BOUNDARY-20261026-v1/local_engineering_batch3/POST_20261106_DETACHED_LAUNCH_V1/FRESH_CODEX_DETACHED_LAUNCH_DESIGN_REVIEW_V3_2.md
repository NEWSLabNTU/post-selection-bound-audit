# 脱离式 launch 与 readback V3 + V3.1 + V3.2 · 独立设计复审

**VERDICT: PASS（设计层，0 blocking）。** 此结论不代表实现验收或服务器执行授权。

审查者为 fresh OpenAI Codex 子智能体 `/root/raw_detached_design_v3_2_review`，无继承会话。派发为 GPT-6-Astra / high，实际 served model 与 effort 未获独立核验。相对 Claude Opus 5.5（Anthropic）设计作者为 cross-family，相对 Codex 执行者为 same-family provisional。执行会话整理归档。

| 已核验文件 | SHA-256 |
|---|---|
| V3 | `db1dbc4158a2f63dcfe349bb5a8626842481ae2e303016e35644387b9a7d466d` |
| V3.1 delta | `4551d642612ed0a69af613735a12a458bd0ab9dd00897069c9a173c2cb5f0f05` |
| V3.2 delta | `b6a23288f367f3dd442543bffd033455a61471094992fe419afcfb6aa3aa22fa` |
| V3.1 复审 | `1f5a2f806dd737ba87c306f92079f68e6f2162c4e2537b7cfb52001b2cdb818c` |

- **进程实例绑定关闭。** V3.2 第 9–17 行规定先打开 pidfd，再核对 starttime 和归属，然后以同一 pidfd 发信号。无按数字 PID 发信号或 killpg 的回退。接口不可用拒绝启动。
- **证据不足仍撤销关闭。** 第 21–22 行要求 watchdog 自己复扫得到零命中、零不可读、零身份未知。任何一项非零，保留既定终止路径。截止时清场未证实为 `UNVERIFIED`，readback 保持 `UNRESOLVED` 和占用。
- **绝对预算设计满足。** 第 26–33 行沿用同一 origin，分配 TERM、KILL、最多三秒复扫、一秒写证据以及退出。正常清场仍受 child_hard 限制。
- **继承条款未见回退。** watchdog 自我例外、孤儿清场、独立 readback 最终扫描包含 watchdog、终态与零残留共同释放、传输成功与任务成功分离、历史失败记录保留、诊断限 raw、真实 loader scope 和 boundary v5 的 SHA 绑定以及 U 排除规则仍适用。

实现验收须用实际剩余时限约束扫描、发信号、写证据和退出，不可只检查常数。pidfd 前检须实际调用，测试覆盖最后身份检查后退出的 ESRCH。区分 `CLEARED` 强制终止、`NOT_NEEDED` 正常收尾、`UNVERIFIED` 未证实清场，前两者都须通过 readback 最终扫描。

审查仅本地只读。真实 policy SHA-256 为 `3906a2b9139df5087bcfedb8b5f81a04d422ea17edede6e4d21a3e05c9364bf7`，raw 旧条目保持全锁，hold、U 与科学参数不变。
