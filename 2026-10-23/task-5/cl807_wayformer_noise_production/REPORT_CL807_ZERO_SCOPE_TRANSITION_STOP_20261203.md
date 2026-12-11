# CL807 零幅演练通过后切换全量范围的守卫停步记录

Tier 2 - 错把五窗结果当作全量门通过会启动缺少准入的正幅前向。保留两次退出记录、五窗回执与完整 CPU 回执，待处理 GPU 作用域切换后接续。
Action: none

## 1 已通过的范围

本次 CPU 重跑以退出码 0 结束，2,915 窗和 29,150 个窗、方法与幅度组合完成。九份全量 CPU 门回执核验通过，五窗 CPU 回执另列。[C01]

继续指令后，先只读确认第三颗完成 150 轮、无其他登记训练在跑，CL788 的证书、四窗抽验、compare 与 access_check 已完成。GPU0 可用 40,443 MiB，任务盘余量约 2.88 TB。[C02]

补齐环境后的零幅运行取得五窗 R/V 两份 pass 回执。R 覆盖 7,409 行、61 批，最大轨迹坐标差为 0.0000152587890625 m，Top-1 改变数 0。V 覆盖 7,540 动作。GPU 回执状态为 pass，实测分配峰值约 21.33 GiB、保留峰值约 25.99 GiB。[C03][C04]

## 2 两次启动及环境自修

第一次零幅启动在模型加载前因启动器漏设 CUBLAS_WORKSPACE_CONFIG=:4096:8 而退出。原始 stderr、退出码和摘要保留。按 r4 的环境自修授权，另存启动器 r2，补齐 CUDA 确定性环境和种子环境，日志目录改用 zero_exec_02。原代码包、绑定、窗集和判据沿用，差异保留在本机。[C05][C06][C07][C08]

第二次启动的 Python 进程为 3449555。演练范围在台北时间 17:15:01 结束并留下 GPU pass 回执。约 0.2 秒后进入生产范围的准入，随后在 GPU 占用检查中拒绝，退出文件时间为 17:15:07.272，退出码 1。保存了原始 stdout、stderr、前后准入记录和摘要。[C04]

## 3 原因与证据的限度

原零幅入口在同一进程中遍历 rehearsal 和 production 两个范围，每个范围各开一次 gpu_context。with 退出后调用者的 adapter 和 forward 变量仍在当前函数中，上一个对象的引用会跨到下一次入场。gpu_context 在 yield 后未执行模型或 CUDA 上下文释放。占用检查会对卡上的任意计算进程拒绝，其中包含当前进程。GPURehearsal 的退出逻辑写回执并结束监视线程。[C09][C10][C11][C12][C13][C14]

因此，自身 CUDA 占用触发下一次入场拒绝是当前代码和时序支持的解释。拒绝瞬间的 compute-app 行没有被原守卫保存，尚不能把具体命中 PID 写成已实测。运行前和退出后，保存的 GPU0 查询均无其他计算进程；第二范围的准入记录中 certificate_processes 为空，第三颗训练已结束。[C02][C04]

这个拒绝发生在全量 R/V 前向开始之前。当前五窗 R/V 回执存在，两份全量 R/V 回执不存在。CPU 全量回执保持原状，正幅演练、B10 和全账本名次检查仍待完成。[C01][C04]

## 4 接续所需处置

核对纪律 A.6 要求守卫拒绝后先查明原因并停下报告。r4 第 5 节允许环境自修，同时禁止修改检查让结果通过。环境缺项已按授权修正；现在涉及原 GPU 入口的模型生命周期及入场边界，若改为复用一个 GPU 上下文覆盖两个范围，或让两个范围在独立进程里顺次执行，需要产生新候选及新摘要绑定。请对这项接续方式给出裁定，现有数值、范围和失败记录保留。[C06][C15][C09][C10]

## 5 前提和审计

前提文件为 CPU 完整回执、GPU 启动前核对、两次 GPU 原始输出、五窗 R/V 回执，以及决定资源生命周期和占用判定的代码。原始服务器记录为本机包装器第 1927–1936 号，读取路径局限于本任务和已经绑定的证书结果。[C01][C02][C03][C04][C09][C11]

会话扫描定位本轮继续指令的第 26 行，至第 1936 号输出的第 181 行，共 21 次父层调用，进程信号和删除移动命中为 0，文件名枚举限于本任务 records。扫描初次指向旧会话文件，因未找到当前用户消息而失败；改用本聊天当前分段文件后成功，扫描器内容和规则均未改。[C16][C17]

## 证据声明

```claims
C01 | sha | cl471_wayformer_training/remote/ssh142_log/1926_10.2.15.142/stdout.txt | fa93b53e84bbf19774c71ecb987f312bd559b99dcb9dbdc414fd864a42a0a301
C02 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_PREFLIGHT_20261203_RAW.txt | c5a3e28ec0f46550db4ad2fa774481ea3ed855c2b7a27cff1a672aee93b9b5b6
C03 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_R2_STATUS_02_20261203_RAW.txt | 7e2846906665c2aef6d047f006c58a0be5b3b65b6445f64f39493f5ae7bdae5e
C04 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_STOP_DIAGNOSIS_20261203_RAW.txt | 1fef2c992e6649fbf2090e08349df6ddbaf424a89754a2f5a2aeaaf3a16b1a32
C05 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_STATUS_04_20261203_RAW.txt | 6e9196bbd4e60d8f9fe7ee1f945bfa6e7c33de98b44cc39bfebcd93b296535a4
C06 | line | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 105 | contains "环境、路径、传输"
C07 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_LAUNCH_R1_TO_R2.diff | f9fef4b1cb47c82fa195a999c3d0ce9d87f5ff9826ba5df0ae6abd9c09fd9aa5
C08 | exec | cl807_wayformer_noise_production/records/start_cl807_s4_zero_r2_142.sh | 19904c832ae7abcf9a94558dd9865a2a6682977f5d204f5555f1fada22214477
C09 | line | cl807_wayformer_noise_production/code/run_cl807.py | 193 | contains "for scope in ('rehearsal', 'production'):"
C10 | line | cl807_wayformer_noise_production/code/run_cl807.py | 203 | contains "with self.gpu_context('zero_' + scope)"
C11 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 54 | contains "if any(row['uuid'] in (MIG_PARENT, MIG_UUID) for row in apps):"
C12 | line | cl807_wayformer_noise_production/code/run_cl807.py | 188 | contains "yield adapter, monitor.measure"
C13 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 221 | contains "self.write_receipt('pass')"
C14 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C15 | line | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "先查清它为什么拒绝"
C16 | sha | cl807_wayformer_noise_production/records/CL807_ZERO_STOP_SCAN_R2_20261203_RAW.txt | 1a4c9fe898b1597c0a7ea8fffffe92430404700e091c8e47fa36c35d793b5eb0
C17 | exec | cl807_wayformer_noise_production/records/scan_cl807_zero_stop_20261203.py | bb235ac0c162f832d1efd0d93f3ee98caca6a3a070eb4f3d302df2e3576723e4
```
