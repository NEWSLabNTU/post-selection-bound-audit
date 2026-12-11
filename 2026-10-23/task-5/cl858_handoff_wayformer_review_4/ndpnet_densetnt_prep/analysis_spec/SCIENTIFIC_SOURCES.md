# Scientific source notes

Targeted read of the two live documents. Paragraph indexes below are from these versions. Earlier outcomes have their original model and data scope.

## 假设与推理台账

Document 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU, revision AHj4eMQr674AFBHR7Y2dld1GMokmF_uMqFG3iZFTMOw37-7wsFDNMJX-gtKwDdGN1X6bu65KAjQ8pp72An3CKTH-0NAa0hXY1jTWZMpEkAU.

- 531 — H1 额外前向是否带来可兑现的误差增量信息：未获支持；事后对比中 F3、F2 相对 F1 的带上端都 < Δ；增量主要在 S0 自己的 6 个模态（F1），不在额外前向（CL248）。

- 17518 — CL253（11-18 10:26，报告 45a7877d…，60 / 60 个交付文件 SHA 与 SUMMARY 抽查已核；回归核对逐位通过）：五个终点的三系统平均全部为丁。E1 = S(F3) − S(F1) = −2.12 [−4.26, +0.02]；E2 = CG(F3) − CG(F1) = −0.12 [−1.95, +1.72]；E3 = 投票 − 概率差距 = +0.12 [−1.70, +1.93]；E4 = −2.24 [−4.41, −0.07]；E5 = −1.48 [−3.33, +0.36]。按规格 6.1 事先写定的读法：关闭。结论（范围照规格）：在 AutoBot、nuPlan dev 上，线性特征、投票、门槛三种使用方式下，换对象的前向相对一次前向都没有 ≥ Δ 的可兑现增量。单系统上 E3 有两颗种子为戊，只作描述。状态：主假设“额外前向带来增量信息”在所检验的范围内被否定。注意区分：这里否定的是换对象前向作为信息来源；换对象前向作为执行器的价值见 H10，结论相反。

- 20961 — H4 事后空间大小不代表决策时可兑现价值（论文核心观点之一）

- 29325 — H10 方向先验 + 换对象作为有界执行器（选择的可兑现价值）

- 29357 — 表述：用一次前向的特征（F0：S0 与 ctx）学到残差的方向，把它放大成先验交给选择（S-PI-c），选择在修正基线之上还能兑现 ≥ Δ 的收益，并且明显超过用同一信息做的设门槛修正。机制（推断）：先验幅度远大于动作偏移时，打分近似于“动作偏移在预测误差方向上的投影”，选择只用方向、不用幅度；动作幅度由换对象的菜单限定，而且都是模型自己会给出的轨迹，所以方向预测有噪声时不会像直接修正那样被幅度放大。信息来自一次前向，换对象的前向只作执行器。

- 285915 — 2026-11-28 11:46 CL699–CL703：负责人 11:39 的四条意见（cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md，b1fe327b…，commit_gate PASS），植入信号灵敏度对照的一页设计（cl700_planted_signal_design\DESIGN_PLANTED_SIGNAL_20261128_r2.md，9e1cec8a…，13 条引用核对通过），问询包（cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r2.md，5bf5dc51…，26 条引用核对通过）与两份派发（d532c061…、 53592e28…，待负责人发送），封存判断 c058de8c…

- 286301 — - 原话四条：三个成分同意，加第四个成分机制；校准参照不作灵敏度对照；灵敏度不能只靠收益空间和带的半宽，先查记录里有没有策略管线的植入信号对照，没有就写一页设计，档位和信号形式问询后再定；MTR 及后续模型含第二轮与噪声对照，补设计页 8.6 节。

## research journal

Document 13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk, revision AHj4eMTp11YC-5FixgsILW2PrBygCXCTSdj6Tpxod0goqVnrzNT-gLQo38mqO_aFiXh6iWN3WhDSPJX8hXkpuX0HIoW7gjkijb6ORtVoLlA.

- 580875 — - 第三模型：Codex Dot 以公开权重和合成数据对 MTR、DenseTNT、NDPNet 做了可行性探路（用户说明：只是必要性探路，因未给数据集故只能用合成数据）。

- 582546 — - 我的错误：第三模型上跟随 Codex 的前提与议程，并在其上添加登记外的新设计；说“DenseTNT 的栅格输入谁来训练都一样”是错的（栅格是 M2I 那份权重的变体，原版是向量化）；审预查请求时没用包装器的禁词规则先过一遍就写“可发”，多费一轮；把 CL308 终审与 CL447 短记录列为未办而没先查交接（两项早已结案）；commit_gate 被拒两次（一处匹配计数按行算、一处摘要未绑定）。

- 583384 — - 负责人 20:20 的意见：MTR 在 142 用 A100 训（40 轮），显存够时或可共卡；先走不对称方案（AutoBot、Wayformer、MTR 两个数据集都训，DenseTNT 与 NDPNet 先在 WOMD；后一句是我的理解，待他确认）；对象数计数可以做；MTR 确定性若无把握就问询一轮。

- 588447 — - 组会报告只写实质结果：AutoBot 单样本装批稳健性，以及选定 MTR、DenseTNT、NDPNet 检验 UniTraj 特异性。
