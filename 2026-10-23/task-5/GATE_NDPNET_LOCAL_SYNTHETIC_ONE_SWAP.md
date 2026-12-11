# NDPNet 候选：本地合成适配与计分验收
Tier 1 - 混淆夹具和模型输出可能误导第三模型选择，可按计划与现场记录复核。[C01][C02]
Action: none

CL635 active / v4。接受本派发中本地可执行的适配器和评分器层。报告摘要与用户交付一致，八项引用匹配。预列动作序列、手算模式与分数见 C03；执行前固定摘要见 C04。C05 和 C06 分别给出动作构造、独立预期断言和实跑结果。指定移出中间槽 143 后压紧，替换追加指定 407，删除剩 13 个，顺序对照追加原对象；错换 305、原位写回、删除补位均触发对应拒绝。四臂以同一 SDC 160 取行，自车不在默认目标中，各自选择 top-1，在 21–50 帧与手算 ADE 一致。[C01][C02][C03][C04][C05][C06]

科学边界：适配器节点按 ID 排序，slot_rows 另存有序槽到节点行的映射。S0 与顺序对照的节点表相同；夹具按臂生成手工预测，顺序对照的正收益不能用来推断原生模型对顺序敏感。三种配对增益仅为计分器验证。运行未包含原生构图、消息传递或 checkpoint 前向。原生模型是否接收相同受限对象、能否追踪同一自车、能否按同一时间网格导出原始模式，仍须验证。[C02][C03][C05][C06]

候选继续有条件保留。下一决策先界定比较的信息条件：候选原生 11 帧对应项目 21 帧的共同尾段；相同计分未来不能消除输入历史差异。若保留各模型原生历史，须将此差异作为比较条件；若要求严格等信息，须另证共同历史处理既符合科学问题又适用于两个模型。锁定、正式数据访问与新运行均另行决定。[C01][C02][C07]

```claims
C01 | sha | DISPATCH_NDPNET_LOCAL_SYNTHETIC_ONE_SWAP.md | 183f5756ec1c1231865d07a440f9a46725021bc3f55a101e241bd6ef985c364f
C02 | sha | ndpnet_local_synthetic_one_swap/REPORT.md | dea0b119285da86116ead4cfccdfdc1e4fe2ac27e4c54880a99e9b8465c6a028
C03 | sha | ndpnet_local_synthetic_one_swap/PLAN.md | 58a2801c59dc8355a61008dcfc6dc24bc9c15d67e30ecdb2c33daab0b0114ae3
C04 | sha | ndpnet_local_synthetic_one_swap/records/preflight.txt | 312e69ab37e86ec22f87107ff57180fdfff439c1c6100a39e16b2c4578fb349d
C05 | sha | ndpnet_local_synthetic_one_swap/verify.py | 3a4af243046a3c8cf454bb12295bcaa607bf9f6cbf7fa7768ba30beb5d4da69c
C06 | sha | ndpnet_local_synthetic_one_swap/records/run.txt | f07a2ec5a76dca345019cfb7e431129b0023aa2a5bdebb9917f119ca71d84591
C07 | sha | THIRD_MODEL_CANDIDATE_REVIEW_20261125_r2.md | 22444d3adad48c5c13ce7adcdd4050ec5a3f868472aeaacbe8c8af62f4fa4a39
```
