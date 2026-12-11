# 最新 selector 代码级上下文

核对日期：2026-10-07。本文以本地原始包、历史对话恢复脚本及已下载实验 protocol 为依据；没有核查服务器实时文件或运行新训练。

**当前主参照是：v2 折内 motion futures → 184D action feature → LayerNorm184/64/32/1 → BCE2RankNet → score>0 才执行一次 swap。** Coverage 等手工分支已退出当前研究主线；本文保留相关脚本仅用于追溯 BASE。

## 1. 实现由三层组成，不能只复制 v1.1 的训练器

| 层 | 真实代码入口 | 当前作用 |
|---|---|---|
| 特征与动作定义 | `source_snapshot/skill_future_selector_v1_1/core.py` | `valid_rows/history_features/shared_features/pairs/future_features/selection_features/action_axes/action` |
| frozen feature frontend | `source_snapshot/skill_context_selector_v2/context.py`、`motion.py`、`workflow.py` | 生成每折 train/test 的 cross-fit X184 |
| 最新 baseline scorer | `source_snapshot/ranking/run_rank_final5_v1.py` | 历史 5-fold RANK_ONLY 与 BCE_RANK_NOOP；后者数学上是 BCE2RankNet |

v1.1 `learning.py::selector_fit()` 是旧回归训练器：184→32→16→1、ReLU、训练集加权 z-score、D/0.02、SmoothL1 + 0.1×含固定零分 no-op 的 softmax soft-label cross-entropy。它不是最新 BCE2RankNet。

v2 `workflow.py` 仍调用这个旧 regression scorer，保存的 `context_skill.pt` 也不是后来的 ranking 模型。最新 ranking 实验独立读取 v2 X 缓存，替换 scorer，保持 frontend 和 D 固定。

## 2. 184D 的精确列布局

令 N 为按历史距离排序后的候选池大小，K=18，A=18(N−18)。`X.shape=(A,184)`。

| Python slice | 维度 | 内容 |
|---|---:|---|
| `0:5` | 5 | action rank / 候选数 |
| `5:69` | 64 | 16D history descriptor 的 `[h_o,h_i,h_i-h_o,abs(h_i-h_o)]` |
| `69:88` | 19 | baseline 前18个 history descriptor 的逐维均值16D + ego3D |
| `88:120` | 32 | current8D 的 `[q_o,q_i,q_i-q_o,abs(q_i-q_o)]` |
| `120:136` | 16 | outgoing future descriptor |
| `136:152` | 16 | incoming future descriptor |
| `152:168` | 16 | incoming − outgoing future descriptor |
| `168:184` | 16 | absolute difference |

因此 shared120=5+64+19+32，future pair64=4×16。不是把完整136D agent feature做四次拼接。

5D rank 的顺序为：

```python
[(o+1)/18, (i+1)/N, (i-o)/N, N/100, (N-18)/100]
```

history16 的顺序为：

```text
last_valid_x, last_valid_y,
history_mean_vx, history_mean_vy,
last_distance, minimum_history_distance, mean_history_distance,
pedestrian, vehicle, bicycle,
last_speed, mean_speed,
sin(last_heading), cos(last_heading),
valid_frame_fraction, valid_history_duration
```

history velocity=`(last_xy-first_xy)/(last_timestamp-first_timestamp)`，distance 是相对当前 ego anchor 原点的 xy 范数；不能误写为对每个历史时刻的移动 ego 距离。有效帧由历史列5:8是否为合法 one-hot 判定，每个候选至少两帧。

19D context=`mean(history16 of baseline18)` + `ego[-1,3]`、`ego[-1,4]`、`ego[-1,6]`。后三项沿原生 schema 分别为 ego 纵向速度、纵向加速度、角速度。

current8 的顺序为：

```text
current_x, current_y, current_vx, current_vy,
sin(current_heading), cos(current_heading), current_available, vehicle
```

**更正概括：shared120 没有完整的 pairwise current acceleration block，也没有显式 sin/cos(heading_i−heading_o) block。** 当前 q pair 使用上述8D的差与绝对差；ego scalar acceleration 在19D context，更多 acceleration/yaw/relative-heading 信息属于 v2 motion frontend。

## 3. future16 与 ego reference 的真实定义

入口：`future_features(inputs, trajectories, static=False)`；trajectories 为候选30步、10Hz预测，位于当前 ego anchor 的 +Y-forward frame。

```python
t = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
idx = [4, 9, 14, 19, 24, 29]
ego_cv(t) = ego_present[:2] + t * ego_present[3:5]
rel = candidate_prediction[idx] - ego_cv(t)
d = norm(rel, axis=-1)
change = current_distance - d
F16 = [d[6], change[6], min(d), t[argmin(d)], max(change), rel[-1,0]]
```

- ego reference 是当前速度的 CV 外推，**不是 ego future GT，也不是下游轨迹**。
- min distance / time-to-min / max reduction 只在六个采样点计算，不是全部30帧。
- `max(change)`不截断到0；可能为负。distance reduction单位为米，不是closing rate。
- final lateral 是 +Y-forward 坐标中的 x 差，正负沿原实现；不要另行翻转左右符号。
- v1.1 修正将 ego body velocity `[vx_body,vy_body]` 转为 `[-vy_body,vx_body]`，只修改 `ego_present[3:5]`。候选位置/速度从世界坐标旋转到当前 ego frame。

## 4. frozen motion frontend 与 cross-fitting

最新 ranking 的 X 来自 `skill_context_selector_v2`，并非直接运行 v1.1 单车146D MLP。

- `build_context(inputs)`：每个 token 为20个过去时刻+当前时刻，共21×19D；只读观测。动力学用精确 `history_times`；estimated acceleration及yaw rate用固定asinh缩放。
- 共享 causal Conv1D：hidden64、kernel3、dilation1/2/4；masked mean + last valid读出。
- 一层4-head interaction：每个候选读取 ego + 最多8个当前可见 peer；relative geometry8D；随后64→32→8输出 normalized latent。
- latent 经冻结 z statistics 反标准化，再通过冻结 SkillFormer VAE decoder 得到30×2 future，并转回 ego anchor frame。
- `skill_eligible=current_available & vehicle`；非vehicle或当前缺失候选维持CV预测。当前缺失状态由历史最后两有效帧外推，不能根据未来可见性决定 eligibility/fallback。
- 所有候选先预测未来；不能因动作不同而重新换候选预测上下文，否则不再是同一套固定 action features。

外层：100 scenes / 100 parent groups，5-fold，每折80训练、20测试。每个 outer-train 内4-fold motion cross-fit：60日志训练、预测其余20日志，生成训练X；最终 motion 用outer80训练，为outer20生成测试X。motion 内部validation只用其传入训练域选择update数，再从头在完整传入域refit。

在 BCE2RankNet 实验阶段，上述 motion、VAE及下游均冻结；不用重新训练它们来读取缓存。无须寻找独立 `crossfit_motion` 目录，X已直接保存在 `features/train` 与 `features/test`。

## 5. 最新 MLP、loss、优化器与执行规则

```text
LayerNorm(184)
Linear(184,64) → SiLU
Linear(64,32) → SiLU
Linear(32,1) → squeeze(-1)
```

参数数目14,321。没有额外dropout或独立no-op输出头。输出为score/logit，不能称为预测gain米。

令 gain y=D，EPS=1e−5m：

```python
valid = abs(y) > EPS
bce = BCEWithLogits(score[valid], (y[valid] > 0).float())
# 每scene、每update，ia与ib独立均匀有放回抽512对。
delta = y[ia] - y[ib]
keep = abs(delta) > EPS
rank = mean(softplus(-sign(delta[keep]) * (score[ia[keep]]-score[ib[keep]])))
loss = 2*bce + rank
```

无有效样本/有效pair时，对应项取保持计算图的0。near-zero action被排除于BCE，但仍可参加与其他gain差值足够大的RankNet比较。

旧 `BCE_RANK_NOOP` 的 `noop_loss=mean(softplus(-sign(y)*score))` 与同mask的hard-target BCE完全相同，所以 `bce+rank+noop=2*bce+rank`。没有独立 genuine no-op loss。

| 参数 | 历史 baseline 实现 |
|---|---|
| 主seed | 20261006 |
| 每fold初始化与pair RNG | `torch.manual_seed(SEED+fold)`；`np.random.default_rng(SEED+fold)` |
| updates | 100次full-batch optimizer steps |
| optimizer | AdamW，lr=1e−3，weight_decay=1e−4 |
| gradient clip | global norm 5 |
| 聚合 | 每scene内部均值，再除训练scene数；scene等权 |
| train order | 原 `splits.json::outer_train` 顺序；不要另行shuffle/sort |
| feature normalization | BASE直接读原始X，只加LayerNorm；无旧regression z-score |
| gain scaling | D直接用米；无D/0.02 |
| early stopping / scheduler | scorer均没有 |
| 历史完整5-fold设备 | CPU；后来BASE feature ablation有GPU路径 |

推理：BCE2RankNet先取argmax；max score≤0保留baseline，否则执行该swap。RANK_ONLY修正后永远执行最高分swap，不使用零阈值。np.argmax同分时取首个action，零分恰好no-op。

## 6. action ordering / subset ordering / 数据接口

```python
o, i = np.meshgrid(np.arange(18), np.arange(18,N), indexing='ij')
out_idx, in_idx = o.ravel(), i.ravel()
# out-major / in-minor，D.ravel()也是此顺序。
j = out_rank*(N-18) + (in_rank-18)
out_rank, col = divmod(j, N-18)
in_rank = 18 + col
subset = tuple(sorted(set(range(18)) - {out_rank} | {in_rank}))
```

subset按原候选distance ranks排序，非“原槽位替换”；ego单独固定首位。`action()` 返回 `(action_index_or_None, subset)`。`pairs()`与`action_axes()`目前硬编码18。

关键schema：

| 文件/key | shape / 内容 |
|---|---|
| `prepared/<sid>/inputs.npz::pool` | `(N,20,9)` |
| `ego` | `(20,9)` |
| `present` | `(N,7)`：x,y,heading,vx,vy,available,vehicle |
| `ego_present` | `(5,)`：x,y,heading,vx,vy |
| `history_times` | `(20,)`，当前时刻前的精确秒数 |
| `shared` | `(18*(N-18),120)` |
| `skill_eligible` | `(N,)` bool |
| `prepared/<sid>/gains.npz::D` | `(18,N-18)` |
| `gains.npz::J0` | scalar，米 |
| `folds/<f>/features/train或test/<sid>.npz::X` | `(18*(N-18),184)`，scorer读float32 |
| `folds/<f>/splits.json` | outer_train、outer_test、inner训练/预测ID记录 |

当前面板100scene合计33,624个swaps。不能从只有shared120的缓存直接运行最新ranking；也不能复用别的backbone的D。

## 7. J、U、E、capture 与 beneficial 的准确含义

当前SF主指标为**单条 ego-local XY 轨迹、3秒30帧、平均欧氏距离 ADE，米**：

```text
J(S) = mean_t ||prediction_ego_xy(S,t) - GT_ego_xy(t)||2
D(o,i) = J(S0) - J(S0-o+i)
U = selected D；no-op为0
E = U - mean(all legal swap D)；no-op为0
G1 = max(0,max D)
relative_pct = 100*mean(U)/mean(J0)
capture_pct = 100*mean(U)/mean(G1)
beneficial_pct = 100*mean(U>EPS among executed swaps)
```

beneficial的61.2%分母是**实际执行swap的scenes**，不是全部100scene。NDCG@10使用 `max(D,0)` 作为线性relevance，不使用 `2^rel−1`；无正gain scene不纳入NDCG均值。oracle rank=(最高gain action的1-based预测名次)/action总数，ties沿原argsort/argmax行为。

**修正前一轮WF方案：主比较应沿用该single-trajectory ADE。** WF多模态应先按模型评分取Top-1，再计算J；minADE@6可作辅助指标，但不能无声替换主标签目标。旧adapter `direct_xy()`已提供Top-score语义参考，但它的旧pool审查硬编码K18/总19，不能直接冒充WF原生K19/总20。

## 8. checkpoint、路径和持久化现状

以下身份已从本地下载的修正版protocol读出；只证明历史绑定身份，未证明服务器当前文件仍存在。

```text
model id: skillformer_seed_20261003
native project: /root/autodl-tmp/confirmation_assets_v1/projects/skillformer
downstream ckpt: /root/autodl-tmp/new_log_seed_workspace_v1/received/checkpoints/skillformer_seed_20261003.ckpt
VAE: /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/pth/trajectory_vae_8d_best.pth
latent stats: /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/z_stats.pt
reference: /root/autodl-tmp/val_r2_three_seed_workspace_v1
fixed source: /root/autodl-tmp/skill_future_selector_workspace_v1_1
v2 X/motion cache: /root/autodl-tmp/skill_context_selector_workspace_v2
ranking runner: /root/autodl-tmp/run_rank_final5_v1.py
historical ranking log: /root/autodl-tmp/rank_final5_v1.log
Python: /root/autodl-tmp/envs/confirmation/bin/python
```

```text
downstream SHA256: a5948d2b1c11780526e58a3696975779016c2ca33b4ed93bedf50b71f14ff4c9
VAE SHA256: 2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30
z stats SHA256: 13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9
```

原v1.1/v2 motion和regression通过`.pt`+`.json`保存模型、训练域、hash、protocol contract；临时.partial提交为正式文件；完整fold记录锁定产物hash。

**历史 `run_rank_final5_v1.py` 没有保存ranking权重，也没有持久化完整逐scene scores/actions：训练模型驻内存，最终打印fold/summary。** 不应把 `context_skill.pt` 当BCE2RankNet checkpoint；下次接入需另行保存ranker state、feature版本、K、splits、seed、scores/actions及训练记录。

历史ranking评价函数读取test X及D，然后用X计算score、按score决定action；D只用于评价。它没有先落盘决定再读取test D的工程隔离，不能声称已完成这种隔离。

## 9. WF接入时该复用什么

复用：逐维feature family、同一冻结motion前端、MLP、BCE2RankNet、scene等权100updates、split、action顺序与no-op逻辑。保留frontend的SF VAE来源并如实报告；方法跨backbone有效不意味着frontend来源中立或relevance universal。

必须独立：WF checkpoint、native candidate/order replay、WF K19 subsets、WF单轨迹J及D/G1。将`18`统一参数化为K，包括action_axes、rank归一化、baseline context均值、reshape/action解码及budget断言；SF设18，WF设19。history20、future30、184D及模型宽度保持一致。

不能直接复用旧 `SkillAdapter/DirectAdapter` 的固定总agent数；两个原生仓库都使用`Wayformer`包名，加载时需隔离进程或审查import来源。

## 10. 本次真实核验与尚未完成的部分

- v1.1原始包7份Python的SHA256均与已下载protocol绑定hash一致。
- 对100个修正版input cache重建shared120，最大误差0，核对33,624个action与D shape。
- 用CV预测核对184D列布局、out/in排列、差与绝对差、no-op和K18解码。
- 保存19份来源明确的Python源码快照；原包源码直接复制，ranking脚本来自历史对话恢复，不能称为服务器原文件下载。
- 本次没有复跑v2 ContextMotion X缓存、Torch训练或下游native replay；包内不含完整v2 X缓存或motion权重。
- 远端当前BCE2RankNet脚本是否有后续未归档改动、ranking checkpoint是否另外保存，以及WF checkpoint身份仍需后续核查。

机器可读上下文见 `context.json`；来源、代码hash与核验范围见 `source_audit.json`。历史旧交接包中“下一步继续Coverage”的任务已被用户新的SF/WF主线覆盖，不再作为执行指令。
