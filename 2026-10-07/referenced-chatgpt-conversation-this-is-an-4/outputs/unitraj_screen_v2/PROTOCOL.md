# UniTraj 第三 backbone 截断筛查（CPU、元数据诊断）

运行前冻结：复用已有80个开发recordings的994个outcome-blind窗口，不新增数据、不读封存DB、不计算任何第三模型收益。不使用旧5窗口试运行作为本轮结果。

主口径=下载脚本 unitraj：vehicle/pedestrian/bicycle/traffic_cone/barrier。dynamic/all仅下/上参照。历史21帧、10Hz、2秒含当前；MergedPointCloud，最近网格误差<=30ms。窗口缺历史单独记录、不能默认为ok。ego占槽位，非ego候选+1>K。K：AutoBot15、Wayformer32、MTR64、Forecast-MAE100、EMP100；MAE(pretrain)15仅计数参照，不作预测backbone。

必需开发白名单和封存deny-list，DB路径必须匹配原partition的开发filename、父目录ordinary_development。记录窗口/recording双口径；城市分层计数只使用已存在元数据。

预处理抽查：各城市第一个固定开发窗口，外加静态候选数最多的开发窗口（同值按scene_id），共最多5窗口；选择只看历史类别、不看outcome。比较SDK索引采样与SQL网格token；真实SDK对象进入官方ScenarioNet extract_traffic、UniTraj get_agent_data的原函数体。轻量源码函数harness跳过地图/磁盘加载器、使用空且无效future占位，不读未来GT；不是完整安装后的端到端转换认证。检验类别、历史有效track数量、cone/barrier保留(type0)、距离排序、TopK/padding/historymask；不训练或预测。

若tokens/数量不一致，停止把SQL筛查当作正式native-equivalent结果，给出差异；不得静默修改抽样。源码函数执行与完整数据流水线的边界在报告注明。
