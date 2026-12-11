# 第一批项目外读取清单与路线证据核对

范围：2026-10-28第一批本地工程开始以来的**可从现有命令/摘录核实的显式项目外文件读取**，补记于2026-10-29。只用本项目已有证据编制，没有重读外部源码或真实数据。

## 逐项获批的5个项目文件

批准依据：用户明确批准 `LOCAL_BATCH1_MISSING_SOURCE_READ_REQUEST_20261028_2320.md`，附run02 SHA匹配、大小上限、凭据检查、结构参照及读完上锁条件；policy.source_read保留原话，状态已关闭。总34,207B；完整哈希与逐文件大小见 `audit/source-text/batch1_approved_source/CAPTURE_RECORD.json`。外部根路径为 `/home/thsxw/real-Skillformer-master/real-Skillformer-master/`。

| 外部完整路径 | 目的 |
|---|---|
| /home/thsxw/real-Skillformer-master/real-Skillformer-master/Wayformer/wayformer_config.py | 模型结构和配置副作用核对 |
| /home/thsxw/real-Skillformer-master/real-Skillformer-master/Wayformer/fourier_embedding.py | 真实FourierEmbedding定义 |
| /home/thsxw/real-Skillformer-master/real-Skillformer-master/Wayformer/state_attention_encoder.py | 真实历史编码器定义 |
| /home/thsxw/real-Skillformer-master/real-Skillformer-master/config/wayformer.1.json | 结构参照和与预注册逐项差异 |
| /home/thsxw/real-Skillformer-master/real-Skillformer-master/utils/common_utils.py | 缺失辅助代码/导入关系静态核对 |

## 现有nuPlan依赖源码（11个唯一文件）

批准依据必须区分：用户的本批最小例外允许调用现有NumPy/PyTorch/nuplan-devkit、合成测试、不安装依赖；**没有找到这11个源码文件逐项由用户批准读取的记录**。执行者将“既有依赖开发许可”解释为可只读核对API源码，随后由root向协作代理确认单文件三定义读取。root的确认不是用户的逐项批准，不能回填成明确授权。交接第2节的项目外读取逐项审批要求与这一解释之间的边界，现如实披露；本次补清单不追认，也不授权新的外部源码读取。

下表证据均在 `aris-handoff/audit/source-text/`；路径来自摘录头，不是本轮外部枚举。query_session的绝对路径由同一已记录nuPlan安装根和摘录中的相对路径拼接，注明该来源而非本轮定位。

| 外部完整路径 | 目的 | 已有本地证据 |
|---|---|---|
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py | 核对scenario初始化、历史/未来/地图/路线API，避免默认下载 | batch1_nuplan_api_20261028_2314.txt；batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py | 核对scenario辅助类型/提取选项 | batch1_nuplan_api_20261028_2314.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/nuplan_db/nuplan_scenario_queries.py | 核对普通token、ego、tracks、TLS、roadblock查询 | batch1_nuplan_api_20261028_2314.txt；batch1_nuplan_map_interface_20261028_2332.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/common/maps/nuplan_map/map_factory.py | 识别地图初始化/缓存构造 | batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/maps_db/gpkg_mapsdb.py | 核对只读向量图所需API、投影、下载/缓存副作用 | batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/common/blob_store/local_store.py | 确认默认文件写入及本地store行为 | batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/common/blob_store/creator.py | 确认blobstore/默认远端构造 | batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/common/blob_store/s3_store.py | 识别默认远端/下载路径（只读源码，未联网） | batch1_nuplan_map_api_20261028_2328.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/common/maps/nuplan_map/nuplan_map.py | 核对可注入只读maps_db接口 | batch1_nuplan_map_interface_20261028_2332.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/database/nuplan_db/query_session.py | 确认默认SQLite连接模式，设计私有只读绑定 | batch1_nuplan_query_session_api.txt |
| /home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/nuplan-devkit/nuplan/planning/training/preprocessing/feature_builders/vector_builder_utils.py | 仅三定义：LaneSegmentLaneIDs/get_lane_polylines/get_traffic_light_encoding，核对ID与排序 | batch1_nuplan_lane_binding_api.txt |

vector_builder_utils原文件SHA `303cf8940608031d7938f2b752102fd71c92600499c49e99b2b0013da1f79847`；其他摘录并非全文件快照，没有全文件SHA的不得补造。

## 运行时读取与清单局限

- 已批准的合成测试/环境探测使用Windows `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe` 和WSL `/home/thsxw/miniconda3/envs/wayformer/bin/python`。解释器会隐式加载标准库、包模块、扩展库、版本metadata；这属于使用已有环境的运行读取。
- 当时没有文件系统级逐文件读取日志，因此**无法事后给出所有隐式加载文件的精确路径**；本表不冒称“所有系统文件读取的完整审计”。库根/具体版本与测试用途见 `LOCAL_BATCH1_ENVIRONMENT_20261028_230942.json` 及R03两版REPORT。
- 临时合成DB、GPKG、控制和数值产物位于各测试的tempfile目录，路径随机且用完删除；代码和测试日志证明用途，但没有保留完整临时路径清单。它们不是用户数据，也不应混作外部真实数据。
- 本批还读取了项目内已有捕获代码、审计源码导出和文档；这些是本项目路径内读取，不在外部显式表中。
- 本批没有访问服务器、真实nuPlan DB/地图、mini、旧权重或历史数值结果。没有因编制本清单新增这些读取。

## 路线理由能核实到哪一步

补记：2026-10-29后续R03 v3、R06、R05、K合成测试继续使用上述已获批解释器/依赖，完整版本见各REPORT及LOCAL_BATCH1_COMPLETION_20261029.json；没有新增显式外部源码摘录、真实数据或服务器读取。WSL进程启动权限单独经自动执行审核处理，仅限这些已获批合成测试；不把运行时隐式读取伪称为逐文件审计。项目内已捕获的四份模型源码及S2特征模块仅在项目内读取、校验与执行所需定义。

1. `batch1_nuplan_api_20261028_2314.txt:74–78`：get_route_roadblock_ids调用按lidar token查询路线。
2. 同文件153–171行：查询联结lidar_pc与scene，读取 `scene.roadblock_ids` 并按空格拆分。确认路线来自场景级持久字段，并非纯静态地图几何查询。
3. `batch1_nuplan_map_api_20261028_2328.txt:13` 只显示导入 `get_roadblock_ids_from_trajectory`，没有其实现/调用上下文或scene字段生成流程。**据此不能证明已存路线字段一定由实际未来轨迹生成、也不能证明任意场景都包含锚点后去向**；该部分理由证据不足，不称已核实，也不称已证伪。已告知用户，不扩大读取。
4. 地图范围是用户明确决定，因此仍执行只用lane/lane_connector、上限60；路线与crosswalk不进入新输入，不保留路线查询能力。原10/5数值保留为历史登记，注记继承处理器从未生效。
5. 旧处理器按位置关联交通灯且几何独立排序，旧模型输入可能错配，是历史结果局限；新流程按同一lane ID绑定后统一排序，不回看或重算旧结果。

