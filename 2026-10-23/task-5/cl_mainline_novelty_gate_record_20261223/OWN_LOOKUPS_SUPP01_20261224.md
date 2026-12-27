# 主线总表自己补查的三篇摘要（OpenAlex 单篇记录；读的是摘要，没有读正文，不定级）
1. ARNet: Adaptive Refinement Network Using Context Filter for Motion Forecasting；2024；CVCI；doi 10.1109/cvci63518.2024.10830267；OpenAlex W4406460871；不开放。摘要转述：两阶段预测网络，分析第一阶段给出的轨迹提议，按场景差异自适应地选出与目标相关的交互，再把选出的上下文聚合起来做细化；数据集 Argoverse。摘要里没有冻结的预测器，也没有把筛上下文与直接修正输出分开比较的说法。
2. Efficacy of Early and Late Spatio-Temporal Fusion in LSTM Models for Vehicle Trajectory Prediction；2025；ITSC；doi 10.1109/itsc60802.2025.11423765；OpenAlex W7136550126；不开放。摘要转述：两个各自训练的 LSTM，一个在每个时间步并入邻车特征，一个到最后的预测层才合并，另有一个不用邻车信息的基线；数据集 NGSIM US-101；均方误差：基线 1.65，早融合 0.9874，晚融合 0.9910。比的是邻车信息在哪一层并入，模型各自训练，不是固定的预测器。
3. Vehicle Trajectory Prediction Method Based on Intention-Prediction Feedback and Residual Correction；2026；ICUS；doi 10.1109/icus70319.2026.11801745；OpenAlex W7241967459；不开放。摘要转述：一个网络里同时有两部分，意图预测的结果前馈到交互注意力层，加强关键邻车的权重并滤掉无效交互；另加一层按意图做的残差修正来补偿输出；数据集 NGSIM-LC。摘要没有说把两部分分开比较。
判断（凭摘要）：三篇都是把选择与修正合在一个训练出来的网络里的方法论文，或者哪一层融合的比较；摘要层面没有一篇是（a）要找的比较。正文没有读到，不定级。
