

读这张表时有几处口径要知道，级别怎么算由它们决定：

- **输出侧是不是“修正”。**级别括号里带“直接作答”的 {{ASUB:直接作答}} 篇，输出侧不经过冻结预测器，是让检索到的示例直接投票，或让检测器直接给答案；{{a261230211}} 的输出侧是多采样后挑一个。只认“对同一个冻结预测器的输出做修正、校准、重排或汇总”的话，剩 {{AFIX}} 篇。
- **固定的是不是学出来的模型。**{{baran2020heatindex}}、{{yang2021eto}}、{{qiu2023direct}} 固定的是计算公式。{{yang2021eto}} 是嵌套比较：只修输出，对照两端都修，没有只修输入的一臂。
- **输入侧是不是“在候选里挑选”。**在候选示例或候选视觉 token 里挑选的是 {{liu2021kate}}、{{ma2023fairness}}、{{baldassini2024micl}}、{{hu2024askgnn}}、{{chen2025transductive}}、{{trad2025ragfewshot}}、{{adapttoken2026}}、{{arxiv2611auditing}}、{{arxiv2611taskvicl}}、{{garosi2026lmmicl}}、{{narnoli2026alchemy}}、{{wang2026beyondvote}}。其中输出侧是校准或加权冻结模型输出的，是 {{ma2023fairness}} 和 {{adapttoken2026}}；其余都是直接作答。{{a261230211}} 是在 33 个修复过的条件表示里挑。
- **c5 依据的是结论句还是研究问题。**{{qiu2023direct}}、{{zhang2024biasknn}}、{{chen2025transductive}}、{{jeong2025testtimeprompt}}、{{naghiyev_adapts}}、{{a261230211}}、{{adapttoken2026}}、{{chen2026groundcount}}、{{narnoli2026alchemy}}、{{zhang2026beta}} 依据的是正文里的说明或结论句，不是一开始提出的问题。
- **拟合时的真值。**{{baran2020heatindex}}、{{phipps2020windpp}}、{{yang2021eto}}、{{qiu2023direct}}、{{mayer2024optimalplace}}、{{mayer2025complexity}} 两端拟合时对准的量不同，例如一端是天气观测，一端是功率观测。如果要求真值也相同，这六篇会降到 B 级。
- {{wang2026correctivefeatures}} 的两端用同样的协变量，但输出端修正器还用了另外构造的特征，c4 按协变量相同记为“是”。
