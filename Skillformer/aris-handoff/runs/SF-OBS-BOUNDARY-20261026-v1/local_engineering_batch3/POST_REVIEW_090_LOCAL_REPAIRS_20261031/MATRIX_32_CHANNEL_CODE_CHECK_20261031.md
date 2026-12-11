# matrix 32 通道代码核查（不读取数组）

状态：`CODE_ONLY / NO_ARRAY_READ / NO_SERVER / NOT_A_SCIENTIFIC_RESULT`。

本说明只核对本地代码，没有打开首个 D0 或任何其他 `.npy`、DB、GPKG、mini 数据。项目实现依据为 `aris-handoff/tools/formal_nuplan_processor_v3.py`；交通灯语义依据为本机 WSL 已安装的 nuPlan-devkit 1.2.2 源码：

- `/home/thsxw/skillformer_envs/sf_server_cu128/lib/python3.9/site-packages/nuplan/planning/training/preprocessing/feature_builders/vector_builder_utils.py`，SHA-256 `303cf8940608031d7938f2b752102fd71c92600499c49e99b2b0013da1f79847`；
- `/home/thsxw/skillformer_envs/sf_server_cu128/lib/python3.9/site-packages/nuplan/common/maps/maps_datatypes.py`，SHA-256 `4b2fcef7df7d08913ad180ae36fc3ff8af5941195563ad00920b3625012643a2`。

## 1. 通道表

`formal_nuplan_processor_v3.py:181-193` 创建 `(lane, 20, 32)` 的零矩阵，然后只给下列通道赋值。表中通道编号是最后一维的正向下标 `0..31`：

| 通道 | 含义 | 是否坐标 |
|---:|---|---|
| 0–13 | 保留为常数 0 | 否 |
| 14 | 前一中心线点 `previous.x` | 是，局部米制 x |
| 15 | 前一中心线点 `previous.y` | 是，局部米制 y |
| 16 | 保留为常数 0 | 否 |
| 17 | 当前步右边界点 `right.y` | 是，局部米制 y |
| 18 | 当前步右边界点 `right.x` | 是，局部米制 x |
| 19 | 当前步左边界点 `left.y` | 是，局部米制 y |
| 20 | 当前步左边界点 `left.x` | 是，局部米制 x |
| 21 | 交通灯 `unknown` one-hot | 否 |
| 22 | 交通灯 `red` one-hot | 否 |
| 23 | 交通灯 `yellow` one-hot | 否 |
| 24 | 交通灯 `green` one-hot | 否 |
| 25 | 截断、排序后的 lane 序号 `lane_index`（从 0 开始） | 否 |
| 26 | 折线步号 `step`（1..20） | 否 |
| 27 | 有效向量常数标志 1 | 否 |
| 28 | 当前中心线点 `current.y` | 是，局部米制 y |
| 29 | 当前中心线点 `current.x` | 是，局部米制 x |
| 30 | 线段起点 `before.y` | 是，局部米制 y |
| 31 | 线段起点 `before.x` | 是，局部米制 x |

坐标通道因此是 `{14,15,17,18,19,20,28,29,30,31}`。之所以 x/y 在正向表里看起来倒序，是实现使用 `vector[-1], vector[-2] = point` 等负下标赋值：x 落在较大的正向下标，y 落在较小的正向下标。

nuPlan 的声明顺序是 `[green, yellow, red, unknown]`；实现把这四项依次写进 `[-8,-9,-10,-11]`，即正向通道 `24,23,22,21`。另一个代码事实是 nuPlan 1.2.2 的 `get_traffic_light_encoding` 只显式覆盖 green 和 red connector；yellow 没有单独覆盖，会保留初始化的 unknown 编码。因此通道 23 虽有定义，在这条调用路径中 yellow 状态会落到通道 21 的 unknown，而不是通道 23。

## 2. 100 米查询半径与折线点范围

允许车道点超过 100 米。代码在 `formal_nuplan_processor_v3.py:145` 用半径 100 米查询“邻近的 lane/lane_connector 对象”，但随后在 `:160-166` 读取每个入选对象的完整 `baseline_path`、`left_boundary`、`right_boundary`，各自插值成 21 个点，并没有按 100 米圆裁剪点坐标。排序距离只用中心线插值点到自车的最小距离（`:168-170`）。

所以“对象与查询点在 100 米内有邻近关系”不等于“该对象整条折线的所有采样点都在 100 米内”。matrix 合并范围超过 ±100 米可以由这段代码结构产生；这只是代码级解释，不代替逐通道数值检查，也不证明首个 D0 的每个极值都来自哪条车道。
