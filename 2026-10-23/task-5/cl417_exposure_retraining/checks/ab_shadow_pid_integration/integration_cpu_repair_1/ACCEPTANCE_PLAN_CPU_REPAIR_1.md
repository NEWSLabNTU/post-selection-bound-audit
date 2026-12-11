# CL417 CPU 第 1/2 次修补跑前验收

来源为 SHA `3a8fedbce44f39d8bb302de8dd686bd5c306e218fcc93c92c54602d31f8c6eab` 的负责人派发。只修合成客户端、外层 runner 和打包。客户端 SHA `fe6bf1403eb68526d79f7cc7c12370d74fa2296e7e91ff6b500ecf7d6a4c5207`，runner 片段 SHA `0bcffb26bbcf05f76cc3e633240c9bd1d5df7a5e9c9a9ac1fb58ec89cb5496b0`，生成器 SHA `c8f4d0b1115fa68bd679d2067bab571ff21a68d33cd921f0287f124bf8bcd69a`，同一判定及实际 runner 合同核对器 SHA `0c472e1ae55a317ff9031545f1049de0df9e37486f49f245a511158e692a5a04`。固定本计划和这些脚本，派生后再固定新 runner、准备书和实请求。原 #2870 及其判据保持原样。

| 性质 | 正例及依据 | 单项失配须拒绝或得到的状态 |
|---|---|---|
| 有效私有 `/proc` | fd 打开真实目录。fdinfo `mnt_id` 在同视角 mountinfo 唯一识别类型 `proc`、挂载点 `/proc`。单条与叠加记录的有效条件分别正验。原始行、实际 fdinfo 和旧行数、旧类型均先报告。 | 仅改有效类型、fd ID 不明、fd ID 不存在、重复 ID 或匹配行挂载点不同，各不得通过。 |
| 先保实测、保 stdout 合同 | 真实客户端的 `main` 在本机替身 Linux 操作数上生成一条成功 stdout JSON，将过程事件放置 stderr，同一 runner 按原 `json.loads` 合同消费并对照身份。 | 仅改 fd ID 令客户端失败，stderr 保留有效/无效操作数和已绑定出生，stdout 空。用相同实际格式喂超时路径，仍保留完整原流与已确认的出生。 |
| 现场限字段及同一隔离 | 对照宿主、PID 1、ready 及私有客户端 pid/mnt/net 与 `/proc/self`，broker hello 只含白名单，外部同 UID peer 拒绝。通过后独立完成 cgroup、门锁设备/inode、CPU 模式拒绝 GPU rows。 | 仅改一项 namespace、cgroup、字段集或 gate inode 则失败。隔离不全则相关项精确 `NOT_RUN`，宿主关停与读回仍走原路径。CPU rows 拒绝后还需同 broker hello 成功。 |
| 消费为零与收束 | 原 r3 witness、controller、PID 1 及客户端以当轮真实出生为据。保留原子发布拒重、启动锁 hold、socket 拒接及 host view 两次 PID 目录缺失。 | 出生缺失、重用、退出/回执不清则 UNKNOWN。保留原始 stdout/stderr 与 meta，禁止重发。 |
| 绑定边界 | 按 #2870 原字节复用七个角色、首查 GPU、主机账户身份及通用包装器。CPU 新档严格位于 `cl417-ab-rehearsal-cpu-fix1`，已存在的父目录只核。90 秒准备、150 秒远端、175 秒 SSH。 | 角色的任何一字节改动、父目录不存在/身份失配或新根已占用，即停止依赖项；全程无第 2 次请求、无 watcher 或 GPU 启动。 |

本机测试只替换具体 Linux 测量操作数，运行实际客户端 `main` 和 runner 解析步骤。只发送固定请求一次，限制常规文件总预算按本轮实际内容重算。无额外现场实验。第 2 次留统筹另行决定。
