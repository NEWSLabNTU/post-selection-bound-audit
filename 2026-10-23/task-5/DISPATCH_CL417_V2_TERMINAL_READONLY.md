# CL417 v2 终态核实与候选证据移交
Tier 1 - 误认终态会影响后续裁定；以原件和运行身份复核。
Action: read-only

在 241 对原 M_X v2 做一次定向只读核验。先从原会话已绑定的启动回执核主机、账户、部署路径和运行身份。优先采用已取回且身份可证的完整终态原件；若无，通过既定 SSH 记录包装器只读查看对应 mx_r2/code/job/terminal.json，按原纪律保存本地请求和原输出。核普通文件、严格 JSON、state 和 result.terminal_state 原值，以及最新已绑定探测的 job、entry 状态及时间。双字段标准依 W4 [C01]。如身份、文件类型、路径、传输或解析无法核实，列出缺项；禁止搜索其他部署目录或按步数推算。输出分别报告终态证据与生产 HOLD。保留既有 poll4 和原事件流程，核对 terminal=present 后的静默等待及报告安排是否已落实，避免重复建等待器 [C02]。

同一回报附 A/B/C 三行本地证据索引：各列已有材料、实际版本、未核条件、卡住 v3 或 M_Y 哪一步。直接读已点名的 v5r3 交付 [C03]；A/B 属 v3，C 属 M_Y。缺现场证据就登记。此轮没有 GPU 演练、部署、写授权、启动、续跑、评分或远端写入。无需重做完整 WALK 或查询 Claude API。回报后交统筹核版本与下一次裁定。
```claims
C01 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C02 | sha | cl574_cl417_my_prelaunch/RULING_CL417_STEP4_PRESEND_QUERY.md | f406950a0d3613e4215e1d13d999652358fae3dc63e65bbfbc3f7b342aa04b1c
C03 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md | 22213049b0f9dfc12d9ca3b1d6ebf4b2c8512def6a84841e628bbdf63dd44d1e
```