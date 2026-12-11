# 08 分段共卡执行：实际调用差异与验收计划

Tier 2 - 执行会使用 142 GPU0 并影响阶段交接；保留原科学门和持久分窗，按明确的新执行版本处理停步。[C01][C02][C04][C05]
Action: none

负责人已明确批准本轮分段共卡；授权记录、资源配置和实际调用文件已分别绑定，当前执行没有新增待裁定的科学量。[C01][C02][N01]

## 实际路径

1. 保存的部署请求独占创建 seed_20261008，核对并落地当前 code/config/授权/输入绑定；已有目录则停止，避免重复提交。[C02][C03]
2. 新父流程核对原 r6/r7 源、冻结缓存和 08 finished/150 checkpoint 字节，核对 07 的指定 launch/PLAN 和现存工作者。每步在原只读 preflight 的身份、磁盘和训练条件之外，核可用显存至少 28 GiB。[C02][C04][C05][C09]
3. 08 初始工作者调用未改写的 r6 run_work(initial)，经新 GPU 包装器执行原 run_stage_b_r6。新包装器只在 08 自身进程安装资源准入差异，再 runpy 原科学入口；原清单、模型控制、写账本及科学判据不变。数据头原科学身份须联合 SHARED_EXECUTION、资源回执和新 release 读取。[C04][C05][C06][C08][C09]
4. model_check/formal 共卡只承认当前绑定的 07 parallel 工作者。08 初始以独立进程组运行。07 任一 parallel 工作者完成时，08 父流程若仍在初始段，只终止该08组，保存 S08_HANDOFF_STOP 和旧分窗，并停步交回既有恢复路线。不会向 07 或 GPU1 进程发信号。[C04][C05][N01]
5. 正常正式完成先写 S08_FORMAL_READY，随后父流程在 CPU 上等 07 完整终态和 settled/include。此期间没有 08 GPU 子进程。之后调用原 certificate_route 和 delivery；证书、四窗抽验、原串行回退、比较调查和 access_check 保持原路径。[C04][C08][C10]

## 证据与接受性质

| 性质 | 依据与检查 [C04][C05] | 不符合时的处理 [C04][C05] |
|---|---|---|
| 授权和实际版本一致 | 当前用户批准件、release 文件和 3 个新源码逐一哈希核对 [C01][C02] | 摘要不符在启动前拒绝 |
| 同一08模型、缓存、全部动作范围 | 原 r6 ensure_source/final_checkpoint/require_gpu_scope，加载器重算 checkpoint；08 config 对照同种子输入绑定 [C04][C08][C09] | 原规则停步，不能使用别颗检查点 |
| 资源准入改动范围 | 原源文件摘要及 AST 形状固定；仅在08初始调用中去掉原“任一占用就拒绝”的分支，原身份/磁盘/训练条件仍执行；目标机在父层和GPU层各自测显存 [C05][C06] | 未登记GPU0进程、设备不符、余量不足或源形状变化均拒绝 |
| 07 抽验先行、08证书不抢先 | 07 工作者完成是交接信号；只对有独占组、命令和启动ticks绑定的08初始组发信号。08后续需07完整交付/裁定才启动 [C04][C05] | 08初始未完成则保留现场停步；07异常时08不绕过它启动证书 |
| 有效正式索引先交 | 原 ledger_ref 核 HEADER/INDEX/COMPLETE 与GPU pass 后写 S08_FORMAL_READY [C04][C09] | 前序不满足则没有完成声明 |
| 完整证书与裁定 | 原8进程逐动作批1、四窗串行抽验、比较和access；不一致走原串行路线，调查门照旧 [C08][C10] | 保留原差异、退出和调查要求 |

已信用的证据为原全量缓存验收、四窗和既有 r7 全量证书；不重复做 GPU 演练或额外基准。新源码已完成本机语法解析；实际设备容量、资源身份和首次真实进度在本次启动回执中补齐，不把源码解析当作实机前向。[C04][C05][C06][C07][C08][N01]

16:23:03 的目标预检显示 08 目录不存在，指定 MIG 上是已绑定的 07 八个工作者，07尚无 parallel 工作者完成回执。/tmp3 约 2.70 TB 可用。先前同机容量读取为 MIG 可用约 33.6 GiB，正式 reserved 峰值约 26 GiB；本轮 28 GiB 总预算为工程余量，启动仍重新读取，旧数值不充当当前准入。[C07][C11][N01]

前提闭合：当前用户授权、原三颗放行、同卡约束、08最终检查点和输入绑定、07精确launch/PLAN、新组合执行源及父子调用/资源存续。工具：既有142包装器、保存请求及新配置。背景：原WALK/EVIDENCE与未变化的科学验收按原已审范围复用。未读标签、真值或新评分；未新增基准或修改07原流程。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][N01]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md | b5fa346794a6f330c88b0350bd59f53cb683fd5007315160dd769b73027d8c1b
C02 | sha | cl788_wayformer_ledger_stage_b/S08_SEGMENTED_RELEASE_v1.json | 88b1d8cd65f3ebd72bd7f92d5aa7182e65ed3e5ba1c0f6352e20362d43a66aa5
C03 | exec | cl788_wayformer_ledger_stage_b/records/deploy_launch_s08_segmented_20261205_01_142.sh | 5d002239cb178190b577377ca4baaabace66b154d191726f7534540725a8f952
C04 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73
C05 | exec | cl788_wayformer_ledger_stage_b/records/cl788_s08_shared_admission_v1.py | 1b00416b7ffa2a2cbb0883c94d42f830965351c6b3e8ed36564241e34e619d07
C06 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_stage_shared_v1.py | 8ad367c403a5776b93fd2ecebc9162cd56ca518411fe6dd1bdc59401d7085e22
C07 | sha | cl788_wayformer_ledger_stage_b/records/S08_SEGMENTED_PREFLIGHT_20261205_01_RAW.txt | df9835a7a8893bbc644da5595c825b0e090d1743ea119d0886ef18072a835e2f
C08 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C09 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C10 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C11 | sha | cl788_wayformer_ledger_stage_b/REVIEW_S08_REQUIRED_AND_GPU0_SHARING_20261205.md | d2ac6278b4283950071c33aff9db71766bf7079c0061e512c7e11006e949b94c
N01 | nocode | 本件是已授权执行的差异及计划，不新改科学量或拓展访问；启动和首进度不表示全量及后续裁定完成。
```
