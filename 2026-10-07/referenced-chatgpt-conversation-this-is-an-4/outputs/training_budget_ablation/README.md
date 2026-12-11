# 固定训练预算 learning-curve diagnosis

CPU即可，本机不需要原始nuPlan-val或frozen predictor权重。复用上一轮经SHA256校验的184D特征、SF/WF各自exact gains、原100 scenes/原5fold/原三seeds。原checkpoint、native preprocessing、K=18/19和candidate pool保持不变。

仅增加连续训练预算：30条轨迹从原初始化训练到1000updates，保存50/100/250/500/1000，共150checkpoints。原2BCE+RankNet、SiLU MLP、AdamW、lr=0.001、WD=0.0001、clip5、512pairs、LayerNorm及maxscore>0的no-op决策完全不变。没有LR decay或新的tail weighting。

Wayformer论文附录确实使用约百万steps和linear decay，但backbone minibatch训练与此处80scene full-batch selector不能直接按step数比较；这里只作为训练充分度的背景，不据此断言100updates欠优化。[Wayformer Appendix B/D](https://arxiv.org/html/2207.05844v1)

## 无OOF checkpoint selection

所有30条轨迹固定完成1000updates。训练进程只读outer-train gains，保存各checkpoint的train和OOF scores/decisions。全部训练结束后，独立report才读取heldout gains。OOF曲线只用于诊断；不选择最佳step，不early stopping，不修改lr或任何超参数。没有指定最终胜出的模型；1000仅是预先固定的轨迹终点。

100updates必须精确复现上一轮本机baseline的权重及全部100个train/OOF scores。每个checkpoint保存optimizer、Torch RNG、NumPy pair-sampling RNG与原始loss trace，能够连续恢复而不是从头分别训练五次。

## 统计口径

每step每模型有1200个train scene-model observations和300个OOF observations，均覆盖原100scenes。Train对同一scene的4个in-sample folds×3seeds先平均；OOF对3seeds先平均。mean U、worst5/10%、bootstrap以100个唯一scene为单位；不把重复train曝光视为独立样本。

beneficial/neutral/worsened、swap ratio报告所有scene-model决策比例。灾难action recall定义为P(score≤0|D<−t)，t=0.1/0.5m，并保留action-weighted与defined-scene equal两版；与catastrophic selected-scene rate不同。Oracle percentile沿用上一轮定义，低为好；无正oracle headroom时未定义。

5000次bootstrap条件于已拟合模型；100→250/500/1000和500→1000的paired Δ用于曲线解释，不用于选checkpoint。SF−1mm容差仅继承上一轮探索性参考，完整连续指标和CI优先。Val100已反复用于开发，不能当独立外部验证。

## 运行

使用上一轮本机隔离PyTorch2.7.1+cpu、NumPy2.0.2、SciPy1.13.1；三worker各4threads。相同训练逻辑同时用于SF和WF。

```powershell
python -u outputs/training_budget_ablation/train.py --worker 0
python -u outputs/training_budget_ablation/train.py --worker 1
python -u outputs/training_budget_ablation/train.py --worker 2
python -u outputs/training_budget_ablation/finish.py
```

前三条使用独立进程。缓存仍在work/objective_snapshot；冻结输入包已在上一轮交付。plan.json在本轮训练前锁定。results/保留全部state、score、decision、loss trace和审计；不会覆盖旧ablation。
