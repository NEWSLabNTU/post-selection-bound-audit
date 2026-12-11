# CL807 r4 补充 03 全量 CPU 护栏停步报告

Tier 2 - 错把进度记录当作全量回执会启动未获准入的前向。保留原退出记录和五窗回执，由负责人另行裁定 CPU 恢复。
Action: none
2026-12-01，台北时间。适用 r4、补充 03 与核对纪律 v4。[C01][C02][C03]

## 0 第 0 步

补充 03 的本机摘要、收到的摘要与对应 CLAIMS 回执一致，末行 `RESULT: PASS`。另有一份不同摘要的旧 REFUSE 回执。按补充 03 从原 CPU 作业接续，CL788 自有代码目录按新范围核对。上轮停步记录保留。[C01][C04][C05]

## 1 CPU 作业停止

1. 20261006 的原 CPU 作业在 **2026-12-01 07:57:47.006** 写出退出文件，退出码 **1**。原始异常是 `CPU 10% training guard failed`。截至停止，按登记次序完成 **1,112/2,915 窗（38.1%）**，共 **11,120** 个窗、方法与幅度组合。末次生产范围进度耗时 37,159.53 秒。[C06][C07][C08][C09][C10][C11][C12]
2. 补充 03 独立基线取 21:33:12 前的 60 批，末批结束于 21:33:11.590，基线 **0.394795446 秒/批**，10% 停止线 **0.434274991 秒/批**。原进程的异常采样为 **0.440583318 秒/批**，相对其启动时基线 **0.399482359 秒/批** 升 **10.289%**。将同一触发样本与补充 03 的基线比较，升幅 **11.598%**。07:58 的独立读数中，最高滚动中位数 **0.445132683 秒/批（+12.750%）**，最新 **0.443961736 秒/批（+12.454%）**。该读数显示第三颗训练仍在运行。[C13][C14][C15][C08][C16]
3. 08:00 的只读检查确认原 shell 和 Python 进程均已结束。第 1521 号读数的任务盘可用为 **3,301,510,930,432 B**。未向原进程发信号，未重启。原 stdout、stderr 和 exit 三份字节已在本机核对保存。[C06][C07][C17][C18][C08][C10][C11][C12]

## 2 回执和接续边界

| 范围 | 已取得的证据 | 待完成 |
| --- | --- | --- |
| 五窗演练 CPU | 九份回执，50 组，T/K 各 148,704 行。[C19][C07] | GPU 的 R/V 和正幅演练仍待全量 CPU 准入。[C02] |
| 全量 CPU | 原始 stdout 中的 1,112 个窗及次序比对，守卫退出文件。[C08][C10][C12] | 九份全量回执均未生成，剩 1,803 窗尚无完成记录。[C07][C20] |
| GPU 与启动材料 | 止于 CPU 停步，零幅与正幅目标路径均未生成。[C07] | R/V、六份正幅演练、演练清单、B10、全账本名次、实测代价和正式启动材料。[C02] |

当前入口在作用域结束后才写全量门回执。停步日志记录已经核对的窗，当前入口没有从第 1,113 窗恢复计数和回执的路径。请裁定新的 CPU 恢复和准入条件。[C21][C22][C23][C07][C01]

## 3 CL788 的独立停步报告

20261006 证书在 11 月 30 日 **20:11:50.202** 已停止，比 CL807 CPU 启动早 **81 分 21.798 秒**。818 窗逐一通过原续跑校验器，覆盖 1,223,650 个动作。独立报告已过 CLAIMS。证书恢复另行把关。[C24][C25][C26]

## 4 执行记录与核对范围

- 03:33 左右一次只读查询在本机分配 SSH 记录号时碰到已有目录。包装器先建目录，随后才建立 SSH 调用。原失败输出保留，按原脚本原样重试，第 1390 号调用成功，护栏计算仍覆盖自启动以来的历史窗口。包装器和已有记录保持原字节。[C27][C28][C29]
- 07:47 观察到滚动峰值升幅达 6.85%，将只读采样间隔从约五分钟缩至约两分钟。结束的是本机等待单元。作业的退出由 142 上候选入口自身的训练护栏作出。[C30][C14][C11]
- 本机扫描从补充 03 用户消息第 8211 行至第 1522 号输出第 11446 行，覆盖 632 次父层工具调用。进程变动词法命中 8 处，其中 7 处为扫描器规则文本，1 处为上述本机等待单元。6 处删除移动命中也来自扫描器规则。另有 5 处重定向、10 处检索、22 处写入编辑。父层扫描未展开 SSH 内的子程序，按各次原包装器回执核对。任务前提不使用其他任务编号。[C30][C31]
- 第 239–243 号和各次监测读数记录其服务器时钟。第 1520–1522 号分别保存触发附近独立读数、原异常读回及本机复核所用字节。生产回执和 GPU 目录的存在性检查是第 1522 号逐项检查，原始文件复核在本机完成。[C32][C26][C33][C14][C06][C07][C34][C08]

| 角色 | 前提或用途 |
| --- | --- |
| 前提 | 第 0 步使用派发、同摘要 CLAIMS、上轮停步报告。[C01][C04][C05] |
| 前提 | 第 1 节使用原退出三件、两个基线、触发回执与任务盘读数。[C10][C11][C12][C14][C06][C13] |
| 前提 | 第 2 节使用实际回执目录检查、五窗原始回执与候选入口。[C07][C19][C21] |
| 前提 | 第 3 节使用 CL788 停步报告及其回执。[C24][C25] |
| 背景 | 06:57 的中途快照记录原进程和进度，独立计数读回器的算术在已存五窗回执上比对过九项。[C35][C36] |
| 工具 | 阶段验收计划、证据读取与本机扫描。[C37][C38][C39][C17][C34][C31] |

```claims
C01 | sha | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.md | 43d48dd0a5c11eceb9f7cd39a775a4370c2d5bfcb6252f347d8aa3ece0831915
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl807_wayformer_noise_production/CLAIMS_SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.txt | 5254e8a52363a2fe7e6117664562eb49e5fd6be6cf282f4c0789caca32ea9288
C05 | sha | cl807_wayformer_noise_production/REPORT_CL807_SCOPE_STOP_20261130_r3.md | 9bb2dbcce6e96624f4fd0a8566d3aca30f064586cc1359a954061f96231c0e3e
C06 | sha | cl807_wayformer_noise_production/records/CL807_S3_CPU_TERMINAL_17_RAW.txt | 9d88aa8e68185b2c591828106a5a53dc53b8ebc9b41e0491d62a1b00ac488e32
C07 | sha | cl807_wayformer_noise_production/records/CL807_S3_CPU_STOP_SOURCE_142_RAW.txt | e4c8ee9b4e5c670559e455d5c31e85751cd98d45ba4563591d6bc00d2fbc6339
C08 | sha | cl807_wayformer_noise_production/records/CL807_S3_CPU_STOP_LOCAL_VERIFIED_RAW.txt | 2d151ae9ec232b2a63692c22906a4dc1c93fa9a774f6bc03f0f71701c86b2812
C09 | output | cl807_wayformer_noise_production/records/CL807_S3_CPU_STOP_LOCAL_VERIFIED_RAW.txt | regex ^CL807_S3_CPU_STOP_VERIFIED .*"expected_windows": 2915, "groups": 11120, .*"windows": 1112 | exactly 1
C10 | sha | cl807_wayformer_noise_production/records/cl807_s3_cpu_stop_original/stdout.txt | baba897a1233c49d60e64ad9473cbee943c2a501ec53a4e7071870ded409552f
C11 | sha | cl807_wayformer_noise_production/records/cl807_s3_cpu_stop_original/stderr.txt | 79757bb8513cd62d3a8d8013e9282d3937b77240a7ee95579d5f1ed8113dc661
C12 | sha | cl807_wayformer_noise_production/records/cl807_s3_cpu_stop_original/exit.txt | 4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865
C13 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_01_RAW.txt | a5d63933156bd438c9995ae10e294a9ca9d89f026d555013bae23cdaf2f6a25f
C14 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_119_RAW.txt | ddd6689da872ca8f7df712f3da7e4fd7643da1de8e18a803455a0aefd969f296
C15 | output | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_119_RAW.txt | regex ^CL807_S3_GUARD_PEAK .*"ratio": 1\.1275020699033345 | exactly 1
C16 | sha | cl807_wayformer_noise_production/code/cl807_gpu_admission.py | 2c11185d75f614c75baf27c9677149b8be6102068d242529fb684442b6b19a7b
C17 | sha | cl807_wayformer_noise_production/records/read_cl807_s3_cpu_stop_source_142.sh | 703031e924f0845171746f1d20d3f7fcd10a298c6f89e776c0a979edaa20da3e
C18 | sha | cl471_wayformer_training/remote/ssh142_log/1522_10.2.15.142/meta.json | 91d3deb0be3d4a34816d1b85868c37d1026e2ce84846ec92d3609958e4538697
C19 | sha | cl807_wayformer_noise_production/records/CL807_CPU_RECEIPTS_142_RAW.txt | 16f679d093fbbf765fe91a9e9ab32b561c0716fe86a9a2cf14ba3116bf344388
C20 | output | cl807_wayformer_noise_production/records/CL807_S3_CPU_STOP_SOURCE_142_RAW.txt | regex ^CL807_S3_STOP_SOURCE .*"production": \[\] | exactly 1
C21 | sha | cl807_wayformer_noise_production/code/run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
C22 | line | cl807_wayformer_noise_production/code/run_cl807.py | 142 | contains "groups, pseudo, windows = 0, 0, 0"
C23 | line | cl807_wayformer_noise_production/code/run_cl807.py | 166 | contains "self.gate('P', dict(zero), scope)"
C24 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C25 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.txt | e3d4f8ceecc0b55941db68f73e1b7c2c93bba8c65f2b5096ed2c938b39aeb0e7
C26 | sha | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | 61233a80fd0fa2f43137148d36d7d395480e2f432d67153ebda3d55738222d11
C27 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_63_RAW.txt | 2759da0e09c7ebca0b8a858386394f394176f6234c3dd6b94d9897893aac78f0
C28 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_64_RAW.txt | c2a144da4204e37b42c4d9688b6ed1ae6f4dfb3cf029257e2f9ec1c11841a01c
C29 | sha | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C30 | sha | cl807_wayformer_noise_production/records/CL807_S3_FULL_SCAN_RAW.txt | ea623e928c7d6573a301a152e53c2ed0058ae6215d5fd055565b10c7f70945b8
C31 | sha | cl807_wayformer_noise_production/records/scan_cl807_s3.py | e0a48e8946b3a93212b0e0d0a10bcd87a3bdd5913795e5af137158f3ed880cf4
C32 | sha | cl807_wayformer_noise_production/records/CL807_S3_INITIAL_142_RAW.txt | cdcb566203e77bce9bc0fa7940b85a351ae7551bb799cd1e8e8fff57accf2131
C33 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_02_RAW.txt | 97409960c749366c617a8ddfcc0b3159a19a1d46e360236a8f3e1bf8b3656477
C34 | sha | cl807_wayformer_noise_production/records/preserve_cl807_s3_cpu_stop.py | df53acc5fbce575a86f663c79fc416b1902fda95a1729334ed753d1dc4d488f1
C35 | sha | cl807_wayformer_noise_production/records/CL807_S3_CPU_TERMINAL_16_RAW.txt | d1bbdddb038796dbff14b35a9d5dbf204a95af109844eb375067ed00077d4f7f
C36 | sha | cl807_wayformer_noise_production/records/CL807_S3_TERMINAL_MATH_RAW.txt | 9b5796cdf5b7416dbe7801f5498940abf422fb358e2341b3ae02a97b42036ee2
C37 | sha | cl807_wayformer_noise_production/ACCEPTANCE_PLAN_CL807_R4_20261130.md | dfa75e94702b5fd2dd1f7e218807bb13488633b0d07e30aa6bd4fcb9abe4f09d
C38 | sha | cl807_wayformer_noise_production/CLAIMS_ACCEPTANCE_PLAN_CL807_R4_20261130.txt | 07b323d718fe1e2c41d6b948a0d8da2c97b6123731236dca6923c2c33c424519
C39 | sha | cl807_wayformer_noise_production/records/read_cl807_s3_training_guard_142.sh | 58878fc08f07244273da5a919c935a3a72747c317186e25a41155dafe90acc75
```
