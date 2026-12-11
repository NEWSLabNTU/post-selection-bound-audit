# CL708 “保留下来的地图段覆盖到多远”：可算的定义、怎么读、连带发现的一个风险（审查方的提案，待负责人裁）

级别 1 - 写错的代价是试训多数或错数一个量、地图方案按不对的数来定；恢复途径是这一批留在 243 上，可以重数。
Action: none
写于 2026-11-28 13:09，审查方（写出把关记录 [P01] 的审查会话）。收件：负责人；写试训派发的审查会话。输入：UniTraj 构建代码里手工切段的函数全文（本机克隆）[P02]、MTR 方法配置与公共配置。写入目标：本文件。下游：试训派发。可能的花费：无。

**起因。** 我 13:12 向负责人提出“数一个覆盖距离”，却没有先读代码把它定义到可算，就请他裁定。负责人 13:07 指出这是把工作推给他。这是我的错：代码就在本机，属于可查而未查。下面是补上的部分。

## 1 代码里是怎么取“最近的若干段”的（已核实，读函数全文；未运行）

- 整个场景的地图点连成一串；相邻两点相距超过 1.0 米就断开 [P03][P07]；每一串再按每 20 个点切成一段 [P08]。
- 每一段取它有效点的平均位置当作段的中心 [P04]。
- 参照点不是目标对象本身，而是目标对象沿自身朝向前移 30 米的那一点 [P05][P09]。
- 段中心到参照点的平面距离从小到大排，留下前“折线上限”段 [P06]。

本机这份克隆与服务器上实际导入的那一份不是同一个摘要（服务器那份带一个工作进程数的补丁，执行方的换行符记录里写了差别限于那一处）；写派发的会话用服务器上导入的那一份的行号。

## 2 提案的定义

对每个训练样本，用与 [P06] 同一个距离、同一个排序：

- **d256**：排在第 256 位的那一段的距离；**d768**：排在第 768 位的那一段的距离。
- 报两者的分位数（最小、5%、25%、中位数、75%、95%、最大），按样本键加权，另给按场景去重的一行，与候选段计数的报法相同。

它们各是“折线上限取 256 或 768 时，留下的段离参照点最远有多远”。只读地图与目标对象的当前位姿，不读未来轨迹。

## 3 怎么读（先作描述，不设通过线）

两个事先写下的参照，不是门：

- **100 米**：我们的 Wayformer 与 UniTraj 默认的地图范围。d768 的中位数若在 100 米上下或更大，MTR 看到的地图范围与 Wayformer 相当；若远小于它，论文方法部分要写明 MTR 的地图更近，并且这是最低可用性门之外的一条风险。
- **两套方案之间**：d256 与 d768 的差，就是方案甲比方案乙少看到的那一圈。

要不要据此设一条线（例如低于多少米就不能用），我不建议现在设：没有推导。若负责人想设，按规矩先问 Codex 与 Fable。

## 4 连带发现的一个风险（假设，没有读数）

“相邻两点超过 1.0 米就断开”这一条 [P03][P07] 是按 Waymo 地图的点距写的。nuPlan 经转换器写出的地图点距是多少，我没有查。若点距大于 1 米，每个点都会自成一段，一“段”里只有一两个有效点；那样 768 段只是参照点附近的 768 个零散点，候选段数高达几千（实测中位数 7,898）也说得通。这会直接削弱 MTR 的地图输入。

- 它可以在同一批上顺带数：留下的每一段里有效点的个数（1 到 20）的分布。
- 我的建议：并入试训派发，与 d256、d768 一起数。它若证实，是要在全量构建之前处理的事；若不成立（多数段是满 20 个点），这条风险就关掉。
- 这一条比覆盖距离更要紧，因为它决定这批输入能不能用。

## 5 请负责人裁的

1. 定义照第 2 节。
2. 读法照第 3 节：两个参照、不设线。
3. 第 4 节的“每段有效点个数”一并数。

主要风险：多数两三个无标签的量，试训派发稍长；它们都在已建好的这一批上算，不需要新的构建。会改变我看法的：写派发的会话读服务器上那份代码时发现取段的方式与本机克隆不同。

## 6 读了什么、没读什么

读了全文：手工切段的函数（本机克隆）。读了相关各行：MTR 方法配置、公共配置。没读：nuPlan 转换器写地图点的代码（点距未知，第 4 节因此是假设）；服务器上实际导入的那份数据集代码；执行方的计数脚本。

```claims
P01 | sha | T5\cl707_cl680_stage_a_gate\GATE_CL680_STAGE_A.md | 2f50c0e6d65bd6c2ede2d8ff66b9046b1832e3eb5399d74851681790cd1a8535
P02 | count | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 1
P03 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 872 | contains "axis=-1) > vector_break_dist_thresh).nonzero()[0]"
P04 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 899 | contains "polyline_center = np.sum(batch_polylines[:, :, 0:2], axis=1) / np.clip("
P05 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 909 | contains "pos_of_map_centers = center_objects[:, 0:2] + center_offset_rot[:, 0]"
P06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 911 | contains "dist = np.linalg.norm(pos_of_map_centers[:, None, :] - polyline_center[None, :, :], axis=-1)"
P07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 65 | contains "vector_break_dist_thresh: 1.0"
P08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 64 | contains "num_points_each_polyline: 20"
P09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\config.yaml | 22 | contains "center_offset_of_map: [ 30.0, 0.0 ]"
```
