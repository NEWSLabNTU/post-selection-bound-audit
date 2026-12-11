# CL788 WALK · 补充 05 全量账本运行顺序

Tier 2 - 放行后的运行会占用 142 的 GPU 和磁盘。分窗回执支持恢复，实际用时以同机实测更新。
Action: none
写于 2026-11-30 14:55（台北时间）。

本稿更新原 WALK，并交给下一次全量前向放行审查。当前可用输入是 142 上已验收的冻结全量缓存。拟执行入口为 r6，覆盖种子 20261006、20261007、20261008，按冻结清单原序使用 2,915 窗。第三颗的 epoch 150 终态和检查点字节待训练结束后绑定。[C01][C02][C04][C05][C06][C11][C15][C08]

## 执行顺序

| 顺序 | 主机、父子进程和入口 | 该步留下的证据与失败处理 |
| --- | --- | --- |
| 建缓存、封包、中继 | 已完成。241 的 SSH 父进程运行 `run_full_s05.py`，按登记派生 r5 的 `cache` 和 `transfer` CPU 进程。本机中继把封存的 tar 和回执送往 142。 | 构建开始记录先于 H5 打开，结束回执绑定缓存摘要。241 封包 2,916 个成员，tar 为 4,564,572,160 B。接续以已比对的前缀与整包 SHA-256 为凭据。[C09][C10][C12] |
| 接收、输入验收 | 已完成。142 的 SSH 父进程先派生 r5 的 `receive`，待退出后派生 `input_check`，两个步骤均在 CPU 上完成。 | 接收回执与发送回执 SHA-256 一致。`INPUT_PREFLIGHT.json`、`WINDOW_COUNTS.json`、`SPEED_WINDOWS.json` 固定已验收的 2,915 窗、动作总量与测速键。AutoBot 切点与三档窗数均复现。[C10][C11] |
| `model_check` | 放行后，142 的父进程为当前种子绑定请求、release、解释器、r6 清单、输入验收回执、加载器、训练终态与检查点。子进程在指定 GPU 0 MIG 上按绑定测速键顺序做 T5 和固定置换。 | 实际起动前保存卡及占用、训练状态和新基线。落盘模型身份与原始控制回执。T5 重复门继续适用，固定置换的原始 hold 随控制回执入账。[C05][C07][C08][C19][C20] |
| `formal` | 同一卡上的一个 Python 子进程以批 128 和窗口末余批执行。以 06、07、08 的种子顺序排单卡，在相应模型控制与前序放行满足后进入。 | 启动时记录卡和训练情况，按窗保存分片及摘要。账本结束时留下 HEADER、INDEX、COMPLETE 与 GPU 逐批回执。[C05][C18][C14] |
| `certificate` | 等该颗正式账本完成，再用相同模型、缓存和精度做批 1 证书。r6 入口执行单进程证书。8 进程的候选排期见下。 | 出现完整性问题时保存原始回执。证书侧的绑定同时核对正式账本和检查点身份。[C05][C24][C25][C18] |
| `compare` 与 `access_check` | 142 CPU 逐窗重建输入身份，比较两份账本，保存差异、判断和裁定读回。 | 装批坐标差超过 0.1 mm 进入调查，超过 1 mm 暂扣科学解读。保留差异和两份摘要。全量科学解读和下游开发集访问仍走原登记的相应放行。[C02][C03][C05][C14] |

后续入口是 `run_stage_b_r6.py`，参数沿用 `--request`、`--request-sha`、`--release`、`--release-sha`、`--code-root`、`--code-manifest`、`--code-sha`。实际运行请求应写明绑定字节、对应步骤和新目的目录。142 环境按原 WALK 设定 `CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8`、`CUDA_DEVICE_ORDER=PCI_BUS_ID`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONBREAKPOINT=0`，CUDA 进程内设备为 `cuda:0`。第三颗若仍在 GPU 1 训练，按最近 60 个完整 `batch_s` 记录取中位数并监测，升幅超过 10% 即结束本次 GPU 步骤。已确认完成 150 轮时，入场依据终态和卡占用。[C02][C05][C19][C22][C23][C15]

## 排期与资源

实测四窗 7,537 动作，同一全量输入的计数为每颗 2,563,170 动作。下表以整步墙钟吞吐外推。四窗的吞吐会受窗大小、读写和任务开销影响，预算按正式与证书各自计时，另留控制、CPU 比较、等待放行与重试时间。[C14][C10][C13]

| 路径 | 四窗实测前向（动作/秒） | 四窗实测整步（动作/秒） | 全量外推每颗 |
| --- | ---: | ---: | ---: |
| 正式，1 进程，批 128 | 720.44 | 369.01 | 1.93 小时 |
| 证书，1 进程，批 1 | 20.56 | 19.78 | 35.99 小时 |
| 证书，4 进程，各批 1 | 67.75 | 61.62 | 11.55 小时 |
| 证书，8 进程，各批 1 | 102.28 | 73.53 | 9.68 小时 |

- r6 串行方案三颗合计约 **113.77 GPU 小时**。若另行放行与实测方法等价的 8 进程全量入口，正式与证书三颗合计外推约 **34.84 GPU 小时**。4 与 8 进程在四窗均逐字节匹配。8 进程是候选，其生产入口的范围、写盘上限和中断续跑需随全量放行一并绑定。[C13][C21]
- 142 的 `/tmp3` 在 14:47:22 有 3,335,215,575,040 B 可用。开跑前重新核对登记的 160 GB 工作余量。按四窗完整账本体积外推，每颗正式约 19.40 GB，证书约 19.45 GB，六份约 116.56 GB。tar 与展开缓存合计的逻辑体积上界约 9.13 GB。比较文件、文件系统开销和保留的旧尝试占用在新一次启动前按实际计入。241 的缓存与打包副本位于 `/home`，封包准备时可用空间为 3,143,163,047,936 B。[C13][C10][C15][C16][C03]
- GPU 内存按四窗读数预算。正式账本 PyTorch 峰值已分配 21.33 GiB、已保留 25.99 GiB。4 和 8 证书进程的进程峰值和分别为 0.886/1.063 GiB 与 1.772/2.125 GiB，口径为已分配/已保留。进程峰值和与设备实际占用采用各自口径复核。[C14][C13]

## 中断续跑

保留中断尝试的目录、退出证据和分窗回执。新请求的 `resume` 指向带 SHA-256 的描述文件，记录旧目录、头摘要与窗 ID 到完成回执摘要的映射。新目标目录由本次尝试创建。入场核对头身份、窗口键、槽位、候选、动作与装批顺序，重算输入摘要并校验 NPZ 与预测结构。已验证分片复制到新目录，落盘并重算摘要后写分窗回执。其余窗口从首动作执行。整份账本在窗口齐备并通过 `Ledger` 读回后写 `COMPLETE.json`。[C05][C26][C17][C18][C27][C28]

可先保留另一份已完成账本。恢复前核清上次尝试退出及 GPU 状态、缓存、模型和代码身份，并把旧尝试占用计入可用空间。8 进程全量方案需要随新入口证明相同的分窗持久化和恢复约束。[C02][C15][C18][C13]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C03 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C04 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C05 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C06 | sha | cl788_wayformer_ledger_stage_b/code/r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C07 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C08 | sha | cl788_wayformer_ledger_stage_b/code/model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C09 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C10 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C11 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C12 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_UPLOAD_142_R2_RAW.txt | 4ec0fde01e7b1c097682da4d7cb7aa57aac88a6221ae460189643c9e61c33f2a
C13 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | 9e466f5f6453f508f6c161394e82a367d445ea6ef771fcda95a1ae266bbb36c5
C14 | sha | cl788_wayformer_ledger_stage_b/records/S05_READBACK_VERIFY_RAW.txt | 239108f5c8621603ecfd06429f25c198b7a9b2bfe8fbcd47d3859d4b47789393
C15 | sha | cl471_wayformer_training/remote/ssh142_log/0195_10.2.15.142/stdout.txt | 29e85964e9dc8bd5c024a06914efc5193fc9a05e5cb2a472b3134997f19ecc20
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3344_10.4.42.241/stdout.txt | d499c500f3809df03e4e403a2405399c0062b22e139bb15a4811b0c36de0e1e8
C17 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C18 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C19 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C20 | sha | cl788_wayformer_ledger_stage_b/code/controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C21 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R5_TO_R6.diff | 69d54761f7dbb9fee734ba7794134116a065b2696ea6d65ccda9671945b5c62f
C22 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 182 | contains "training batch median exceeded 110%"
C23 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 152 | contains "completed_epochs"
C24 | line | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 109 | contains "matching formal ledger must already be complete"
C25 | line | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 122 | contains "certificate model differs"
C26 | line | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 125 | contains "json_verified"
C27 | line | cl788_wayformer_ledger_stage_b/code/production_ledger_r6.py | 39 | contains "reused shard changed"
C28 | line | cl788_wayformer_ledger_stage_b/code/production_ledger_r6.py | 50 | contains "COMPLETE.json"
```
