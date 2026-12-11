# 本地 SkillFormer 工程核对

核对日期：2026-10-26。方式：目录/版本/源码/配置/资产说明只读检查；没有依据文件名中的 loss 数字推断本线效果。本文是交接时的资产快照，后续 pilot 结果另记。

## 目录和版本

真实工程是 `/home/thsxw/real-Skillformer-master/real-Skillformer-master`，发行版 Ubuntu-22.04。外层还有两个传输归档，本次未解包。

Git HEAD 为 `f963a8d0d3bbb6aedde789d05acf1799cce59702`，与 ResearchStudio 引用一致。但以下文件有现存工作区变更：`Wayformer/utils.py`、`Wayformer/wf_dataset.py`、`utils/config.py`、`visualize_scene_skill_video.py`；`check_ordering_existing.py` 同时有暂存新增和未暂存修改。还有大量未跟踪的既有诊断代码/结果与 `mini_training_assets_v1`。未恢复、提交或更改它们。

在所检查的根/祖先路径及工程内未找到 AGENTS.md。

## 会影响新实验的实际差异

1. `sampled_tracked_objects_to_agents` 从只返回 tensor 改为 tensor+track tokens；dataset 返回新增 `agent_tokens`。新分组器必须把身份字段与数值输入隔离。
2. 本地 `collect_agents` 排序后只保留 `config.NUM_AGENTS-1` 个邻居再加 ego。当前 config.NUM_AGENTS=19，因此是最多 18 邻居+1 ego；不能沿用公共源码“19 邻居再加 ego”的假设。adapter/attention shape 必须实际测试。
3. `Wayformer/wayformer.py` 实际已有 latent MSE+trajectory SmoothL1，λ 回退值 2.0。目录名 skill_only 不能代表当前训练目标。
4. dataclass 默认 use_z_norm=False，现有 `config/wayformer.1.json` 为 True。默认 VAE 字段是 `vae_weight_path`，JSON 还包含 `vae_ckpt_path`；新入口需导出最终生效配置和实际加载路径，不能只抄 JSON 就认定每个字段都被采用。
5. 原入口有基于当前时间生成 seed 的逻辑；ResearchStudio 指出的 val_loss 选择还需新入口受控处理。
6. 配置仍有 `/home/test/...` 路径；已存在的本地环境不代表原入口无需修正就可复跑。

## 资产存在性与来源状态

| 对象 | 观察 | 对本线含义 |
|---|---|---|
| mini DB | `/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`，64 个 DB 文件 | 去掉文件名末尾片段范围后有 52 个不同父日志名；这是文件名清点，不是已完成元数据划分 |
| maps | `/home/thsxw/Wayformer-Nuplan-dataset/maps` 存在 | 尚未验证所有所需 map 版本/地区和完整性 |
| VAE | `pth/trajectory_vae_8d.pth` 与 `_best.pth` 存在 | 有权重不等于有 D0/V0/A/B 来源证明 |
| scene checkpoints | output 下发现 10 个 ckpt，含 version_0/1/2/3、best/last | 未证明符合本线三 q×三 head 对照；同训练的两个文件不是独立 codec/seed |
| z stats | `z_stats.pt` 存在 | 需补证估计样本角色 |
| trajectory 数组 | `traj_data/ego_trajs.npy` 存在 | 来源映射未核实，不能单独当独立测试 |
| scene 缓存 | `temp_config/ex_list_nuplan_val.pkl` 存在 | 文件名 val 不证明父日志独立；包含 pickle，运行前需审查安全读取路径 |
| 历史资产说明 | `mini_training_assets_v1/{README.md,DESIGN.md,reference.json,exclusions.json}` | 明确旧 checkpoint 绑定 unknown、100 父日志排除及面板已观察；不可覆写这些限制 |
| S1–S9 新模块 | interface_protocol / interface_observations / conditional_interface / decoder_projection / report_interface_boundary 及 interface_diagnostic 配置未找到 | 新研究实验尚待实现；历史 diagnostics 不能自动视为这些模块 |

历史 README 提到其它缓存和远程服务器。这些仅是历史说明，本次不使用旧地址连接或上传，也未将其它项目的缓存混合进来。

## 源码与资产指纹

以下 SHA-256 对应本次读取的实际字节：

| 文件 | SHA-256 |
|---|---|
| Wayformer/wayformer.py | e08487c16d5aa370b0bdf01b64c1a98f6bdfaa4b2d914d2f6128641bd75100f8 |
| Wayformer/wf_dataset.py | 0a627b6bd8f1862a385030799dc6e542642c6ede5970fa0f5ffe0c227c7bf694 |
| Wayformer/utils.py | 5a45d9f0b448256bf83c01076eed3c5a8f0f36533fc7b1b6a6225309340484b0 |
| Wayformer/wayformer_config.py | 59cb8f95234360b35b62142e58b7c15094d1949f8cba611de25c22778af30caf |
| utils/config.py | 0facdec6edd1526ab268381004d3b5e04113db990d84f6c7f60003665507c161 |
| train_wf.py | 8305d229060bc898ba815a7aae5c18f6f396ae7eb054cf94f9f10463cefdb30a |
| train_VAE.py | d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f |
| pth/trajectory_vae_8d.pth | fa21416e7908fb03f8e702b05a3c18bed6519ac299b8bcd5bc1e3c6637250551 |
| pth/trajectory_vae_8d_best.pth | 2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30 |
| z_stats.pt | 13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9 |

utils/wf_dataset/VAE 指纹与历史 `mini_training_assets_v1/reference.json` 中相应项吻合；这只说明字节相同，不补证历史训练来源。

## 计算环境与新增用户信息

历史 `diagnostic_environment_summary.txt` 记录 Python 3.9.25、NumPy 2.0.2、PyTorch 2.7.1+cu118、Lightning 2.6.0。它不是本次现场包版本核验。

本次 nvidia-smi 只读查询：NVIDIA GeForce RTX 4050 Laptop GPU，6141 MiB 显存。用户随后明确本机 GPU 空闲，可以用 mini 做 pilot。

用户另明确实验室有 RTX 5090 服务器及完整 nuPlan 数据集；连接方式、可用 GPU 数量、实际环境和具体数据根路径尚未核验。完整数据可作为正式实验的候选数据池；本方案不要求每次训练使用全量。优先 mini 做工程/数值 pilot，再按父日志选择满足校准占用与独立评估需要的正式子集。

mini 是否足以支持整篇论文不能由文件数直接断定：四角色分离、历史接触、层级 cell 占用、日志层面的精度和 codec 来源均会影响可用性。只在 V0/校准占用等测试前信息上判断数据需求；不按正式 B 效果扩样或改分组。

## 后续获准 smoke 的补充核验

同日用户允许本机 mini pilot 后，初始检查成功。只读 SQLite 元数据确认 64 DB 对应 52 父日志；所选 32 个缓存样本覆盖 17 父日志，与既有 100 父日志排除集合无交集。该缓存容器共 265 条，选择仅为测试前固定的前 32 条，不代表整个 mini 仅有 265 个可用场景。

选中样本均保存 iteration/timestamp，当前只能确认字段存在，未完成从 DB 重新提取并逐值验证 anchor/坐标。agent 行数在 3–19 之间，提醒后续 mask/可变邻居检查必须覆盖真实形状。现场 Python/NumPy/Torch 与历史记录相符；冻结 VAE 的严格加载、有限输出、确定性 posterior mean、latent 梯度与权重不变检查通过。未验证完整 scene model 与 NuPlan SDK 重提取链。

详细结果与接触范围见 [pilot](../pilot/README.zh.md)。输入 cache、VAE 和 utils 的前后 hash 相同。

