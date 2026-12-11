# 固定预算组合改善结构迁移核验 v1.1

这是查看 P2 后固定的**探索性分析**。它只回答一个问题：源模型单个最佳替换不稳定时，完整收益排序或一组高收益替换是否仍能迁移？

只读取已保存的 P1、P2 完整 r=1 矩阵。无需 GPU、服务器、模型加载、训练、重新提取候选池或再次模型推理。依赖只有 NumPy，现有 `wayformer` 环境已经具备。

## 执行顺序

下载 `transfer_structure_v1_1.zip` 到 Windows 的 Downloads。它仅更新独立的 `transfer_structure_v1/` 分析包；不修改 P1/P2 的包、模型或结果。以下在**本地 PyCharm 的 Ubuntu 终端**执行：

```bash
conda activate wayformer
cd /home/thsxw/real-Skillformer-master/real-Skillformer-master
python -m zipfile -e /mnt/c/Users/12254/Downloads/transfer_structure_v1_1.zip .

python -u -m transfer_structure_v1 \
  --panel diagnostic_transfer_panel_v1/panel.json \
  --pools diagnostic_pools_val_v1 \
  --p1-results diagnostic_transfer_runs_v1 \
  --p2-results diagnostic_transfer_p2_runs_v1 \
  --output diagnostic_transfer_structure_v1_1
```

输入目录对应此前已交付命令，不自动猜测或搜索。若真实目录被改名，只修改目录参数，不修改实验协议。程序先完成全部校验，才计算并发布结果。输出目录必须为空且独立于输入；原结果保持不变。

本步通常是秒至几分钟级的 CPU 文件校验与统计，具体取决于磁盘和环境。它不再进行此前数小时的前向枚举。本文档未声称真实数据已经完成这次核验。

## 固定设计

共同源为 **P1 的 SkillFormer v3**；目标为 P1 的 v2 和 P2 的直接 Wayformer。仍为 50 个共同场景、40 个 recording，K=18 邻车，加 ego=19 行；每模型完整 r=1 动作数合计 23,094，无 rank cutoff。

每个场景的动作域为所有合法 1-for-1 replacements：

\[
\mathcal U_s=\{(o,i):o\in S_{0,s},\ i\in\mathcal A_s\setminus S_{0,s}\},\quad
M_s=K(N_s-K).
\]

已保存收益定义为：

\[
D_{m,s}(o,i)=J_{m,s}(S_0)-J_{m,s}(S_0\setminus\{o\}\cup\{i\}).
\]

两个主要检查：

1. 每个场景对完整、按 token 对齐的两个收益向量计算 Spearman 相关性。精确 ties 用平均秩；常量矩阵相关性不可定义，记 null 并报告数量。

\[
\rho_s^{A,B}=\operatorname{Spearman}(D_{A,s},D_{B,s}).
\]

2. 固定源模型 Top-5%，不扫描比例、不按目标收益选择、不只保留源收益为正的动作：

\[
q_s=\max\{1,\lceil0.05M_s\rceil\},\quad
Q_{A,s}=\operatorname{Top}_{q_s}(D_{A,s}),
\]

\[
U_{A\to B,s}=\frac1{q_s}\sum_{a\in Q_{A,s}}D_{B,s}(a),\quad
R_{B,s}=\frac1{M_s}\sum_{a\in\mathcal U_s}D_{B,s}(a).
\]

分别报告 U（与 baseline 比较）和 U−R（相对均匀随机优势）。R 是完整矩阵的精确均值，无随机搜索，也不包含 no-op。负收益保持为负。Top-5% 在源收益相同时按原始 outgoing rank、incoming rank 决定；目标模型完全不参与选择。

目标收益归一化为 U/J0 和 (U−R)/J0。J0≤1e-5 m 时，只有归一化值记 null；原始收益和相关性继续保留。小动作域可能 q=1，Top-5% 退化为已有最佳单动作；程序报告数量，不删这些场景。

每场景等权平均，不把 swap 当作独立样本。沿用 2000 次完整 recording 重采样，两目标使用同一套 draws。配对比较取 **v2 − direct** 的相关性与归一化收益差；使用两个目标相同有效场景，保留排除数量。Bootstrap 95% 区间为探索性、描述性区间。

已有 Top-1 迁移收益仅作为背景对照，帮助解释“单个最佳动作 vs 好动作集合”，不是新增搜索或新增主要假设。它保持原 P1/P2 规则：源最大收益≤1e-5 m 时执行 no-op，迁移收益及其随机对照均为 0；Top-5% 的完整 shell 选择不加此 gate。

## 完整性校验

- 校验 signed panel、候选池 NPZ/JSON 哈希、baseline 与合法 agent tokens、历史／未来长度和原始 distance order。
- 每个模型 run_manifest 用原包的签名规则复核：原签名不包含随后附加的 `adapter` 字段。因此剔除 `signature` 和 `adapter` 后重算；另行校验记录的 adapter 语义。
- 校验每场景 complete 状态、模型／场景身份、panel／pool／metadata 哈希、gain 文件校验和、完整 enumeration 数、G1、oracle action 和既有重复数值审核。
- 核对 P1/P2 的 v3 checkpoint、VAE、z-stat 和 native code inventory、输入／预测协议、历史开关。不同包的 harness hashes 不要求相同。
- v1.1 修复了配置快照字段覆盖范围的兼容性问题：P2 的 `_config_fields` 比 P1 多记录 `k_components`、`NUM_HEADS`、`HIDDEN_SIZE`、`FUTURE_TIME_HORIZON`、`NUM_FUTURE_POSES`，不能直接把整份快照字典不等视为实际配置变化。只有两份已签名 manifest 的 recorder `adapters.py` 哈希精确匹配已审核 P1/P2 版本、差异仅为这些 P2 新增记录字段时，允许该快照扩展；所有共同字段仍须相同。差异及其依据写入 `input_audit.json` 和 `summary.json`。字段值变化、未知字段差异或未审核 recorder 仍停止并打印具体差异。
- 两份 v3 baseline 和 gain 的差异必须不超过既定 1e-5 m，且 Top-5% 集合必须一致；记录是否逐值完全相等。两个目标始终使用 P1 同一源矩阵，不平均两份结果。
- 遇到缺失、损坏或不一致立即停止；不自动缩减场景、不填补矩阵、不重新推理、不选择更有利的 source。

这些校验验证既有文件与其记录的来源；不是重新运行模型或重新核验数据库 GT。哈希提供文件一致性，不是第三方认证。

## 输出与读取

- `summary.json`：两个目标的均值、recording 区间、有效数量、配对差、固定协议与代码指纹。
- `structure_per_scene.csv`：100 行方向×场景统计，也是散点图与相关性／收益分布图的数据。
- `structure_summary.csv`：适合论文表格的均值和区间。
- `selected_top5_actions.csv`：同一源模型选择的换出／换入 token 以及两个目标收益，便于复核选择无泄漏。
- `input_audit.json`：全部来源、哈希及 P1/P2 源一致性校验记录。
- `bootstrap_plan.json`：完整重采样计划，确保两个目标配对。
- `analysis_report.md`：简洁结果表与解释边界。

运行完成后提供 **summary.json 与 structure_per_scene.csv** 即可开始解读；若校验报错，提供完整报错，不需要重跑 P1/P2。

解释时：正相关不代表 selector 可部署；优于随机不代表优于 baseline；区间跨零不等于已证明零迁移。模型精度、训练方案及预测头混杂仍在。直接模型使用共同 19 行与模型评分 Top-1 XY ADE；其原生 20 行与 minADE@6 不在当前比较中。

## 验证与模块

`common.py` 保留原包的持久化／候选池校验格式；`inputs.py` 校验 P1/P2；`statistics.py` 实现固定统计；`analysis.py` 发布结果；`__main__.py` 提供 CPU 命令。没有导入 PyTorch、Lightning 或模型源码。

测试只检验算法、token 对齐、失败路径和真实格式的合成输入，不代表真实效果已经获得。

```bash
python -m unittest discover -s transfer_structure_v1/tests -v
```
