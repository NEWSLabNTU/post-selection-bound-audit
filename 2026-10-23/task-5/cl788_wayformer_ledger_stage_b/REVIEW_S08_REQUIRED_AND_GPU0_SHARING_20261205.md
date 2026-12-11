# 08 所需账本与 GPU0 分段共卡建议

Tier 1 - 错误排程会拖延交付或影响 07 阶段交接；以实际容量、原门和生产计时纠正。本件不启动共卡生产。[C01][C04][N01]
Action: none

CL635 / reviewer-tools v5，research-core 按本轮保存副本执行。[C14]

## 结论与建议

**08 仍需正式账本和证书完整流程；显存层面支持考虑与 07 证书共卡。建议只先并行 08 的 model_check → formal，08 证书等 07 连同串行抽验和收尾结束后再接。**这是排程建议，本轮未启动 08，也未修改正在运行的 07。[C01][C02][C03][C04][N01]

原全量放行覆盖 20261006、20261007、20261008；第三颗训练 finished/150 后，按 model_check → formal → certificate → compare → access_check 执行。补充 08 把各颗正式与证书固定在 GPU0 登记 MIG，GPU1 留给原训练安排。最近补派优先补齐 07、把本轮 08 列为盘点，并未取消 08 的全量账本。[C02][C03][C04]

目标现场在台北时间 **2026-12-05 16:07:44** 确认：08 full02 种子目录仍不存在，缺项从 model_check 起；其已绑定训练终态仍为 finished/150，末轮 checkpoint 与此前绑定一致。[C01]

## 容量依据

| 当前实测及参照 | 数值与口径 [C01] |
|---|---|
| 登记 MIG | 7g.40gb，身份及父 GPU 经 NVML 核对；可管理总量约 39.49 GiB [C01] |
| GPU0 当前已用／可用 | 约 **5.90 / 33.60 GiB**，当前八个证书 GPU 进程每个约 754 MiB [C01] |
| 已完成 07 全量正式的峰值 | PyTorch allocated **21.33 GiB**，reserved **26.00 GiB**，覆盖全部 2,563,170 动作 [C01] |
| 可用量减正式 reserved 峰值 | 约 **7.60 GiB**，尚需覆盖新进程 CUDA context 等 reserved 以外用量 [C01] |
| /tmp3 可用 | 约 **2.70 TB**，超过原 160 GB 工作余量 [C01] |

08 与 07 沿用同一 Wayformer 架构、冻结输入范围和登记批量路线，使用各自检查点；07 完整正式的实测峰值可作 08 容量参考。08 自身峰值尚未实测，本件也未新设准入阈值。按当前量级有共卡空间，实际执行仍须以届时可用显存和完整进程开销入场。[C01][C02][C05][N01]

## 排程收益与限制

07 证书在 **16:07:43** 已持久化 **70/2915 窗、114,686/2,563,170 动作**，父进程仍在；按当前已落盘动作墙钟速率约 80.75 动作/秒，早期外推至次日约 00:40。该估计包含启动和窗口提交滞后，不是稳定全量速度保证。[C01]

07 正式单跑实测约 **1 小时 42 分**。串行安排会在 07 证书之后再排 08 的这一段；共卡可把 08 初始生产与 07 剩余证书重叠，提前提供 08 正式索引。[C01][C05][N01]

若后续 08 证书都排在 07 收尾之后、其他耗时相同，简化排期中的净节省约为“隐藏的 08 初始耗时”减去“共卡对 07 增加的延误”。显存有余量不证明算力有等量余量；本次 GPU0 utilization 查询为 N/A，没有共卡吞吐实测，不能承诺总耗时一定缩短或仍按单跑速度完工。[C01][N01]

本建议不新增测速对照。若后续明确执行共卡，所需生产本身的计时可用于更新总交付预测；保留 07 优先级和原科学门。[C04][N01]

## 实际入口的交接条件

现入口会在 08 看到正在运行的 07 GPU 进程时拒绝：只读 probe 把 GPU0 任一进程记作非空闲，r6 gpu_preflight 要求 gpu0_idle=True，GPURehearsal 也独立拒绝占用。不能直接用原启动命令假定已支持共卡。[C06][C07][C08][C09]

07 在并发证书后还会为四窗串行抽验再次调用 gpu_preflight。**07 抽验入场时，08 不能仍留下 GPU 计算进程，否则原 07 会被空闲门拒绝。**因此不能让 08 的完整自动链在正式结束后立即再开证书；需要把 08 初始段与后续证书明确分开，保留阶段交接。08 初始若无法及时释放资源，也需按既有持久分窗和停步规则处理，不能通过放宽 07 旧门或重启 07 掩盖问题。[C10][C11][C12][N01]

实际采用此排程时，最小变更应限定为 08 的新调用层：绑定明确的 08 范围和当前批准件，把本次已登记 MIG 上的指定并行关系改为按可用显存准入；设备、checkpoint、冻结缓存、模型控制、证书抽验和比较裁定继续沿用。原文件及摘要保留，新资源策略另记执行身份。原“同一颗正式和证书使用同一登记设备”的科学约束仍满足。[C02][C03][C04][C06][C07][C08][N01]

## 证据与读取范围

本轮一次目标机只读请求为 SSH **#2132**，远端 rc=0；读取现有元数据、GPU 管理信息及完整 07 正式回执，没有加载模型或做额外前向。前提闭合：三颗原放行、GPU1 补充、最新 07 范围派发、当前 08 缺项与训练终态、当前 MIG 显存、07 完整正式峰值，以及 07 后续抽验的实际入场调用。工具：保存并预先核摘要的 reader。背景：同种子输入绑定和已完成正式账本。未读标签、真值或新评分；未进行共卡生产、并发测速或原运行修改。本件是建议，不是 08 的启动回执或科学放行。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][N01]

```claims
C01 | output | cl788_wayformer_ledger_stage_b/records/S08_SHARING_FACTS_20261205_01_RAW.txt | regex CL788_S08_SHARING_FACTS | exactly 1
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C04 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_S07_MISSING_LEDGERS_20261205.md | 91b2d7f9970ca6a14b56473f41d4a74470490bd850c257db89510b8bd156aaa1
C05 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C06 | line | cl788_wayformer_ledger_stage_b/records/step1_142_cl788.sh | 43 | contains "idle = not any"
C07 | line | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | 144 | contains "card['gpu0_idle']"
C08 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 55 | contains "GPU 0 MIG is occupied"
C09 | line | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | 145 | contains "MIG, True, True"
C10 | line | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 194 | contains "base.gpu_preflight(attempt, 'audit')"
C11 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C12 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C13 | exec | cl788_wayformer_ledger_stage_b/records/read_s08_sharing_facts_20261205_01_142.sh | 9795310b63c281c7f78f9be09ba985a1219ba2755609494ee97586f4553351bc
C14 | sha | cl788_wayformer_ledger_stage_b/records/research_core_sharing_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C15 | sha | cl788_wayformer_ledger_stage_b/records/S08_SHARING_FACTS_20261205_01_RAW.txt | 160276e9b48bc5746e33a14c4002749e44834b481a70a96ea9dd3ff0ea203b3b
N01 | nocode | 本件给出有条件的资源排程建议，不执行 08，不增设科学阈值或测试；简化时序关系不冒充共卡性能实测。
```
