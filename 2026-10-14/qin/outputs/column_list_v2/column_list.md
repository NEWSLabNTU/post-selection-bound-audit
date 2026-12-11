# column_list_v2：列语义列表（待人工确认）
本列表不冻结。仅描述现有输入并提出供体建议；没有进行替换、匹配或模型前向。

## SF 非 ego 9 列
缺失帧每列均为 1；下表含义适用于有效帧。所有 9 列均进入 interaction 的线性投影，列 0–2 还进入位置嵌入。内部全 1 帧不被长度 mask 单独屏蔽。

| 列 | 含义 | 单位/坐标系 | 计算出处 | 供体建议 | 理由 |
|---|---|---|---|---|---|
| 0 | x | m；固定锚点 ego 局部坐标 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:178；/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:267-269 | 取供体 | 保留供体运动轨迹，与列 1、2 一起保留 |
| 1 | y | m；固定锚点 ego 局部坐标 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:179；/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:267-269 | 取供体 | 与列 0 使用同一坐标变换 |
| 2 | body_heading | rad；固定锚点 ego 局部坐标 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:180；/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:267-269 | 取供体 | 身体朝向随供体自身状态变化，和供体坐标保持同一轴定义 |
| 3 | speed_magnitude | m/s；旋转不变的速度模 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:181 | 取供体 | 供体自身运动；没有 vx、vy 两个输入列 |
| 4 | first_seen_track_id | 无量纲整数，以 float32 存储；来源窗口的首次出现编号 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:182 | 取被替换候选 i | 模型读取该编号；属于来源窗口标识，建议复用被替换候选 i 的编号并保持 sidecar token 映射 |
| 5 | is_pedestrian | 0/1；类别 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:183 | 取供体 | 供体类型属性；列 5:8 作为整体 one-hot |
| 6 | is_vehicle | 0/1；类别 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:184 | 取供体 | 同上 |
| 7 | is_bicycle | 0/1；类别 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:185 | 取供体 | 同上 |
| 8 | relative_history_time | s；窗口内相对时间 | /root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:186；/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:239-240 | 按目标窗口时间戳重算 | 时间属于窗口采样网格；按目标窗口实际历史时间戳减首帧时间重算，不能把来源窗口绝对时间带入 |

模型读取：`/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:653–674`。

## WF 非 ego 9 列
缺失帧每列均为 1；下表含义适用于有效帧。所有 9 列均进入 interaction 的线性投影，列 0–2 还进入位置嵌入。内部全 1 帧不被长度 mask 单独屏蔽。

| 列 | 含义 | 单位/坐标系 | 计算出处 | 供体建议 | 理由 |
|---|---|---|---|---|---|
| 0 | x | m；固定锚点 ego 局部坐标 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:174；/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:254-256 | 取供体 | 保留供体运动轨迹，与列 1、2 一起保留 |
| 1 | y | m；固定锚点 ego 局部坐标 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:175；/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:254-256 | 取供体 | 与列 0 使用同一坐标变换 |
| 2 | body_heading | rad；固定锚点 ego 局部坐标 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:176；/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:254-256 | 取供体 | 身体朝向随供体自身状态变化，和供体坐标保持同一轴定义 |
| 3 | speed_magnitude | m/s；旋转不变的速度模 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:177 | 取供体 | 供体自身运动；没有 vx、vy 两个输入列 |
| 4 | first_seen_track_id | 无量纲整数，以 float32 存储；来源窗口的首次出现编号 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:178 | 取被替换候选 i | 模型读取该编号；属于来源窗口标识，建议复用被替换候选 i 的编号并保持 sidecar token 映射 |
| 5 | is_pedestrian | 0/1；类别 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:179 | 取供体 | 供体类型属性；列 5:8 作为整体 one-hot |
| 6 | is_vehicle | 0/1；类别 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:180 | 取供体 | 同上 |
| 7 | is_bicycle | 0/1；类别 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:181 | 取供体 | 同上 |
| 8 | relative_history_time | s；窗口内相对时间 | /root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:182；/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:228-229 | 按目标窗口时间戳重算 | 时间属于窗口采样网格；按目标窗口实际历史时间戳减首帧时间重算，不能把来源窗口绝对时间带入 |

模型读取：`/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:567–588`。

## ego 行与非 ego 行不同
ego 不属于供体池；不能将其列 4–8 解释成非 ego 的编号、one-hot、相对时间。

| 列 | ego 含义 | 单位 |
|---|---|---|
| 0 | rear_axle_local_x | m |
| 1 | rear_axle_local_y | m |
| 2 | rear_axle_heading_plus_rot_wrapped | rad |
| 3 | rear_axle_velocity_2d.x | m/s |
| 4 | rear_axle_acceleration_2d.x | m/s² |
| 5 | wrap(tire_steering_angle + rot) | rad |
| 6 | dynamic_car_state.angular_velocity | rad/s |
| 7 | int(history_time_s − first_history_time_s) | s，整数截断 |
| 8 | constant_zero | 无量纲 |

ego 计算：SF utils.py:190–218；WF utils.py:186–215。interaction 分支仍读取全部 9 列；专用 ego-history 分支只取前 8 列（SF:686–696；WF:600–610）。

## 坐标、时间与缺失
原点是锚点 ego 后轴，旋转角为 `−anchor_heading+π/2`，+Y 为前方、+X 为右方；20 帧历史共用此原点和旋转，不逐帧变化。非 ego 列8是距首历史帧的相对秒，首帧0，末帧约1.9秒；缓存 `history_times` 则距锚点、约−2至−0.1秒。两者不是绝对时间。

非 ego 行初始化为全1；首末时间过滤 (`last>=1.8 & first<0.5`) 不保证中间全部有效。供体有效性沿用 composition：5:8 是严格0/1且和为1，并要求20帧全部有效。没有新增低速朝向处理。输入有身体heading、标量速度，没有vx/vy；不能仅由速度模获得运动方向。有效位移原则上可表示运动方向，本轮不计算。

## 排序、地图与供体自洽性
排序公式与限制：min_t {x_t²+y_t²；若 x_t=y_t=0 则该帧值置1e8}，单位m²，20帧取最小值；两模型键相同，SF K=18、WF K=19。`argsort()`未设置stable=True且无次级键，并列沿用原CPU次序。全1缺失行没有被此距离公式排除。

地图 matrix 实际包含车道/连接车道中心线端点、左右边界、信号灯编码与段/线编号，固定锚点ego坐标、m；查询半径100m、最多60条线、每条21个点组成20段。查询半径不是每个点都落在100m内的裁剪约束。人行横道虽被查询且有配置，未写入matrix；输入没有人行道或其他可步行区域。只有有序端点表示的线方向，没有独立的行驶方向字段。

matrix坐标字段（32维末端负索引）：−1/−2=前端点x/y，−3/−4=后端点x/y，−12/−13=左边界x/y，−14/−15=右边界x/y；−5=lane flag，−6=段编号，−7=线编号，−8至−11=信号灯编码；−17/−18=上上个中心线点x/y。向量其余未赋值通道为0。

中心线、左边界、右边界分别按最小距离独立排序；tls_data未跟随中心线重排。关联一致性不由当前代码保证，本轮不重建或更改地图。

保留供体0:3并不旋转平移，内部局部轴定义和身体heading仍一致；速度模和one-hot可一起保留。和目标地图/ego/其他agent的场景关联不保证自洽。保留来源ego局部坐标不等于映射到目标真实道路；本轮不做匹配或特征分布计算
确认列4复用候选编号、列8按目标历史时间戳重算；如果采样间隔不同，供体位置/速度是否重采样留待后续，当前不执行

## 核对证据与人工决定
完整样本输入范围见 `report.md` 与 `sample_evidence.json`；窗口、供体与依赖核查见 `dependencies.json`、`window_time_checks.csv`。

- 确认列4复用候选编号、列8按目标采样时间网格重算的建议。
- 低速身体朝向与位移运动方向的使用规则留待下一步决定。
- 输入没有可步行区域，决定后续是否需要额外地图来源；本轮未重建。
- 确认接受默认不稳定排序，并注意WF原始键差值不可得、两模型K不同。
- 地图独立排序与信号灯关联问题仅记事实，后续是否处理由人工决定。
- 未发现无法判定的非ego列；地图有序点的合法行驶方向未从DB核验。