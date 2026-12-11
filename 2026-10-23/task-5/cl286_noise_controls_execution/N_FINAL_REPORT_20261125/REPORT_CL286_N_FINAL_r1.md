# CL286 全规模合成 N 演练验收报告
Tier 1 - 错误签收会误导正式阶段裁定；以原件和未核项复查恢复。
Action: none

本包提交统筹复核，不授权正式真值阶段。结论：运行结果已完成且原生比较通过；P1–P5 已据本地原件及绑定断言闭合，P6 保留证据边界和待补核项，不能将本报告视为无条件全项签收。[C01][C02]

本 r1 取代同目录初稿，补核 P2/P4/P5；初稿及首次门禁原样保留。[C16]

## 0 派发与矛盾
派发及 C01–C08 摘要逐项匹配，回执末行为 PASS；记录见 records/step0.json。没有发现派发理由与当前读取原件的直接矛盾。[C03]
delivery-gate-procedure 的本机技能文件未找到，已定向检索技能目录；该路由缺失记为未读，按明确派发继续独立的本地证据整理。本次没有 SSH、计算重跑或保护资料访问。[C04]

## 1 原计划与登记
原 ACCEPTANCE_PLAN.json 随包附上；登记信息和首次启动时间分别在 OBSERVATIONS.json 与 TIMELINE.json，登记早于首次启动。计划中的单字段反例是断言说明，不是本次新执行的故障注入。[C02][C05][C06]

## 2 P1–P6
P1：PASS。第 1 代终态 ack_timeout，回执 A1/A2/A3/B1/C1，C1 无应答；这是计划断点，不是 VPN 异常。原断言 driver 行 142；将 C1 ack 改为对象应被拒绝。[C02][C07]
P2：PASS。两个正常返回调用 attach / continue 的 observed 与 expected 逐项相等，分别为 (1, ack_timeout)、(2, completed)。[C16]
两代同一 run，第二代 completed，15 角色均完成且应答。原断言 driver 行 128 及 validate；代次改为 1 不满足终态断言。所有 controller_post 与 decision 原件及字段已列入附件，补核结果见 CLOSURE_R1.json。[C16][C02][C07][C08][C09]
P3：PASS。两个 intent 各一次；foreign authoritative content 拒绝与锁冲突拒绝分别保留，ack_rpcs 均为零。原断言 driver 行 194 附近；RPC 列表加入一项会使零 RPC 断言失败。它们是实跑反例，与计划中的反例说明分开。[C02][C07]
P4：PASS（基于原生逐切片比较及保存日志）。三个种子均为每 share 1647996 draws、NPZ 105760269 bytes、19640 positive slices、11560 nonempty P32 slices；合计 58920 slices。保存 stdout 中全部 P14_DRAWS 与 P14_EXPECTED_BYTES observed/expected 相等，行号和种子逐项记录见 CLOSURE_R1.json。[C16]
每种子期望见 RAW_EXPECTATIONS.json，原生 bytes、positive_slices、nonempty_P32_slices 见 NATIVE_RESULT.json；比较源码逐切片调用 reduce_draws，并核对 draws、NPZ 大小及有穷值。原断言 compare 行 62；draws 减一将失败。此报告不重新打开 NPZ 或重新计算。原生局限为未测大型部分临时文件清理、未模拟真正 OOM 杀进程。[C01][C10][C11]
P5：原生 formal_unchanged 为 true；最终编号依相同字节推出，未再次直接测量。P5 判定 PASS：启动前 formal journal SHA 与 formal last number 回执已提取于 CLOSURE_R1.json，初始编号 46，最终编号 46 依相同字节推出 [C16]，未打开正式访问日志。原断言 driver 行 96、241；改变一字节会违反摘要断言。[C01][C05][C07]
P6：UNKNOWN（守卫范围已审，完整现场拒绝日志未闭合）。原生 real_HDF5_opens=0 是比较输出字段，不是独立系统级打开计数；Python audit guard 拒绝 .h5/.hdf5 与正式日志路径并输出 P14_DENIED，但不能据此证明所有绕过 Python audit 的原生访问为零。准备 stderr 与完整运行守卫记录尚未逐项闭合；不以成功运行替代全部证据。原断言 common 行 31 起；后缀变为 .h5 会在 open 前拒绝。[C01][C05][C12]

## 3 时间线与退出
TIMELINE.json 保留各阶段原时间及来源。第 1 代计划断点后继续第 2 代；服务器终态、桌面成功退出与比较结果均在 OBSERVATIONS.json / NATIVE_RESULT.json 分开。长路径首次停止保存在 STOPS.json；此前恢复裁定为背景，电脑重启后恢复没有重算 A1。后来 SSH 超时不能推翻先前已取回的完成原件，本包没有现场远端读数。[C01][C02][C06][C13]

## 4 控制端清单
DECISIONS.json 与 CONTROLLER_POST.json 包含所有已枚举 invocation 顶层相应文件的路径、摘要、完整内容，可按其中 generation/action 调用字段追溯；不覆盖未发现的其他层级文件。[C08][C09]

## 5 原生结果全文
NATIVE_RESULT.json 是原件逐字附件，非重新生成的原生结果。[C01]

## 6 前提、生成与未核项
PREMISES.json 列本次直接读取输入及角色；附件由 assemble_n_final_20261125.py 从现存本地原件生成。前提变化会影响所引用结论。未读项：路由技能、全量准备 stderr/guard 日志，以及原会话其他分片。未核项影响无条件签收，建议统筹保留这些条件。[C14][C15]

## 7 工具与范围审计
SESSION_TOOL_SCAN.json 为 Codex 自有工具元数据扫描，记录 exact session 来源、行号和命令文本候选；不能把关键词命中视为实际执行，也不能把没有命中视为无破坏性行为。历史包括 VPN 断开/重连、已授权 resume；本包没有执行这些历史命令。先前诊断脚本曾出现 GBK 打印异常、SSH 超时和执行策略拒绝，原会话已记录授权重试；本次只汇集历史，不重复尝试。扫描未完成全历史语义与范围逐条签收，明确保留审计缺口。[C04]

## 8 摘要交付
SHA256SUMS.txt 覆盖本包文件（不包含清单自身）；相邻 CLAIMS 是引用完整性门禁，不替代 P1–P6 科学验收。最终判定：有条件提交，P6 与工具全历史审计仍需闭合，等待统筹签收。[C01][C02][C04]

```claims
C01 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/NATIVE_RESULT.json | eefe0dab0817918c0344048fe357dda423ed3e5c392d7a5a4722a49eb1f49ea4
C02 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/OBSERVATIONS.json | 41881cb5f864e1d0a7aa599875d724ebd7ad5ae6c0ade52918f9f41155ab0f3f
C03 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/step0.json | 4a73466298ff28aac44af9351075f3c7485d203815ac9b9b29f18aba00e940aa
C04 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/SESSION_TOOL_SCAN.json | feac62f50c08c6cadf0e9e5237ee6738a7460857ca748f9dc4534b1c2c512625
C05 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ACCEPTANCE_PLAN.json | 743fbb092a0714915519b7412b175bcd1b3eb9707d2715d58105aa35d3f90b4a
C06 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/TIMELINE.json | 4da7e69b9f3a2112337d0f1bf5fb25ace1d16e77d8b5d0331464be0a657f1914
C07 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p14_native_driver.py.numbered.txt | 14f5e87b70d773c31d7540584d3421f8c00f7f854fffdd131a8cacfabca2a7ae
C08 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/CONTROLLER_POST.json | cac778e9516962fa6055382ba282cb4f9cea173786525d65ed442825a0d0636c
C09 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/DECISIONS.json | 509afdf4e5dc2ef9e53b493bb595f7ab302c3e7eca6872ca351a201e0984a2c6
C10 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/RAW_EXPECTATIONS.json | 40c0edb32a842ba0e38b7d2330cbc49959da56486967f58ec4846a06cca2776d
C11 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p14_compare.py.numbered.txt | 03b43e81e4a11e7567f39283fe3d299505424e0b699a4f7ddae9f6ff7c31b04c
C12 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p14_common.py.numbered.txt | adf9bb1dfc450a92c69f916193e003beb4eec80a3060b58dc07a4f2c638e5ad9
C13 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/STOPS.json | 0c42258daf8cbf51defa805f24b6fd518ba4529a8f5b77ac9f34e7a7af475973
C14 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/PREMISES.json | 13c1388a8433ea072cec7978b02c825cd0d0bee270f9fa25aa0370bff383daff
C15 | sha | cl286_noise_controls_execution/assemble_n_final_20261125.py | 0e0c77cad718c02f5ba1e0449be93e4152f5e07dd3ea20fcaf5d184c2c871649
C16 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/CLOSURE_R1.json | f0c323ca98f92ae875719bd07313be0da8b5523daf97755e1a27bf0c653be550
```
