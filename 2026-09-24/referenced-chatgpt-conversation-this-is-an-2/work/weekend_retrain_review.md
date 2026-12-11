# 可选重训评估：事实、设计与启动条件

## 已核实的事实

1. 研究者确认 frozen SkillFormer v3/v2、直接 Wayformer、VAE 均为 nuPlan-mini-only 来源。精确历史训练样本与 checkpoint 的绑定 manifest 未完全恢复；当前找到的 train cache 不能反向证明某个旧 checkpoint 实际读取了这些样本。
2. 新 Val 已下载 1,381 个数据库，库存计划 `work/confirmation_received_v1/inventory/candidate_plan.json` 有 132 个 metadata 候选父录制日志。确认面板已经接受 100 个不同父日志。因此，在原 14 类场景定义和原排除表下，扣除这 100 个父日志后最多有 32 个候选父日志；它们尚不等于已通过原生 feature/eligibility 检查的 32 个训练或测试日志。
3. 100 场景的 Top-5%、oracle、baseline 已全部看过。可以持续用它们做固定 benchmark 上的后续探索比较，但不能把这种基于已知结果的训练设计重新称为全新 confirmatory test。无论命名如何，都应整组禁止这 100 个父日志进入训练、早停、超参选择、VAE/statistics 估计。
4. 本地存档 `work/Real-Skillformer-Master/train_wf.py` 使用 `int(time.time()) % 10000` 动态 seed；分别用 `NuplanDataset(mode='train')` 与 `mode='val'` 构建场景，`reuse_cache=True`。`NuplanDataset` 中 `mode='val'` 只改变 `scenarios_per_type`，没有按父录制日志显式互斥划分，`db_files=None` 会读取配置目录中的数据库。缓存文件名只有 mode，路径换了也可能先复用旧 cache。因此不能仅修改 `DATA_PATH` 就启动一个可靠的新训练实验。
5. `train_VAE.py` 的默认提取 `modes=('train','val')`，统计量取整个输入数组，best checkpoint 按训练 reconstruction loss。它不是训练独立 VAE 验证协议；本次如果保留冻结 VAE，可以避免同时改变 decoder 与预测器。
6. 存档 SkillFormer 训练 `NUM_AGENTS=19`，processor 邻车截断为 19 再拼 ego，共 20 行。迁移诊断统一 K=18 邻车+ego，共 19 行。直接 Wayformer 的原生预算也需要以对应配置/源码核实。若新模型训练采用 K=18，应对所有新对照统一，并把它作为新实验条件，不可无说明地与旧训练预算混为一谈。
7. 存档 SkillFormer loss 为归一化 latent MSE + 2×物理轨迹 Smooth L1；VAE encoder/decoder 冻结。旧 v2/v3 并非已认证的独立随机种子重复，旧 direct Wayformer 的 loss、head、精度都不同。这些事实不支持把旧模型间差异归因于 skill latent 一个因素。

## 推荐的周末顺序

先完成现有两个无需推理的矩阵分析，给周一组会一个完整、确定的交付。重训是否值得做，取决于要回答的问题，而非服务器/GPU 是否空闲。可以同步做好 manifest、缓存、训练 smoke test 和吞吐测量，但不应该用周末截止时间倒推省略划分或对照。

## 方案 R1：最直接补齐“同训练条件下 run 稳定性”证据

**问题**：旧 v3/v2 的迁移弱，是否也会发生在同一数据、同一架构、同一训练协议的两个随机 seed 上？

- 明确重新生成或审计一份 mini 训练/开发缓存，保存 scenario seed、实际 iteration anchor、父录制日志、pool/label hashes；按父日志互斥划分。不要宣称它复现了旧历史训练清单。
- 用相同冻结 VAE/latent statistics、相同 K、loss、优化器、scheduler、batch size、步数和原生输入合同，训练两个新的 SkillFormer，仅改变事先固定的 seed。
- 按开发集的同一物理 ego-XY ADE 选 checkpoint，不能按 100 场景上的 transfer、oracle 或 sensitivity 选 checkpoint。若沿用 joint loss 选 checkpoint，应明确这与物理 ADE 不同，并在两个新 run 中一致。
- 冻结后，在现有 100 场景上跑完整 r=1，保持原 Top-5% 协议；补新 run 间两个方向，以及固定旧 v3→两个新 run 的预设比较。报告 baseline/self oracle、U、E、rho、逐场景 normalized 指标、配对区间。
- 这是对新训练协议和两个新 run 的探索性稳定性检查，不能凭两 run 否定所有 selector，也不能称已证明一般训练随机性是原迁移失败的原因。至少两个独立 seed 才能有跨 run 观察；三个或更多重复更适合估计训练变异，但不是本周末硬性要求。
- 旧 VAE 可能见过某些 mini dev 轨迹的历史风险需披露；新 Val 100 与 mini 来源分离，但已经看过的 benchmark 仍不变成“新确认”。

这个方案不使用新 Val 作为训练集，成本更聚焦于“受控 run 对比”。它需要把可用 mini 训练缓存搬到服务器，当前 portable frozen assets 是否包括这份 cache 尚未核实。

## 方案 R2：固定 VAE 的新日志适应，配继续训练控制

**问题**：在不改变 skill decoder 的条件下，加入一批新的父日志，是否改变固定模型的基础误差和组合迁移响应？

在当前只有 Val 包、且原 132 候选中 100 已观察的条件下，只把它称为 **自定义 Val-derived 日志划分上的适应实验**，不可再对外称官方 Val 纯留出评测。

1. 整组排除确认 100 父日志以及 52 已知 mini/观察排除组。在最多剩下 32 个候选父日志中进行 metadata/原生可用性核查。
2. 提前以父日志 hash 排序定角色，例如 20 train、6 dev、6 fresh test；这个数是“最多 32 全部可用”时的候选草案，不可写成实际已经存在。任何角色不足则停止训练准备，先报覆盖，不为凑数移动测试组到训练组。fresh test 输入完整性核验允许，模型 outcome 在冻结前不得读取。
3. 每个训练父日志按固定规则取同样数量的非重叠时间窗，限制连续近邻 anchor 过密，保存全样本身份和数据库/feature hashes。训练采样不能只取 N>K、高 oracle 或易迁移动作；如果只研究 N>K 子总体则事前声明，baseline 和所有条件一致。
4. 将旧 v3 checkpoint 拷成两支：C（控制）只继续训练审计后的 mini train；A（适应）在同一个 mini train 加新的 Val train 父日志上训练。两支固定同一 VAE、latent normalization、架构、K、loss；新的训练窗口、LR、优化器 reset/resume 规则、精度和随机种子预先固定。
5. 配相同更新步数/总训练样本抽取次数，而非只配 epoch；A 固定 mini/new 的抽样比例（例如 1:1），C 用同数量 mini 样本更新，避免把新增 data 与额外训练量混在一起。至少两组预先固定 stochastic seed 的 C/A 配对，才有最低限度的重复；这仍是从同一 v3 起点的适应重复，不是独立 from-scratch run。
6. 开发集选择需要两分支使用同一预定义标量与同一允许检查的 checkpoint 时刻，且报告开发集来源（新 dev 与 mini dev 的固定等权组合可以预先指定）。若问题是训练时长效应，优先固定步数并报告 final checkpoint，可减少额外 checkpoint 挑选。
7. 冻结后首先报告 6 个 fresh test 父日志的 baseline ADE/FDE（准确性 pilot）；再在 100 旧 benchmark 上跑受控 r=1/Top-5% 作为后续探索。6 个 fresh parents 的 uncertainty 很大，不能拿“positive/negative significance”强收敛，不能认为补足了旧 100 的新确认。
8. 固定源旧 v3→C/A 的目标比较，报告 ΔU、ΔE、Δrho 的逐场景/父日志配对区间；另报告 C/A 的 self oracle 和基础精度。源 v3 与适应模型的相似性是共享起点，因此正迁移也不能等同模型无关 agent value。

**这个对照能增加的证据**：在指定训练数据与适应过程下，加入新日志是否与性能/响应变化相伴，并相对等量 mini-only 继续训练控制作比较。

**它不能回答**：更大训练样本导致稳定通用 selector；skill latent 因果放大敏感性；所有原模型的 OOD 迁移失败由训练不足造成；通用跨架构迁移规律。单个 A run 没有 C 或重复尤其不能区分数据适应、继续训练、随机优化与 checkpoint 波动。

## 若要正式扩大训练，最干净的长期设计

使用官方 Train 的新父日志建立训练/开发来源，把官方 Val 保留作研究评价；需要核验与 mini 和现有 100 的父日志关系。两种 data regime × 多 seeds，固定 VAE 和统一预算，才更接近“训练覆盖是否改变 transfer”的可复核比较。若需要检验 latent 机制，则另外以同一 backbone、同一直接 XY head/latent head、同一 loss口径/预算/数据建立消融，不能仅把旧 SkillFormer vs旧直接 Wayformer 当作因果机制对照。

## 开始任何训练前缺失的信息

- 服务器当前冻结源是否自带 mini train/dev cache；对应当前可审计缓存身份。
- 剩余最多 32 candidate 父日志的原生可用数量、城市/类型覆盖；是否能满足不交叉的 train/dev/fresh-test。
- 单 epoch / 固定 100 update smoke run 的吞吐、GPU memory、CPU/数据库 preprocessing 时间；没有这些测量，不给“周一前一定跑完”估计。
- checkpoint 原 optimizer state 是否完整，目标选择 reset 还是 resume（两支须一致）；生产命令需要独立 cache namespace和显式 dataset manifest。
- VAE、z statistics 的冻结 hashes 与 mini-only来源记录。

结论：用户对重训给了授权，但科学收益必须绑定问题。当前不能通过直接改 DATA_PATH 启动可信重训。本周末两个矩阵分析可立即完成；R1 是更直接的 run 稳定性补充；R2 需先核查32候选日志和控制支，不应声称它在现有100场景上提供新的独立确认。无需新增训练就能交付两个主实验；这是任务范围和证据有效性判断，不是因缺算力停止工作。
