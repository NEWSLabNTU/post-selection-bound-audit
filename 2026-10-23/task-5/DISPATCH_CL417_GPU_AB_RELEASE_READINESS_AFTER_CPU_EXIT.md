# CL417：将 CPU 退出见证纳入单次 GPU A/B 放行材料
Tier 1 - 本轮更新证据与送审材料，误把替身结果当成真实 GPU 验收会导致错误启动。
Action: none

统筹已核 CPU 断线与受控退出回执，第二连接确认本次六个进程均 gone [C01]。关闭该 CPU 替身待办，沿用 241 loader 验收 [C05]。请交付更新后的决策包，将旧包 [C02]、工程收尾 [C03] 和未签授权草稿 [C04] 对齐到实际拟用版本。原件保持原样。

1. 把 C01 的启动、真实断线后同树存活、受控退出、独立读回及各自适用范围写入 WALK/EVIDENCE 或其修订补充。沿实际影子启动路径逐层对照：已验证的私有 PID 1 与监督者怎样承接 watcher/start、分离 job、entry 和 workers；谁在断线后触发停止、按什么身份判断无残留。异常或回执不明保全现场，不重发。列明 CPU→GPU 的剩余差异：实际 CUDA PID/UUID 绑定及退出后的 GPU 进程核查在获准演练内取证。不能因 CPU 通过就把尚未接入的监督代码写成已部署，也不要再将整个退出能力笼统列作未知。
2. 对 A1–A4、B1–B3 逐项列性质、对应原件、版本、既有证据及下一取证时点，区分已闭合、启动前必备、尝试内观测三类。按修订的索引/BDF/UUID/PID 判定器核实际调用及观察器版本。逐件核真实模型夹具、影子根与 POSIX 索引、应用与素材接受依据、job/payload、site lock、启动包装器、停止与独立读回脚本。沿用单次演练批准与素材接受分开的口径，不新增第三方签名要求。可在本地完成的非授权文件直接生成并附摘要；需现场落位或负责人签认才确定的字节写出依赖顺序，不能用占位摘要报过关。
3. 提交一页负责人决策：能否批准下一项精确动作，若能列入口、SHA、运行身份、单次消费点、时间/空间、动态卡门、退出预算与 UNKNOWN 处置；若暂不能，逐项指明实质缺件、原因和最小解除动作。如果只差影子根落位，单列最小准备权限与写入范围，不捆绑 GPU 启动。既定共享调度，无需预约。为运行中才能观测的结果预留检查，不能要求其在启动前已经通过 [C02][C03]。

本轮只在新目录 cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit 编写材料及做本地静态、离线核对，按纪律先冻结验收计划。输入限本派发点名原件、其精确引用和同一 CPU execution_records 内点名的本次请求回执。不从项目根递归查找，不读保护数据，缺路径记缺口并继续独立项。不写远端、签署授权、创建有效启动许可或尝试标志，不重复 CPU 行为测试或运行 GPU 入口。保持 poll4；M_Y 的 C 仍属独立节点。本次不改变科学判据及生产 HOLD。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/disposition.json | ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b
C02 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_CL417_241_GPU_AB_REVIEW.md | aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a
C03 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1
C04 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md | e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0
C05 | sha | GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md | 2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662
```