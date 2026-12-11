# Fixed-architecture SF/WF objective ablation

本轮只需CPU；不执行native predictor forward。复用冻结100 scenes、SF K18/WF K19各自原生pool的184D features和exact gains。原先已运行的baseline与诊断数据保持不变。

## 预锁定四个loss

令 `s` 为action score、`D`为该backbone自己的exact gain，`τ=0.1m`。BCE只用原有 `|D|>1e-5` actions；RankNet仍为每scene每update独立有放回采512 pairs，忽略 `|Da−Db|≤1e-5`。

所有加权项采用 `sum(w*loss)/sum(w)`；每scene等权，总loss保留 `2*BCE+RankNet` 系数。

| Variant | BCE action weight | RankNet pair weight |
|---|---|---|
| Baseline | 1 | 1 |
| Magnitude BCE | `1+abs(D)/τ` | 1 |
| Magnitude RankNet | 1 | `1+abs(Da−Db)/τ` |
| Tail combined | `1+relu(−D/τ)^2` | `1+relu(−Da/τ)^2+relu(−Db/τ)^2` |

两模型使用完全相同的函数、常数和归一化。Tail权重连续，没有在−0.1/−0.5m处硬切换；这些阈值用于结果诊断，τ仅是物理单位尺度。本轮不做OOF驱动的权重、阈值或超参数搜索。

## 锁定训练与数据

- 原100 tokens、anchor、scene ordering、原5fold和motion cross-fit features；保留6个native candidate成员不同场景。
- LayerNorm184 → Linear64 → SiLU → Linear32 → SiLU → Linear1，14,321参数。
- AdamW lr0.001、weight decay0.0001、100 full-batch updates、clip5、512 pairs、EPS1e-5；原三seeds。
- LayerNorm only；无新z-score或feature normalization。原score最大值>0执行单swap，否则no-op。
- CPU4 threads/worker，禁用CUDA；共4loss×2backbones×5fold×3seed=120个主rankers。
- 本机CPU主实验的120个模型全部重新训练，四组初始化一致。Windows与旧Linux有微小浮点参数差异；完整600次baseline OOF选择和U精确复现，且本轮baseline权重与独立本机baseline核验逐位一致。服务器部分结果不混入主表。
- 训练只读当前fold train gains；OOF scores/decisions先固定保存，独立report阶段才读取heldout labels计算指标。

## 独立train-only upper-bound probe

对SF/WF对称使用fold0、seed20261006、baseline loss、1000 updates。保存100/250/500/1000-step curves与train action scores；100-step结果要求与主baseline相同。不做probe OOF评估，不将它与100-step四组主ablation混合。

原baseline已经对全部train actions计算BCE；probe继续全量动作训练，RankNet pair sampling仍为512，不宣称穷尽所有pairs。该probe只检验当前优化设置下的in-sample拟合能力，不能单独证明架构或representation充分/不足。

## 指标口径

主表保存mean U、relative ADE improvement、E/G1/capture、beneficial/neutral/worsened、执行swap比例、D<−0.1/−0.5m的catastrophic selection rate、oracle-action percentile rank（0最好、100最差）、fold/seed分解及CI。

Worst5%/10%为先对每scene的3seed U求均值，再取100scene中最差5/10个的均值；另逐seed保存worst5/10。保留no-op和无合法swap场景。

Train与OOF catastrophic-action recall定义为 `P(score<=0 | D<−t)`，即被正确压到no-op阈值下的严重negative actions比例；报告action加权和scene等权结果，不与catastrophic selection rate混淆。

Bootstrap先seed平均，再对100scene做5000次重采；新loss vs baseline另报同scene的paired delta CI。CI条件于已拟合OOF模型，不包含重新训练不确定性。

探索性screen预先定为WF meanU>0且相对baseline改善、SF deltaU≥−1mm；同时报告paired CI是否支持WF改善及SF的−1mm noninferiority界限。这个1mm界限是本轮明确的实用筛选容差，不是已验证科研标准；完整连续指标始终保留。此Val100反复用于开发，四组结果不能当独立外部验证或因果证明。

## 本轮实际执行：本机CPU

用户已授权使用本机CPU加速。使用PyTorch 2.7.1+cpu、NumPy 2.0.2、4 threads/worker、PASSIVE等待；SF/WF共用train_local.py与losses.py。plan.local.json仅修改数据/输出路径和执行平台，四组loss及超参数沿用预锁定plan.json。

不需要原始nuPlan-val数据库或backbone checkpoint：训练使用冻结feature/gain缓存；本轮不进行native predictor forward。原始数据库和frozen backbone仍保留在服务器。独立baseline portability报告说明参数并非跨平台逐位相同，600次选择和U均复现。

在工作区运行：

```powershell
$env:CUDA_VISIBLE_DEVICES=''
$env:OMP_WAIT_POLICY='PASSIVE'
$env:KMP_BLOCKTIME='0'
python -u outputs/objective_ablation/train_local.py --model SF
python -u outputs/objective_ablation/train_local.py --model WF
python -u outputs/objective_ablation/finish_local.py
python outputs/objective_ablation/write_chinese_report.py
```

前两个命令在独立进程执行。数据快照位于work/objective_snapshot；本机隔离runtime位于work/torch271。重建环境需要相同版本的PyTorch CPU、NumPy、SciPy；跨机器迁移时更新plan.local.json中的路径。结果包解压到outputs，冻结输入包解压到work/objective_snapshot；该输入包包含原baseline权重/scores/summary，以及本机baseline核验权重。迁移时将plan的local_baseline_validation路径指向快照内同名目录。更换平台时应先重新执行baseline核验，不能假定权重逐位一致。

## 原服务器执行方式（保留参考）

服务器代码目录：`/root/autodl-tmp/objective_ablation_code_v1`。配置、cache/source hash与输出目录见plan.json。既有CPU环境：`/root/autodl-tmp/envs/confirmation/bin/python`。

```bash
cd /root/autodl-tmp/objective_ablation_code_v1
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=4
export MKL_NUM_THREADS=4
/root/autodl-tmp/envs/confirmation/bin/python -m unittest discover -p test_losses.py -v
/root/autodl-tmp/envs/confirmation/bin/python run_all.py
```

run_all.py以独立CPU进程运行SF/WF workers；每组完整产物包含ranker权重、80train+20OOF scores、decisions、training curves与commit hashes，可在同源同plan下恢复完整模型。原始数据、checkpoint与feature donors不在交付包中，仍需已授权服务器现有资产。

本地单元验证已通过：baseline loss/value/gradient及sampling RNG精确复现、连续权重与严重性、四loss有限梯度。实际实验状态见STATUS.md；最终数值与完整统计见实验结果.md和results_local_cpu/tables。
