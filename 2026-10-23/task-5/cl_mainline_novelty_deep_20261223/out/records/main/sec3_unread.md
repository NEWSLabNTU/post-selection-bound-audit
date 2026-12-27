## 三　未能访问、只读了摘要、以及读过但没有做卡片的

### 3.1 题目或摘要涉及两侧、但正文读不到的

这些都不定级，也不能据此说它们“没有做比较”。

| 论文 | 状态 |
|---|---|
| Peisen Yang，Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation，Zenodo 2026，doi:10.5281/zenodo.23266553 | 只读过摘要；文件封存到 2027-10-09 |
| Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting，Zenodo 23137015 | 未能访问；记录已撤下（HTTP 410） |
| Bouveresse 等，Standardization of Near-Infrared Spectrometric Instruments，Analytical Chemistry 1996，doi:10.1021/ac9510595 | 未能访问；摘要内容来自检索结果的转述 |
| Direct standardisation 与 slope/intercept 的比较，Analyst 1998，a706694e | 未能访问（403）；题目来自检索结果，未核对 |
| Casanueva 等，Direct and component-wise bias correction of multi-variate climate indices，Climatic Change 2018，doi:10.1007/s10584-018-2167-5 | 只读过摘要；Qiu 2023 引用它时称为直接与间接方法的检验 |
| Chen 等，Climate Change Impact Studies: Should We Bias Correct Climate Model Outputs or Post-Process Impact Model Outputs?，Water Resources Research 2021，doi:10.1029/2020WR028638 | 只读过摘要（403） |
| Yuan 与 Wood，Downscaling precipitation or bias-correcting streamflow?，Water Resources Research 2012，doi:10.1029/2012WR012256 | 未能访问（403） |
| Kang 等，Comparison of pre- and post-processors for ensemble streamflow prediction，Atmospheric Science Letters 2010，doi:10.1002/asl.276 | 只读过摘要；同一作者 2008 年的韩文会议稿读过正文，见 3.3 |
| Bourgin 等，Investigating the interactions between data assimilation and post-processing in hydrological ensemble forecasting，Journal of Hydrology 2014 | 只读过摘要；开放库页面有人机验证，没有绕过 |
| Refsgaard，Validation and intercomparison of different updating procedures for real-time forecasting，Nordic Hydrology 1997 | 未能访问（403） |
| Simulated real-time intercomparison of hydrological models，WMO-No. 779，1992 | 没有找到开放全文 |
| Manley、Douglas、Pirt，IAHS Publ. 129，1980 | 没有找到开放全文 |
| Zhang 等，Quantifying the contributions of hydrological pre-processor, post-processor, and data assimilator…，Journal of Hydrology 2025，doi:10.1016/j.jhydrol.2024.132611 | 未能访问（403） |
| Kim、Kwon、Han，Intercomparison of joint bias correction methods for precipitation and flow…，Journal of Hydrology 2022，doi:10.1016/j.jhydrol.2021.127261 | 未能访问（403） |
| Ma、Liu、Peng，WRF-Chem 初值同化与深度学习输出订正的比较，Environment International 2025，doi:10.1016/j.envint.2024.109199 | 只读过摘要（403） |
| Tiwari，Influence of Bias Correction of Meteorological and Streamflow Forecast on Hydrological Prediction in India，Journal of Hydrometeorology，doi:10.1175/JHM-D-20-0235.1 | 只能读到开头几页，没有读到结果 |
| Joensen 等，Model output statistics applied to wind power prediction，EWEC 1999 | 只有书目记录 |
| Baecke 等，Investigating the added value of integrating human judgement into statistical demand forecasting systems，IJPE 2017，doi:10.1016/j.ijpe.2017.05.016 | 只读过摘要 |
| Omer Gotfrid，Adapt the Data, Not the Model: Input-Space Adaptation for Frozen Time-Series Predictors，ICML 2026 | 只有海报和摘要页可读 |
| Elias Bürger，Covariates Without Retraining: Efficient Conditioning of Time Series Foundation Models，NeurIPS 2026 | 只读过摘要 |
| Barras 与 Gauvain，Feature and score normalization for speaker verification of cellular data，ICASSP 2003；Zheng 等，A Comparative Study of Feature and Score Normalization for speaker verification，2005 | 未能访问 |
| Snoek、Worring、Smeulders，Early versus Late Fusion in Semantic Video Analysis，ACM MM 2005 | 只读过摘要；同组同年的 TRECVID 报告读过正文，见卡片 {{snoek2005trecvid}} |

### 3.2 派发件点名、但没有读到正文的

- ARNet（doi:10.1109/CVCI63518.2024.10830267）：IEEE 返回空页，没有找到开放副本。
- Who are my neighbors?（doi:10.1145/3267851.3267875）：ACM 返回 403，KTH 开放库拒绝访问。
- 归档里的 Beyond Accuracy（Park 等，NeurIPS 2026 海报 139732）：只有海报页和摘要。

### 3.3 读过正文、没有做卡片的

C 级卡片上限是 15 张。下面这些也有某种两侧数字，但信息不同，或者一侧不是真正的改输入或改输出：

{{CSTAR}}

逐篇看过、但按口径不算这种比较的，主要有：

{{CNONE}}
- Parting with Misconceptions about Learning-based Vehicle Motion Planning，2023：各臂是不同的规划器。
- Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective，2021：没有把两侧数字放在一起。
- Safety-compliant Generative Adversarial Networks for Human Trajectory Forecasting，2022：信息没有对齐，输入一侧重新训练。
- A generic diffusion-based approach for 3D human pose prediction in the wild，2022：修复输入和细化输出都做了，但分别在有遮挡和无遮挡两种条件下报告。
- Rethinking the Open-Loop Evaluation of End-to-End Autonomous Driving in nuScenes，2023：用自车状态训练一个小网络，与别人的模型比。
- Is Ego Status All You Need for Open-Loop End-to-End Autonomous Driving?，2023：没有选择输入的一臂。
- Diverse Yet Consistent: Context-Guided Diffusion with Energy-Based Joint Refinement for Multi-Agent Motion Prediction，2026：各部件一起训练，联合项在推理时怎么用没有写清。
- 下面几篇只有一侧，没有见到两侧比较：Neuro-Simulator（arXiv:2612.07028）、Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient（arXiv:2405.13152）、R-Pred（arXiv:2211.08609）、Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs（arXiv:2606.26424）、GEAR（arXiv:2609.13778）、Vehicle Trajectory Prediction via Neural Fusion of Multiple EKF-Based Trajectory Candidates（arXiv:2609.19813）、Velocity Re-estimation Amplifies Motion Forecasting Errors under Tracking Noise（arXiv:2612.02303）、Improving Multi-Agent Motion Prediction With Heuristic Goals and Motion Refinement（Conde 等，CVPR 2023 Workshop）。

### 3.4 其余只读了摘要或未能访问的

按状态分列；题目和编号按检索结果给出，没有逐条打开核对。

{{UNREAD}}
