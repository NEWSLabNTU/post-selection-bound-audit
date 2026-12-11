# CL807 r4 存储准入停步记录

Tier 2 - 出错会让前向占用低于规格保留空间的磁盘，裁定写入卷后复查并从准入继续。
Action: none
写于 2026-11-30 20:55（台北时间）。派发、同摘要 PASS 回执和阶段次序裁定。[C01][C02][C03]

## 1 第 0 步

派发 SHA-256 与用户给定值和有效回执一致，69 条文件声明均复核通过。修订 04 r5 的签字绑定与 CL806 登记报告一致。负责人补充裁定明确覆盖演练，第七闸余下子项的期限为冻结前及读标签前。[C04][C05][C06][C07][C03]

## 2 142 只读预检与停点

142 的 SSH #224 在 2026-11-30 20:49:48 返回以下数据。20261006 的正式头、完成记录、末轮 checkpoint 绑定文件和历史缓存索引的摘要均匹配。正式完成标记为 2,915 窗、2,563,170 动作。第三颗训练记录为 running。[C08][C09][C10][C11][C12]

| 文件系统 | 可用字节 | 十进制容量 |
| --- | ---: | ---: |
| `/home` | 90,847,379,456 | 90.85 GB |
| `/tmp3` | 3,304,986,882,048 | 3.305 TB |

r4 第 32 行把 CL286 规格补充 01 绑定为底本。补充 01 第 15–16 行指定 DATA 位于 `/home`，开工前可用空间低于 1 TB 即停。冻结实现也在写分片前比较写入后余量与 1 TB。142 的 `/home` 低于这条线。r4 第 37 行允许替换 AutoBot 路径，CL807 的替代 DATA 卷及开工线适用路径待明确。CL788 的 `/tmp3` 工作余量属于该账本放行记录。[C13][C14][C15][C16][C17][C18][C19][C20]

独立用已存窗口计数重算，N1/N1b 每幅每版为 2,484,681 条，N2 每幅每版为 2,563,170 条。若另外两颗采用同一窗和动作域，三颗两版合计估计 150,022,728 个逻辑输入。以绑定格式中的 float32 轨迹与概率、int16 Top-1 计算，即使同批 R/S 都满足共用条件，未压缩的预测数组仍需约 **198.55 GB**。按两版分别写入约 **397.10 GB**，另计头、输入摘要、索引、分片和演练空间。这是按数组规格计算的容量估计，吞吐和实写容量留给演练测量。[C21][C12][C22][C23][C24][C25][C26]

## 3 请求裁定

请确认是否将 CL807 的 DATA 设在 `/tmp3/thsxw_wf/cl807/` 下的独立运行目录，并把 **1 TB** 停止线保留在实际写入的文件系统上。恢复后的第一次 GPU 入场还须核对证书所在卡、第三颗训练新基线和 10% 护栏。当前交付范围是第 0 步、只读资源预检和上述容量核算。生产代码、十三项门、GPU 演练与启动前材料待裁定后执行。[C16][C27][C22][C09]

## 4 原始记录与前提

| 作用 | 文件与范围 |
| --- | --- |
| 派发和登记前提 | r4、同版回执、修订签字、CL806 登记及阶段裁定的比对。[C01][C02][C04][C07][C03] |
| 停步依据 | #224 的请求、退出和 stdout，stdout 第 6–8 行记录磁盘与时间。[C28][C08][C09][C18][C19] |
| 容量证据 | 窗口计数、正式完成标记及按存储格式换算的原始结果。[C21][C12][C22] |
| 执行工具 | 预检、资源计算与会话扫描脚本。[C10][C23][C29] |

[会话扫描原件](records/CL807_CODEX_SCAN_RAW.txt)自第 7,176 行收到派发至第 7,368 行，覆盖 19 次父层调用。删除、移动和进程信号命中数为 0。写入与重定向落在本机核对脚本和原始记录。包装器的本机记录以 #224 原件补齐。扫描截点后的新增内容是本机停步报告与提交检查回执。[C30][C29][C08]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/CLAIMS_DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.txt | 996fbd8974689b3b61aa1efee41e52b04d2838f914d690be7379ef62b21c53a5
C03 | sha | cl807_wayformer_noise_production/RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md | a476bd8068ccb0124e7098b32934c12369c9076c42ca35463ee7410f97affce4
C04 | output | cl807_wayformer_noise_production/records/CL807_STEP0_RAW.txt | regex ^CL807_STEP0_IDENTITY_PASS claims=69 registration=ad45acda rehearsal_ruling=bound$ | exactly 1
C05 | exec | cl807_wayformer_noise_production/records/check_step0_cl807.py | e63b16039da7eabe353494a3d7f0fbbe7460dad16d9efcc2f2744e526f22433f
C06 | sha | cl805_wayformer_amendment_04/SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C07 | sha | cl806_push_amendment04/REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142/meta.json | e7fa7fb12e78ad7a47c6bdf7c135152e7d5e9ab3513a33afbeb7aacb70b8f726
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142/stdout.txt | f4cbee7feb16c27415683a7e5f6385d9accac7e3202e1d1ca25a049152ed4a22
C10 | exec | cl807_wayformer_noise_production/records/probe_cl807_admission_142.sh | 1b5eb297ba06ad2d868509d7154ea6e71a59fe9d54d273bfeaeb022fac94b3a1
C11 | sha | cl807_wayformer_noise_production/records/CL807_ADMISSION_142_RAW.txt | fdfc36886bb26d11b38045b122c8fc180acb0b083908ef201aa263a74ecd4432
C12 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_complete.json | 8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a
C13 | line | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 32 | contains "规格 [C13][C14]"
C14 | line | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 37 | contains "AutoBot 的路径、头与模型摘要"
C15 | line | cl286_noise_controls_execution/SUPPLEMENT_01_SPEC_CL286_v0_3.md | 15 | contains "DATA 目录放在"
C16 | line | cl286_noise_controls_execution/SUPPLEMENT_01_SPEC_CL286_v0_3.md | 16 | contains "可用空间低于 1 TB 即停下报告"
C17 | line | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 230 | contains "free - int(need_bytes) < pause"
C18 | output | cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142/stdout.txt | regex 90847379456 +100% /home$ | exactly 1
C19 | output | cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142/stdout.txt | regex 3304986882048 +44% /tmp3$ | exactly 1
C20 | line | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | 30 | contains "不少于登记的 160 GB 工作余量"
C21 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json | e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f
C22 | output | cl807_wayformer_noise_production/records/CL807_STORAGE_BUDGET_RAW.txt | regex ^CL807_STORAGE .*397099629648 | exactly 1
C23 | exec | cl807_wayformer_noise_production/records/check_storage_budget_cl807.py | aeaf7a081914f9bd69c6c00a14595fbc27eadedb11dae268705abd944a90d178
C24 | line | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 168 | contains "t[:, :, :30, :2]"
C25 | line | cl471_wayformer_training/cl787_stage_a/wfledger/adapter.py | 47 | contains "MODES, FUTURE, 5"
C26 | line | cl471_wayformer_training/cl787_stage_a/wfledger/storage.py | 70 | contains "np.savez(handle, **arrays)"
C27 | line | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 106 | contains "吞吐或磁盘估计"
C28 | sha | cl471_wayformer_training/remote/ssh142_log/0224_10.2.15.142/request.txt | a8316ea29b5da9d98f06c86cef26eb0a6590a652961968a5ba66bdb45a10e0a0
C29 | exec | cl807_wayformer_noise_production/records/scan_cl807.py | 708ff0b8c3880e93f99fcdd4102ab951ba0f14149229f20caf9dc098c9e83578
C30 | output | cl807_wayformer_noise_production/records/CL807_CODEX_SCAN_RAW.txt | regex ^User marker line 7176; snapshot through line 7368; tool calls 19$ | exactly 1
```
