# minADE6 与 FDE 次要指标：要补哪些、代码在哪、要多少计算（CL1002）

Tier 1 - 若错，负责人会按错误的成本决定补哪些；由「科研（5）」把关、本会话重出即可恢复。
Action: read-only
写于 2026-12-07，会话「最小读数与关键路径」。负责人 12-07 11:34 同意补 minADE6 与 FDE 的次要指标版本，“可以快速弥补我们的缺点”[OM:20–21]。

## 0 要点

- **minADE@6 与概率加权 ADE 已在各登记里**：Wayformer nuPlan（B4 重复 H、W、B1；B7/B8 次指标）[WFP:56–57,63,69]，MTR（概率加权用全 64 query，minADE 用实际保留的 6 个）[MTRR:54,67]，NDPNet/DenseTNT 合同定义了 minADE@6 [NDS:23]。补的是**主线读数**（W4、W2、供体比值）的这两个口径，现有登记只对 H 等描述量做了重复。
- **FDE 在本会话读过的登记里都没有**（Wayformer 计划、MTR 登记、NDPNet/DenseTNT 合同按 FDE 与 final displacement 检索，各命中 1 处，都在十六进制摘要串里：WFP:432、MTRR:452、NDS:113）。台账 12-04 15:47、15:53 裁定 AutoBot WOMD 一次读取补五个 FDE 聚合量 [MEMO:465]，但 AutoBot WOMD 已打开的 READINGS.json 里按 fde、minade、weighted 检索 0 条 [RD]；这五个量是否在 241 上另有输出，**未知，问「科研（5）」**。
- **成本主要不是算力，是真值访问**：所有次要口径都要真值；账本已存全部模态轨迹时不需要新前向，但要算进登记的那一次读取，否则就是一次新的真值访问（要负责人另批、记访问）。

## 1 逐格

| 格 | 要补的读数 | 现有代码与先例 | 计算 | 真值访问 |
|---|---|---|---|---|
| AutoBot × nuPlan 开发集 | H 的 minADE@6、概率加权已有三颗 [MEMO:455–459]；缺：供体比值、噪声、策略收益（含 N6/S）的次要版本；全部 FDE [MEMO:465] | CL182/CL152/CL167 的 B4 表是先例 [MEMO:453] | 无新前向（账本有六模态） | 开发集，已多次访问；新口径属探索性 |
| AutoBot × nuPlan 留出集 | W4/W2（N6 − C-med、S − N6）的 minADE@6、FDE | 登记里有没有，未核（cl413 登记未读） | 无新前向 | **须在唯一一次接标签里**；不在登记里就要在受保护构建前改登记（三级），否则以后补就是第二次访问 |
| AutoBot × WOMD | W4/W2 的 FDE 五量（已裁定）；minADE@6 版 | 裁定见台账 12-04 15:47/15:53 [MEMO:465]；READINGS.json 无 [RD] | 无新前向 | 已打开；再算就是对已读数据的又一次访问，要负责人批 |
| Wayformer × nuPlan | 第一轮已有 minADE@6、概率加权重复 [WFP:56–57]；补：第二轮 N6 − C-med、S − N6 的次要口径，FDE 全部 | 账本存 6×60×5 全模态 [WFP:308] | 无新前向 | 第一轮打分前加入即可；第二轮要在 7b 前写进 |
| Wayformer × WOMD | W4/W2 的 minADE@6、FDE | 模块 v0.4 草稿未冻结 [WFWS:78]，可在 ② 冻结时并入 | 无新前向 | 并入每颗一次读取，零额外访问 |
| MTR × nuPlan / WOMD | W4/W2 的 FDE；minADE 已定义 [MTRR:54] | 登记 v2 已签，加 FDE 要补登记 | 无新前向（存 64 query） | 读取前补登记 |
| NDPNet / DenseTNT × WOMD | W4/W2 的 minADE@6、FDE | 合同 r3 未写 [NDCP:70]，可并入 | 无新前向 | 并入每颗一次读取 |
| NDPNet / DenseTNT × nuPlan | 全部 | 没有合同 | — | — |

## 2 建议（供「科研（5）」与负责人）

1. 现在就把“W4、W2、供体比值的 minADE@6 与 FDE 版本”写进三份还没冻结的文本：Wayformer WOMD 模块 ②、NDPNet/DenseTNT 合同 r3、Wayformer nuPlan 第二轮（7b 前）。零前向、零额外访问。
2. AutoBot 留出集：在受保护构建派发之前，请「留出线7b」核登记里有没有这两个口径；没有就现在决定是否补登记，过了唯一接标签就只能第二次访问。
3. AutoBot WOMD 的五个 FDE 量：先查 241 上是否已有输出，再决定是否申请访问。
4. 次要口径只限定 Top-1 读法的边界，不改主终点（备忘 8.11 写法规矩 [MEMO:467–471]）。
