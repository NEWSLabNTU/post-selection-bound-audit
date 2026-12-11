# 训练遍历预算与干净 motion donor 重训候选

**DRAFT_NOT_APPROVED / NOT_EXECUTED / 2026-10-23**

目的：把正式预测器训练预算从默认 epoch 改写为可审计的样本遍历量，并在旧 `future16` donor 训练身份无法闭合时保留一个干净重训候选。本稿不冻结超参、不授权训练或 GPU 使用，也不改变 v1.2 的数据边界、模型门或 confirmation 规则。

## 1. 数据边界与计数单位

v1.2 第22–39行规定唯一边界为 `split_registration_v2`：`train_pool_v2` 为139 vehicle-days/564 recordings，`development_v2_full` 为40/146；confirmation 与 sealed 在规定阶段前关闭。正式预测器的梯度更新只读 train；dev 只用于有限学习曲线的预算/检查点选择和既有开发门，不反向加入训练。选择完成后，confirmation 仍只做一次冻结评估。

主预算单位定义为累计 **sample exposures**：每个进入优化器损失的 target-window 计一次；同时记录唯一 window/target 数、累计 optimizer steps、实际 batch size、梯度累积、丢弃/重复次数、GPU active hours 与墙钟时间。`effective traversals = cumulative sample exposures / frozen eligible training population size`。同一场景的多 target、相邻窗口及重复遍历高度相关，不能把 exposure 数冒充独立样本量或用 `sqrt(n)` 推断精度。epoch 仅可作为日志中的派生别名，不再决定预算。

## 2. 有限 dev 学习曲线 pilot

在读取任何 dev 损失前登记一个有限、单调递增的 traversal 观察网格。候选生成规则为几何网格 `E_j = E_min * 2^j`，并显式登记 `E_min`、点数 `J`、硬上限 `E_max`；这些数值须根据一次不看损失的 DataLoader/前后向可行性测量和可用 GPU 配额另行批准，不能看曲线后增点。每个观察点保存 checkpoint，并在同一冻结 dev manifest、同一指标与同一 vehicle-day 聚合规则下评估。除非出现非有限损失、OOM、完整性错误或预先批准的资源硬停止，pilot 跑完全部登记点，不用临时“看起来收敛”停止。

最小选择规则候选：以预先指定的主验证损失取有限网格中的最小值；完全相等时取累计 exposure 更小者。若希望用“进入最优值容差的最早点”减少过训，则容差的数值和尺度必须在看 dev 前批准，不能事后按最漂亮的曲线选择。所有点的 train/dev 损失、分组分布、学习率、样本顺序摘要、checkpoint hash、失败与资源用量全部保留；选择后的 dev 数值是模型选择证据，不是无偏泛化成绩，也不能据此无限追加网格。

原生 AutoBot 小 H5 的 advisory-cold 约129–143 samples/s、repeat约497–504 samples/s，只覆盖96个源场景、1,024个固定读取样本和约914.65 MB集中布局。它不能代替全量随机/分块 DataLoader 吞吐，更不能直接换算训练工期。正式 pilot 必须另测真实 sampler、batch、workers、HDF5 cache、H2D、forward、backward、optimizer 与验证开销；I/O和计算可重叠，分别记录阶段时间与端到端 step 时间。

## 3. 干净 `future16` donor 候选

旧 donor 审计继续保持 **HOLD**，不因提出重训而追认其干净。现有 Q2 路径在 `upstream/data.py:118–123` 用不含 labels 的历史 `obs` 调 donor，再由 `future_features` 与 `build184` 组成 `shared120 + future16 pair = 184D`；`features.py:48–53`只约束 descriptor 为 `(N,16)`。本地缺少 `legacy_core.future_features` 的完整生产实现，因此16维语义、时域、归一化及所有输入依赖仍须先补齐并测试，不能只按名称认定安全。

推荐的干净候选边界：

1. 在 `train_pool_v2` 内按 vehicle-day 预先固定 donor-fit/donor-validation 或 K-fold 身份；任何 donor 梯度、normalizer、early-stop、预算与 checkpoint 选择均不得读取 development、confirmation 或 sealed。
2. 用 train 内部验证折运行与上节相同原则的有限 traversal 曲线，锁定 donor 预算；随后可在全 train 上按锁定 exposure 数重训最终 donor。若 selector 在 train 上也学习，应给其使用 donor 的 train-OOF descriptors，避免同一 donor 对自身训练样本产生表面过好的辅助特征；固定的 full-train donor 才用于 development 和以后冻结推理。
3. donor checkpoint、代码/配置、每折 train/validation vehicle-day、输入字段、目标定义、mask、normalizer 拟合池、随机种子、选择规则和全部 hash 必须形成可集合求交的 manifest。development 上只评估已冻结 donor/selector，不再借 dev 重新调 donor。
4. 不预设 donor “便宜”。执行前需验证真实架构与参数量、训练 exposure/steps、峰值显存、GPU active hours、失败恢复、16维缓存大小，以及缓存生成和在线路径各自需要的 donor forward 次数/时延。还要比较120D history-only与184D候选的有限开发表现和端到端成本；不得因旧 donor HOLD 就先验宣布 `future16` 有效或无效。

## 4. 批准点与停止边界

正式运行前至少需批准：（1）预测器 traversal 网格数值、硬上限和主验证指标；（2）donor 架构/目标及 `future16` 完整实现语义；（3）train 内 donor 折与最终 refit 规则；（4）真实端到端测量配置和 GPU/存储上限；（5）checkpoint/曲线/身份 manifest 模式。任何 confirmation 读取仍受原7b边界约束。若 donor 实现、身份或成本证据无法闭合，结论是保持120D候选并继续HOLD，而不是临时扩大数据、超参搜索或删除失败记录。

## 证据定位

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:22–39,143–152,182–190,194–198`：数据边界、模型门、ETA与开发选择限制。
- Q2 `upstream/PROTOCOL.md` SHA256 `c200b3bf650159914d5ef19a94c2982ab3986382793ee8fc0608f33c392441a8`：旧固定 donor、184D与有限 checkpoint历史设计。
- Q2 `upstream/data.py` SHA256 `ac7fe27e597653badbbb518ac6fc88757c44d29a04c878f9299d76dc220213fb`；`features.py` SHA256 `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988`；`train.py` SHA256 `8be472b5f0d9730114478a7e07d5d7d17200ace945fc2776dc08a68469c7d0ed`。
- 当前 donor HOLD 报告：`research_execution_2026-10-23/donor_audit/FUTURE16_DONOR_REUSE_AUDIT_2026-10-23.md`。
