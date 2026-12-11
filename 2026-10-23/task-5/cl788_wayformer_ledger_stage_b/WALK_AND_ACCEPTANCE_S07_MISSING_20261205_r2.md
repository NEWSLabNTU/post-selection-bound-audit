# S07 缺失账本接续：调用差异与验收计划

Tier 2 - 重复前向会浪费 GPU 并混入尝试；按既有回执核对，保留实际停步与分窗证据恢复。[C01][C02]
Action: none

CL635 / reviewer-tools v5，research-core 以本轮保存副本为准。授权为用户交付的 DISPATCH_S07_MISSING_LEDGERS_20261205.md 及相邻 PASS 回执；本文件是执行计划，不扩大生产范围。[C02][C11][N01]

## 现场与差异

142 在台北时间 2026-12-05 13:49:44 的盘点显示：07、08 的 full02 种子目录均不存在，没有匹配的活动进程；两颗 epoch 150 检查点字节与 PAIR_INPUT_BINDINGS 匹配。GPU0 的登记 MIG 空闲，GPU1 有既有训练进程；/tmp3 可用 2,724,933,783,552 字节，超过原 160 GB 工作余量。[C01][C03][C04]

本轮生产只补 07，08 只盘点。旧 coordinate_full02.execute 会遍历三颗；新调用层固定 SEED=20261007，复用其 ready_initial、certificate_route、delivery，未调用旧 execute。原 r6/r7 文件及科学参数不改。新调用层和新派发另记谱系，不用旧摘要代指新调用层。[C02][C05][C06][C07][N01]

初始目录已容纳本轮调用层，所以调用原 r6 的 `work initial 20261007`，并保存原格式的 initial.launch.json；对应旧 start helper 的差别是目录创建和 Popen/启动元数据由本次调用层执行。模型控制、正式写账本、前序绑定、GPU 门和初始终态仍全部由原 r6 work 实现。解释器及支持模块搜索路径沿用原绑定。[C05][C06]

## 实际执行路径

1. 保存的 deploy_launch_s07_missing_20261205_01_142.sh 验证已有 r6、r7 和协调器字节；对 seed_20261007 独占建目录，独占写入已核摘要的调用层、当前派发、GPU1 补充和同种子绑定副本。已有目录则停止，不覆盖旧回执。[C08]
2. 新调用层核对自身、当前派发和同种子 checkpoint/config，验证原 r6 bundle/cache/输入验收及训练终态，然后只启动 07 初始流程：model_check → formal。[C03][C05][C06]
3. 正式账本经原 ledger_ref 核过后，立即落 S07_FORMAL_READY.json，绑定 formal INDEX、HEADER、COMPLETE、正式 step 与检查点，并在正常执行日志打印同一引用。[C05][C06]
4. 原 certificate_route 启动 8 进程、各批 1 证书，再按原四窗串行抽验。需要串行回退时按原规则保留证据再走原 r6 serial；否则执行原比较与 access_check。超过登记比较阈值时停步并交回调查，不绕过裁定。[C07][C09][C10]
5. 原 delivery 留 DELIVERY.json；本次调用层再留 S07_SCOPE.terminal.json。任何实际失败保留原日志及停步原因；不自动排入 08。[C05][C07][N01]

## 验收性质与已有依据

| 性质与依据 | 本次检查及来源 | 拒绝条件 [C05][C06][C07] |
|---|---|---|
| 同一种子、最终 checkpoint 和训练 config | 调用层对照当前 PAIR_INPUT_BINDINGS 和原生产绑定；原 final_checkpoint 对照终态及 lineage，加载器重算 checkpoint 字节 [C03][C05][C06] | checkpoint/config 或 seed 不同 |
| 不重复既有任务 | 本次现场盘点、独占创建及原步骤前序检查 [C01][C05][C08] | 已存在相同初始/父流程，不重复提交 |
| 同一已登记 MIG，原资源门 | 每次 GPU 步骤复用原 gpu_preflight 和 GPURehearsal；GPU1 只观测，卡约束按补充 08 [C04][C06][C07] | 设备不符、GPU0 被占用、磁盘不足或原保护门拒绝 |
| 原模型控制、动作及分窗写盘语义 | 原 r6 步骤和既有演练证据复用，不增加 GPU 基准或新测试 [C06][C10] | 原控制/窗口/动作或持久化检查失败 |
| 证书批 1、四窗抽验及比较调查 | 原 r7 与协调器处理；原阈值与裁定不变 [C07][C09][C10] | 四窗不一致需原串行回退；比较超过原门则调查 |
| 可供下游使用的正式索引和完成交付 | S07_FORMAL_READY.json 先落，最后绑定原 DELIVERY.json 和实际终态 [C05][C07] | 前序未完成，或下游身份与同颗模型/索引不一致 |

不新增测试项目。已有演练在原已接受范围内复用；现场读数、实际请求和原生执行结果由本轮回执补齐。启动后先核实际调用身份及首进度；长流程按以上顺序在服务器接续，无意义的聊天侧持续轮询不作为科学验收。[C01][C05][C10][N01]

前提闭合：本轮派发、原全量放行与 GPU1 补充、同种子绑定、现场盘点、原 r6/r7/协调器以及新调用层与部署请求。工具：既有 142 包装器和本次保存的请求。上下文：原 WALK/EVIDENCE 仅在未变的模型、缓存、动作、装批和抽验性质内复用。未读标签、未来真值与评分；本轮没有这些访问，不重新裁定科学设计。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][N01]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/records/INVENTORY_S07_S08_20261205_01_RAW.txt | c3616a36d47f44b12078965fc8aaa3ceb5d1c948e6c6b729e00dbfbb0b4d1e4f
C02 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_S07_MISSING_LEDGERS_20261205.md | 91b2d7f9970ca6a14b56473f41d4a74470490bd850c257db89510b8bd156aaa1
C03 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C04 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C05 | exec | cl788_wayformer_ledger_stage_b/records/run_s07_missing_20261205.py | bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d
C06 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C07 | exec | cl788_wayformer_ledger_stage_b/records/coordinate_full02.py | 237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518
C08 | exec | cl788_wayformer_ledger_stage_b/records/deploy_launch_s07_missing_20261205_01_142.sh | 600fe3cab70301590ed99ecdb9687e020c6d2be4e4626cf63219fff8e7ca73ba
C09 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C10 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C11 | sha | cl788_wayformer_ledger_stage_b/records/research_core_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
N01 | nocode | 本轮只补 07，08 为盘点；原科学范围、裁定和工程自修授权不扩大，启动与首次进度不冒称最终完成。
```
