# CL788 全量账本 r6 · 启动验收计划

Tier 2 - 账本前向占用 142 的 GPU 与磁盘。分窗回执支持恢复，训练保护由 GPU 步骤内的护栏执行。
Action: none
写于 2026-11-30 15:29（台北时间）。

按放行文件与已核 WALK 执行三颗全量账本。先用已绑定的 r6 在指定 GPU 0 MIG 执行 20261006 的模型检查和正式账本。20261007 与 20261008 采用相同的顺序锁定各自输入。证书开始前应核实正式产物及卡身份，若选用并发则另附 r7 差异和抽验计划。[C01][C02][C03][C04][C05]

| 性质 | 检查位置与来源 | 通过用例 | 单项变化拒绝用例 |
| --- | --- | --- | --- |
| 放行、入口与缓存身份 | `check_full_release02.py` 核收到的摘要、旁置 CLAIMS、14 项证据和 r6 清单。打包端复算 49 项，远端逐步入口复核同一清单、请求和放行回执。[C06][C07][C08][C09][C04][C10] | 绑定 2,915 窗与 2,563,170 动作。 | 单改摘要或缓存范围，入场身份不符。 |
| 末轮身份 | 遵照同一 seed 的终态记录、RUN_LINEAGE 和检查点文件。生产加载器继续复算检查点字节。种子 20261008 的等待条件为 finished 且 150 轮。[C01][C05][C11][C12] | 替身终态、末轮路径与摘要相符。 | 单改 daemon 状态为 running，末轮检查拒绝。 |
| 资源和训练保护 | GPU 步骤前使用已绑定 `step1_142_cl788.sh` 核空闲、卡 UUID、160 GB 余量和第三颗的最新 60 个完整步时。步内沿用 r6 的 10% 护栏，正式与证书使用相同 GPU 0 MIG。[C13][C14][C05][C11][C01][C15] | 已确认空闲及基线，固定置换分支的 GPU 读数在护栏内。 | 单将训练护栏标志改为失败，停止后续启动。 |
| 模型控制及停止分支 | r6 `forward_controls` 在固定置换超线时写原始 hold，并返回固定异常。运行器只在完整控制回执通过 r5 校验且唯一超线为固定置换时接收该结果，并保留原返回码与 stderr。T5 同输入重复、输入身份或运行异常触发停步。[C16][C05][C11][C17][C02][C19] | 通过状态，或已验证的单一固定置换 hold。 | 将合格回执的异常类型改成其他错误，或改为训练护栏退出码，顺序停在 model_check。 |
| 顺序、完整性与读回 | 按模型检查、正式、证书、比较、access_check 顺序。正式与证书各自 HEADER/INDEX/COMPLETE 和卡回执由同一前序校验读取。坐标差大于 0.1 mm 时保留比较材料并停在调查门。[C05][C11][C04][C18][C01] | 每颗两个账本完成并绑定同一模型和缓存，比较 ready 后进入访问前裁定。 | 单改正式账本的检查点身份或比较状态，拒绝后序。 |

初次运行前保存本计划摘要。远端启动请求、父子 PID、原始步级输出和步骤回执写入本任务的全量根目录。模型检查与正式账本分开核准和落盘，正式账本以模型检查的验证结果为前序。[C05][C09][C04][C02]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C02 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_SUPPLEMENT_05_20261130.md | 51b6292aa8412045477a34c1a26e1592ae848b8835963f59974d3437a9b15457
C03 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_SUPPLEMENT_05_20261130.md | 562cea580ac1ced511454e5c6c36f732c6c157dd2560a2e55c8f1210e7e2015a
C04 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C05 | sha | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C06 | sha | cl788_wayformer_ledger_stage_b/records/check_full_release02.py | 628f7f424894ce052a97adb08da53e9716cd7b6680c3cee22417ab0793d7e47c
C07 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STEP0_RAW.txt | 366f28aeac880c52677ac588fe37f36f9acb5784f33707322bebc1bf4fd4bd52
C08 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C09 | sha | cl788_wayformer_ledger_stage_b/records/package_full02.py | 3bfa7d3d543e90d2b856c38e617ed12b88b3dad7ebdf93fe5ece9fec9f11c50e
C10 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C11 | sha | cl788_wayformer_ledger_stage_b/records/test_full02_runner.py | 802e13690314f8442a24bd93cc8bb1a90d71523ba6518370d42270d29b8f0da4
C12 | sha | cl788_wayformer_ledger_stage_b/code/model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C13 | sha | cl788_wayformer_ledger_stage_b/records/step1_142_cl788.sh | 0045509ad4258652c45010a5d13507defffaba0e7e62833b7c16688981606e99
C14 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C15 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_INITIAL_142_RAW.txt | 228af623685e0ac352c03d5d741891d135e20b4ec164aa010c1aaae2dae0a7c3
C16 | sha | cl788_wayformer_ledger_stage_b/code/controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C17 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C18 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C19 | line | cl788_wayformer_ledger_stage_b/code/prechecks_r2.py | 134 | contains "T5 or fixed permutation failed; raw results retained"
```
