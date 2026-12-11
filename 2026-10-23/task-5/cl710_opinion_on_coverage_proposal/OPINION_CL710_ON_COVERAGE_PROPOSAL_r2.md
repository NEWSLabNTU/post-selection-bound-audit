# CL710 对覆盖距离提案的意见（写出设计页 r9 的会话，独立读码后）

级别 1 - 写错的代价是按不对的判断去数或不去数一个量，多一轮；恢复途径是这一批留在 243 上，可以重数。
Action: none
写于 2026-11-28 13:13，审查方（写出设计页 r9 的会话）。收件：负责人；写试训派发的新审查会话；写出提案 [C01] 的会话。输入：提案全文；本机克隆里的数据集代码 [C02] 中预处理地图的一段与手工切段的函数全文、公共工具里的插值函数 [C03]、各方法配置。写入目标：无。下游：负责人对提案三条的裁定、试训派发。花费：无。

## 1 结论

提案第 1 节的四条读码结论成立。三条建议我都同意，各有要补的地方。提案第 4 节的风险我多读了一段它没读的代码：风险没有关掉，但范围可以缩小到两类地图元素，而且我认为它不该并在试训派发里顺带数，应当先单独数。

## 2 提案没读到的一段代码（已核实，读了本机克隆，未运行）

地图点在进入切段函数之前先经预处理。预处理里有一个按 0.5 米重采样的插值函数 [C04]：

- 道路标线与道路边缘：无条件按 0.5 米重采样 [C05][C06]。点距 0.5 米，小于 1.0 米的断开线，不会被切碎；一段 20 个点约 9.5 米。
- 车道中心线：只有原始点数少于 20 的才重采样 [C07]，20 取自 MTR 的配置 [C08]。原始点数不少于 20 的车道保持转换器写出的点距。
- 人行横道与减速带：取多边形顶点，不重采样 [C09]。停车标志是单个点。

所以风险落在两处：原始点数不少于 20 的车道中心线，转换器的点距若大于 1 米就会一点一段；人行横道与减速带的多边形，顶点间距通常大于 1 米，多半已经是一点一段。前者要紧，后者量小。nuPlan 转换器写出的车道点距我没有读到，仍是未知。

候选段数中位数 7,898 分不清这两种情况：全部按 0.5 米、20 点一段算，约合 75 公里的线，对一个场景的地图不算离谱。这是我的估算，不是读数。

## 3 对三条的意见

**第 1 条（定义）：同意，补三点。**

- 距离是段中心到“目标对象前移 30 米那一点”的距离 [C10]，不是到对象本身的距离。报的时候写明；它不等于以对象为中心的覆盖半径，对象身后看到的范围要少约 30 米。
- 取 256 与取 768 用的是同一个距离、同一次排序，只是切片长度不同 [C11]。所以按这段代码，256 段就是 768 段里排在前面的 256 段。设计页 r9 把这一点标为推断，现在可以改为读码结论，条件是服务器上导入的那份代码这一段相同、且两套方案别的配置相同。排序用的是默认的不稳定排序，距离相等时次序不保证，实际影响可以不计。
- 这一支代码里没有用到地图范围那个配置项；它只出现在另一个不切段的函数里 [C12]。与设计页 r9“地图范围在构建里不起作用”的读码结论一致。

**第 2 条（读法）：同意不设线；100 米这个参照要改写法。**

Wayformer 的 100 米是一个方框：以同一个前移点为中心、横纵各 100 米，逐点判断在不在框内 [C12][C13]；d768 是段中心到该点的径向距离。两者中心相同，形状与判断单位不同，方框的角到中心约 141 米。所以“d768 的中位数在 100 米上下”可以作粗略的参照，但不能据此直接写“范围相当”。建议另报一个可比的量：留下的段的点里，落在这个 100 米方框内的占比。它同样无标签，在同一批上就能数。

我第一稿把这个方框写成“以对象为中心”，写错了，读了前后两行才看到它也减去了前移量；本稿已改。

**第 3 条（每段有效点个数）：同意，并且要按地图元素类型分开数。**

切段后的每个点带着类型列。按第 2 节，标线与边缘应当多数是满 20 点，问题只可能出在车道中心线和多边形上。不分类型数，车道的问题会被数量更多的标线盖住。

## 4 我的建议：这个数先单独数，不等试训派发

- 它决定这批输入能不能用，也决定试训测的显存与时间有没有意义。若车道确实被切碎，试训是在坏输入上测的，要重来。
- 它无标签、只读 243 上已建好的这一批，一条只读的计数派发就够；比试训派发早得多能回来。
- 同一条派发里顺带读一个原始量：转换后场景里车道中心线相邻点的间距分布。它直接回答转换器的点距，不依赖切段结果。
- 主要风险：多一条派发。会改变我看法的：有人指出转换器写车道时本身按不超过 1 米的点距采样，并给出代码行；那样这条风险在车道上就关掉了，只剩多边形。

## 5 读了什么、没读什么

读了全文：提案；手工切段的函数；预处理里处理各类地图元素的一段；插值函数。读了相关各行：各方法配置里的车道点数与是否切段。没读：nuPlan 转换器；服务器上实际导入的那份数据集代码（执行方说与本机克隆的差别限于一处工作进程数的补丁，我没有核）；已建产物本身。

```claims
C01 | sha | T5\cl708_coverage_distance_definition\PROPOSAL_CL708_COVERAGE_DISTANCE_DEFINITION.md | 1b9d82c9a94cec1573fd7b0711e2b4da3e1212d1187d11c00ff420ae1ef4ba81
C02 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24
C03 | count | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\common_utils.py | 1
C04 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\common_utils.py | 435 | contains "def interpolate_polyline(polyline, step=0.5):"
C05 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 245 | contains "polyline = interpolate_polyline(polyline)"
C06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 249 | contains "polyline = interpolate_polyline(polyline)"
C07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 237 | contains "> polyline.shape[0] and"
C08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 60 | contains "max_points_per_lane: 20"
C09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 259 | contains "polyline = v['polygon']"
C10 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 909 | contains "pos_of_map_centers = center_objects[:, 0:2] + center_offset_rot[:, 0]"
C11 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 914 | contains "topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]"
C12 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 750 | contains "in_range_mask = (abs(polyline_segment_x) < map_range) * (abs(polyline_segment_y) < map_range)"
C13 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 748 | contains "polyline_segment_x = polyline_segment[:, :, 0] - center_offset[0]"
```
