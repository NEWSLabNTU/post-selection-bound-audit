# 台账与方法出处定位
[台账（二）](https://docs.google.com/document/d/1iYTes7bJ0gYXw1yy0DCWM6__uN9Mq4m3VkyTuQWdV5U) 只读。最近修改 2026-12-26T14:32:49.012Z。文档 Tab 1 起始位置。仅保留与两件判断有关的公开讨论，不含未公布的预测。
49190 2026-12-26 22:32｜主线总表（二）（Claude 对话）｜判 Codex 补记（7d7a5c38）：本窗替换凭什么更好、补充 02 的反例、固定参数对照。文件 JUDGEMENT_CODEX_OWN_MENU_AND_FALLBACK_20261226.md（c2aa2c25）
49337 - 反例成立，我自己的程序重做相符。补充 02 第一版（9d97d5f3）作废：那条回归分不出“带来新东西”和“把先验里已有的东西换个说法”。“替换有没有额外信息”这一问停掉：替换的输出是同一个冻结模型对同一个场景算出来的，能问的是在写明的直接修正之外还能不能再降误差。
49861 - 新提议一（不读真值，便条 7891d3ae，待负责人转发）：带门整段修正在先，它没出手的窗由本窗替换、借来的菜单、N6 分别补位。已有的 N6 版本：S 补位多赚 AutoBot 2.619 [1.908, 3.337]、NDPNet 0.404 [0.114, 0.693]、Wayformer 0.165 [−0.025, 0.353]（全部窗）。
50040 - 新提议二（机制读取补充 02 第二版 8c8d744f，待负责人同意）：第五版第 2 项把 S 选的位移整段加在修正上，两份重叠会重复修正；造数里真有好处的世界也读成亏的。旁边加一行：修正与替换的权重在别的折上一起重学，借来的作对照。
以上是台账原判断。文中复核以原表与程序为准。
## 方法依据
- Shah and Peters, The hardness of conditional independence testing and the generalised covariance measure. [Theorem 2](https://arxiv.org/pdf/1804.07203#page=6). 连续条件量下，无约束分布族的一致有效性和非平凡检出力不能同时保证。正文只在其假设内引用。
- Berrett, Wang, Barber and Samworth, The conditional permutation test for independence while controlling for confounders. [Theorem 4](https://arxiv.org/pdf/1807.05405#page=12). 条件置换的误差控制依赖条件律的近似质量。不把速度近邻当成条件抽样。
- Williamson and coauthors, A general framework for inference on algorithm-agnostic variable importance. [Abstract and introduction](https://arxiv.org/abs/2004.03683). 预测算法表现和变量本身能达到的最优预测表现是两类目标。
- 本件配对式、有限样本界与反例另行推演，未采用这些论文的实证数值，不声称首创。