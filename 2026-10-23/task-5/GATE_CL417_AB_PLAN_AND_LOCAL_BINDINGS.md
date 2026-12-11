# CL417 A/B 方案接收与本地准备
Tier 1 - 影子包与候选映射错误会使演练失去证明力，本轮仍可修订。
Action: none

接受 r2 作为演练设计、输入清单作为候选基线 [C01][C02]。A1 至 A4、B1 至 B3 均未现场验收。保留既有错卡与 CPU 证据。一次尝试从独占建立 attempt_started.json 起算。设备不同导致 A 不可证时如实标记，禁止用 B 的通过替代 A。
下一交付为本地复审包。按输入清单逐个使用点名的非保护文件，另建 cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings 保存影子配置及生成说明、候选差异、合成夹具、检查器与离线正反例，列出实际路径、摘要、输入身份及启动前的证据计划。保留真实训练程序字节和生产保护条件；不能在本地验证的动态绑定单列。时间与磁盘分别列阶段预算和退出余量。6 GiB 是写入预算，候选 start 另按输出所在文件系统的可用空间判定 [C01][C02]。若正式时段或场地未知，继续不依赖设备的部分，汇总需要实验室提供的最小信息与未证条件。禁止从根目录搜索、访问生产数据、改原件或创建尝试标志。此轮不预约、不向服务器发请求、不占卡、不运行具有部署或启动能力的入口。沿用既有监控，C 留在 M_Y 节点。现场执行及生产放行均需另行裁定。
```claims
C01 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C02 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/INPUTS_CL417_V3_AB_REHEARSAL.md | 6a9d3468e9d6659bfdd14bcff1cad4178cb7ab37d41ba0147cc49e586b3a7b86
```