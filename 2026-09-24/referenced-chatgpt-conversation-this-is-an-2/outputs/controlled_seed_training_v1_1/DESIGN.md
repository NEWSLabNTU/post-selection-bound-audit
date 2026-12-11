# 同一训练协议、不同 seed 的受控重训 R1

本实验以两次新训练代替训练来源不完整的旧 v3/v2 对比，为后续固定预算替换的迁移研究增加同训练条件的证据。两次训练只改变整次训练的随机 seed，含预测器初始化、每轮样本排列和 dropout 随机数。其结果不能单独归因于初始化，也不能根据两个 run 估计广泛的 seed 效应分布。

## 数据角色与输入

实际上传并通过云端复核的缓存共1195个样本，来自42个 NuPlan-mini-v1.1 父录制日志。对父日志按 `SHA256(固定salt + 父日志名称)` 排序，前9个分配给开发集，剩余33个分配给训练集。划分规则不读取标签误差、模型结果或确认面板的表现。划分和样本角色均在 `prepare` 后签名冻结。

| 角色 | 样本数 | 父日志数 | 用途 |
|---|---:|---:|---|
| 新预测器训练 | 888 | 33 | 梯度更新 |
| 开发 | 307 | 9 | 每轮固定报告损失、ADE和FDE，不选checkpoint、不调参、不early stopping |
| 已观察 NuPlan-Val-v1.1 确认面板 | 100 | 100 | 训练后评估；其整个父日志集合不参与训练或开发 |

1195个样本的 iteration 和实际提取 anchor timestamp 均未保存，保持未知。本实验直接使用已核验数值缓存；不会用 scenario seed 的时间戳补造 anchor，不会声称恢复了原生样本提取全过程。场景 seed→父日志来源已核验。

每个输入保留 ego（第0行）和缓存原顺序中的前18个邻车；实现为 `agents[:19]`。997个样本从20行变为19行，其余样本不补造行；原生encoder执行批次内的mask/padding。地图与标签数组保持原值，标签监督使用前两维XY。本设置明确固定18邻车预算，但不把缓存前缀宣称为重新核验过的原生最近18车列表。

源模型结构使用此前冻结且经过旧场景复现的 SkillFormer 原生代码。配置 NUM_AGENTS=19、USE_HISTORY=False、NUM_HEADS=2、历史20帧、未来30帧、latent维数8。输入预算使用显式数值变换，不能只依赖配置字段来限制encoder实际收到的agent行数。

## 训练目标与固定组件

对第i个输入X_i和真实XY轨迹Y_i，预测器回归 z_i=f_theta(X_i)。固定VAE的后验均值提供监督目标 mu_i=mu_phi(Y_i)，固定decoder产生轨迹 hatY_i=d_phi(z_i)。phi不更新；真实轨迹编码不记录梯度；decode仍允许损失梯度传回z_i。

令固定z统计为m与s，s*=max(s,10^-4)，损失为：

\[
L_{skill}=\frac{1}{8B}\sum_{i=1}^{B}\sum_{j=1}^{8}
\left[\frac{z_{ij}-m_j}{s_j^*}-\frac{\mu_{ij}-m_j}{s_j^*}\right]^2,
\qquad L=L_{skill}+2L_{traj}.
\]

\[
L_{traj}=\frac{1}{60B}\sum_{i=1}^{B}\sum_{t=1}^{30}\sum_{c\in\{x,y\}}
\ell(\hat Y_{itc}-Y_{itc}),\quad
\ell(e)=\begin{cases}\tfrac12 e^2,&|e|<1,\\ |e|-\tfrac12,&|e|\ge1.\end{cases}
\]

该联合损失与冻结原生Wayformer.forward实现逐项核对，GPU smoke还数值比较同输入的原生loss与记录分量的loss。不是直接轨迹head重训，也不更新VAE。

VAE SHA256：`2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`。

z统计 SHA256：`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`。

两者由既有mini训练资产固定，不重新根据开发集/确认集估计。既有VAE或z统计可能曾接触此次mini开发轨迹，因此父日志互斥仅适用于新预测器的训练/开发角色，不能称全组件从未见过开发数据。

## 两个run的共同条件

| 条件 | 固定值 |
|---|---|
| seed | 20261003、20261004，各独立初始化预测器；不加载旧v2/v3预测器权重 |
| 训练轮次 | 完整70轮；无early stopping |
| batch | 16，drop_last=False，workers=0，FP32 |
| 更新预算 | 每轮56次，最后批次8样本；每run3920次，共7840次 |
| 优化器 | AdamW，初始配置lr=3e-4，weight decay=1e-4，eps=1e-4 |
| 梯度裁剪 | 全部可训练参数的L2范数上限5 |
| 调度 | 原生epoch步进OneCycle，max_lr=6e-4，steps_per_epoch=1，epochs=70，pct_start=0.1，div_factor=25，final_div_factor=100；每轮完成后step一次 |
| 确定性 | deterministic algorithms开启，cudnn benchmark关闭，TF32关闭，CUBLAS_WORKSPACE_CONFIG=:4096:8 |
| 主checkpoint | 固定第70轮结束state；不从开发ADE最小值或确认结果选取 |
| 运行安排 | 同一张4090顺序运行，独立进程、独立状态；smoke优化状态丢弃 |

OneCycle创建时会设置实际第一轮lr。每轮记录起始lr和结束step后的lr，不把配置lr=3e-4误当70轮的固定lr，也不把调度器改为每batch步进。

这是新的、明确记录的受控训练协议。固定父日志划分、缓存前缀预算、drop_last=False等不能称为对旧训练的完全复刻。原生参数初始化/架构和损失沿用冻结代码。

## 完成标准、可检验内容与边界

CPU准备复核数据哈希、原生代码、冻结VAE/z、父日志排除、输入变换并保存contract。GPU smoke使用100次独立丢弃更新，检查：同seed初始参数相同、异seed参数不同；轨迹损失对z有非零有限梯度；encoder和latent regressor有活跃梯度；VAE不更新且保持eval；loss与原生一致；checkpoint被现有FrozenSkillFormer严格加载后无标签推理一致。另用两次丢弃更新验证同一断点恢复后的下一次更新是否在参数、损失、全部RNG、shuffle、学习率上完全一致。吞吐估计同时包含训练更新和一次完整mini开发评估，仍不包含磁盘写入和排队波动。

训练每轮保存完整模型、optimizer、scheduler、Python/NumPy/Torch CPU和CUDA RNG、shuffle generator状态。显式resume恢复最近完整轮；未完成轮从上轮状态重跑。每轮888样本/56更新、最终3920更新与冻结组件不变均检查。最终严格加载通过后标记complete。

训练后才在既有100场景上做跟进评估：固定完整r=1动作域和既有Top-5%口径，比较两个新seed之间的双向迁移，报告实际收益、相对随机额外收益和排序关联。此工具生成两新模型配置，不启动该评估；既有100场景结果已观察，后续不重新叫未观察独立确认。

两run可检验特定受控协议下是否仍出现headroom与迁移差别，不能证明agent影响具有模型无关的真实价值、不能判定所有selector不可行，也不能把旧v3/v2迁移失败的原因归结为seed。两run之间的差异本身需要在后续相同输入/动作/指标下测量，训练通过不是研究结论成立。
