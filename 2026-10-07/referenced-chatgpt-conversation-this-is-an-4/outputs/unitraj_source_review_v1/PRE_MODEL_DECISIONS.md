# 第三backbone：已同意的原则与正式执行前条件

本文件记录用户已同意的设计原则；不是完整的第三backbone实验注册。模型、训练池、采样名单与检验力仍需补齐后才能正式注册。没有运行筛查、转换、模型或训练，也没有修改当前SF/WF学习曲线协议。

## 截断口径

主口径明确为脚本`unitraj`：窗口字段`n_past_unitraj`与`trunc_unitraj_*`，汇总表`variant=unitraj`。只包括vehicle、pedestrian、bicycle、traffic_cone、barrier；history有效性按原生21帧/10Hz口径。dynamic和数据库all仅作下/上界参照，后者包括被ScenarioNet删除的类别，不能作为主计数。

固定ego作为预测target（only_train_on_ego=True）时，截断条件是非ego候选数+1>K；K是包含target的max_num_agents。不加旧SF/WF cap100；MAE(pretrain)预算可以作为预处理参照，但没有forecast head的预训练模型不能作为第三trajectory predictor。

全量部署前必须核对新版脚本SHA，记录原5窗口旧版试跑，不混入新版主表；选定模型后，用真实ScenarioNet+UniTraj预处理验证几个预定窗口的类别、history tokens、candidate counts、排序、target槽位与mask一致。主模型配置、remove_outliers取值和converter/devkit commit一起存档。

已读新版：Downloads/unitraj_truncation_screen.py，SHA256 `a0a6259f5193ca445af6ea9a8fea0b61744eabaaea745cdcfa3fa3e32118978f`。只做静态检查，没有重跑其合成测试、上传服务器或启动全量筛查。五类与unitraj输出已存在。仍需处理：当前missing history帧可被标为status=ok；history SQL未限定lidar channel。正式筛查需分别报告不完整历史、明确失败分母，不能把缺帧窗口当完整窗口；限定native MERGED_PC或证明数据源等价，避免多sensor时混帧。封存deny-list当前是可选参数，正式入口必须强制提供并与80-development allow-list核验。

## 指标与研究范围

新UniTraj研究统一minADE@6定义J、D、inner stopping和主U；Top1 ADE、minFDE@6、MR、brier-minFDE为固定补充。核验实际六个最终mode；固定mode概率定义与排序、未来时域/valid mask/ego参考点。brier-minFDE = minFDE@6 + (1-p_bestFDE)^2，bestFDE为六mode中FDE最小者，概率归一化和并列处理必须一致；不能单凭该指标声称概率校准充分。

SF/WF当前Top1研究和新minADE研究分别报告，不能合并其utility或效应量。旧Top1 labels不能用于宣称新的minADE监督；若只评旧selector直接迁移，须明确标为跨指标迁移诊断。新研究的方差/power须由自己的development pilot估计，不能套用SF/WF sigma或303资源规划线。

## 新backbone来源

审计措辞为目前未找到可用、兼容且来源可认证的公开checkpoint，暂按自训规划，不以没有搜到证明不存在。backbone训练、预训练和验证/选checkpoint都排除selector开发80、封存20及对应vehicle-days；自身验证池独立划分，来源manifest、commit、配置、weights/cache SHA和停止选择记录保留。现有mini-only作者声明不能替代新模型来源审计。新增模型训练/验证占用独立数据后，确认池的剩余资源需重新核算。

## 将来SF单模型确认

必须另行注册并用新的独立确认recordings；原20 sealed仍保留给联合研究。注册如实披露已见SF方差pilot及届时已见的学习曲线/其他开发结果，说明单模型主张的选择依据。仅提前同意这一原则，不代表已经选定最终方法、样本量或启用确认。
