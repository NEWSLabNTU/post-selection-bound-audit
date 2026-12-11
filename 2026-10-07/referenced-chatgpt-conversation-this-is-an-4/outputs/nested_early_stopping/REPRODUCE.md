# 复核与复现

本轮仅用 CPU，不运行 SF/WF frozen predictor；downstream ADE 来自此前独立生成并校验 SHA256 的 exhaustive same-K gain 缓存。

运行顺序：`prepare.py` 固定协议 → 三个 `motion_worker.py` → `verify_parent.py` → `features.py` / `check_feature_domains.py` → 三个 `selector_worker.py` → `choose.py` → 三个 `refit_worker.py` → `report.py` → `audit.py` → `write_report.py` → `influence.py` → `package_results.py`。

依赖原 workspace 的 `cross_backbone`、legacy motion modules、`local_support.py`，CPU Torch 2.7.1、NumPy、SciPy。冻结输入来自 `outputs/objective_ablation_frozen_inputs_v1.zip`（展开为 `work/objective_snapshot`）及 `work/nested_assets`。原 fold 0/1/2 checkpoint 逐位重现断言还使用 `outputs/training_budget_ablation/results`。跨目录复现时须重映射 plan 及 commit 文件的绝对路径；这些绝对路径也用于记录本次运行的实际 artifact 来源。

本轮结果包的 `replay_inputs/nested_assets` 包含前端准备输入、原 donor 权重、VAE、latent stats 及 native WF 观测侧车；复制到 workspace 的 `work/nested_assets`。旧 exact gain /184D snapshot 沿用上述冻结输入包，避免重复打包。

模型和参数保持：LayerNorm184 → 64 → SiLU → 32 → SiLU → 1；2BCE+RankNet；AdamW，lr=0.001，WD=0.0001，clip=5；每 scene 每 update 512 sampled pairs；仅 LayerNorm，不估计全数据归一化统计。空动作 scene 不参与 loss 求和，但仍按完整 scene 数分母（inner=60，outer=80），与原实现相同。

`plan.json.motion_architecture` 原样保存历史 motion protocol，其中旧 selector 字段不参与本轮 selector 实例化；本轮实际配置由顶层 `selector_architecture`、loss/optimizer 字段和共享 `ranker()` 实现决定。40/60/80-scene donor 指可用训练域；其内部 motion train/validation 划分也完全限于该域，沿用原 motion early stopping。

选步候选预先固定为 50/100/250/500/1000。每个 outer fold × backbone 独立用三 seed 平均后的 80 个 inner-val scenes mean U 选步，同分选较早者；没有全局选步、OOF 选步或尾部驱动的规则修改。80-scene scratch refit 及 fixed100/fixed1000 共享初始化、训练轨迹和修复后 outer features。

指标说明：U=J0−Jselected；relative improvement=mean U/mean J0；E 与原实现一致，执行 swap 时为 U−该 scene 所有 feasible swaps 的 mean D，no-op 时为 0；G1=max(0,max D)；oracle capture=mean U/mean G1。Oracle percentile 在 G1>1e−5 的 scenes 上计算，最优 action 从榜首起的百分位，越低越好；gain 在 1e−5 内并列时取平均。Benefit/neutral/worsened 阈值为 ±1e−5m。

三 seed 各自执行一套 selector，不能当作 300 个独立 scenes。CI 先按 scene 平均三 seeds，再对 100 scenes 重采样 5000 次；控制组差异使用同 scene paired bootstrap。CI 条件于已拟合模型，不包含前端训练 seed 或整个 nested-CV 重新拟合的不确定性。worst5%/10% 与 trimmed5% 也先平均 seeds 后按 scenes 计算。

全部 100 scenes 留在主实验，包括 6 个 native candidate pool 成员不同的 scenes。预定义 WF 极端场景仅做附加敏感性，不从主表剔除、不参与选步。当前 Val100 已反复用于研发，结果仍需独立新数据确认。
