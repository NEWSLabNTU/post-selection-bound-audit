# CL807 06 正式启动审查只读现场回执

Tier 2 - 把旧训练护栏当成当前 MTR 的保护会漏检共享主机训练影响；本回执只提供现场与差异，启动等待另发绑定批准件的派发。
Action: none

收件：本次直接接收交付并办理启动审查的协调会话。观测时间为台北时间 2026-12-03T22:25:00+08:00，原 142 包装器第 1960 号，退出码 0。未提交 06，未提交 07/08，未改程序、模板或正在运行的作业。[C01]

## 1 现场核对

| 项目 | 观测值 | 判断 |
|---|---|---|
| GPU0 母卡 | GPU-d675772b-2b14-5155-8855-14786b425f58，A100 40 GB | 与原绑定相同 [C01] |
| 指定 MIG | MIG-1f985427-c4d5-5325-8248-9d6294931ce8，7g.40gb，唯一列出的 GPU0 实例 | 与原绑定相同 [C01] |
| GPU0 占用 | 无计算进程；显存总量 40960 MiB、空闲 40443 MiB | 此次现场可用 [C01] |
| CL788 证书互斥 | 原护栏点名的各颗 a01/serial launch 均无匹配活进程；另核 06 a02 launch 也无匹配活进程，a02 terminal 为 completed | 未见证书同卡互斥 [C01] |
| GPU1 | GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe，PID 632320，占 22960 MiB | 活进程命令确认是 MTR 06 a0002 [C01] |
| /tmp3 可用 | 2877338259456 B | 约 2.877 TB [C01] |
| 估计写完 06 后 | 2735722702335 B | 使用既有 141615557121 B 预测文件估计，仍高于 1 TB [C01][C02] |
| 估计写完三颗后 | 2452491588094 B | 仅容量外推，不是本次三颗启动授权 [C01][C02] |
| 06 生产输出 | /tmp3/thsxw_wf/cl807/production_s20261006_r1 不存在 | 未见重复目录 [C01] |
| 06 父进程/PID | 候选文件名或上述目的地的进程匹配为空；约定 launch/pid.txt、目的地 records/pid.txt 和 PRODUCTION_RELEASE 均不存在 | 未见已有 06 父入口或批准身份 [C01] |

GPU1 命令是 /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py 的 train 模式，配置为 MTR_NUPLAN_S20261006_NAS_A0002.json；工作目录为 control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002。只核其进程身份及 GPU 对应关系，没有读取其训练 timing 文件，也没有对其进度作推断。[C01]

## 2 staging 与未放行身份

现场两个 staging 文件均存在，SHA 与本机交付相同：[C01][C03][C04]

- 入口：/tmp3/thsxw_wf/cl807/final_prepare_20261203/run_cl807_production_candidate.py。[C03]
- 模板：/tmp3/thsxw_wf/cl807/final_prepare_20261203/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json，状态 DRAFT_NOT_RELEASED，approval_record 为 null。[C04][C01]

没有改成批准状态，没有创建批准件。继续复用已交付的真实门、演练及最终验收，不重跑计算。[C05]

## 3 需要协调审查明确处置的差异

**GPU1 MTR 训练在跑，但原训练影响护栏不覆盖它。** 原护栏固定 TRAIN_RUN 为 formal-s20261008-v1；该 Wayformer 运行现场为 finished、150 轮。training_watch 在这种状态返回空监测信息及空基线；GPU 监视器也仅从这一个固定运行取基线，不会自动把 GPU1 上的其它训练换成被保护对象。[C01][C06][C07]

因此不能将“原护栏可入场”写成“已为 MTR 建立 10% 训练影响保护”。这次没有采集 MTR 的 60 步基线，也没有判断其 timing 格式、基线稳态或恢复/停止策略。[C01][C06][C07]

补充 04 对另一项登记训练的处置原文是：有别的登记训练在跑，应停下报告，基线要对着那颗训练重取，由审查方定。本次将 MTR 的实际运行身份及这个适用性差异交回协调会话，未改原代码或自行宣称豁免。[C08]

请启动派发明确采用哪个被保护训练、基线来源与适用性，以及是否需要单独绑定的监测/处置入口；本回执不预设实现，不新增阈值。除这个基线处置和仍待实际批准件/摘要外，所请求的设备、目录、证书、容量与 staging 核对均已给出。[C01][N01]

## 4 范围闭合

工具为保存并先记录摘要的只读现场脚本；前提为 nvidia-smi、原点名的证书/Wayformer 运行记录、两个 staging 文件、目标目录/PID 路径和对应进程。没有遍历 MTR 训练目录或读取训练产物；MTR 身份来自 GPU1 计算进程的命令行及 cwd。没有启动、停止、发信号、删除或远端写入。[C01][C09]

```claims
C01 | sha | cl807_wayformer_noise_production/records/CL807_COORDINATOR_PREFLIGHT_20261203_RAW.txt | fb8a5638610bf1f87b9a9a59daaf231032bcf66ebc93381ed247eddfd93c8593
C02 | sha | cl807_wayformer_noise_production/final_delivery_20261203/COST_ESTIMATE.json | 039978282fb01d5bc7ddeb96d2b00ddb0b8b12989a116259c844bed91d4c3879
C03 | sha | cl807_wayformer_noise_production/code/run_cl807_production_candidate.py | eb379df5989d6f95401852b07887527ab343db79d472d8422915f6c287bda6f2
C04 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json | 0321a6340067d1b7f502f96da2ba5ca25e78a4e93d04a6401ddcda172d8131d1
C05 | sha | cl807_wayformer_noise_production/final_delivery_20261203/REPORT_CL807_FINAL_DELIVERY_20261203.md | 7513cf0b331f103fbe2caa4a95d6701e82e8858bf0b5aed5da9cbd13375f6cc8
C06 | line | cl807_wayformer_noise_production/code/cl807_gpu_admission.py | 44 | contains "if state == 'finished':"
C07 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 19 | contains "TRAIN_RUN = 'formal-s20261008-v1'"
C08 | sha | cl807_wayformer_noise_production/SUPPLEMENT_04_CL807_r4_RESTART_AFTER_THIRD_SEED.md | 01144a8ea7f052b824ca9c701e31e105edaf082bc1535d4092a6b7ab122a3247
C09 | exec | cl807_wayformer_noise_production/records/preflight_coordinator_s06_142.sh | 569d85335e577439db03de851481b88c76185fd81e959ef50958a16a30069933
N01 | nocode | 交回协调审查的适用性与放行请求，不是当前代码已有保护或已获启动授权的断言
```
