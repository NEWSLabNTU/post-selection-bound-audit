# UniTraj第三backbone截断筛查

CPU读取开发DB；80个recordings、994个既有outcome-blind窗口；20封存DB未读取。未训练/预测第三backbone，未下载新数据。主口径为unitraj五类，ego计入总K。

|模型|K（含ego）|完整窗口|窗口截断率|recording等权截断率|存在截断的recordings|
|---|---:|---:|---:|---:|---:|
|AutoBot|15|994|74.04%|72.40%|76/80|
|MAE(pretrain)|15|994|74.04%|72.40%|76/80|
|Wayformer|32|994|47.59%|48.08%|63/80|
|MTR|64|994|16.40%|15.92%|33/80|
|Forecast-MAE|100|994|6.04%|6.05%|15/80|
|EMP|100|994|6.04%|6.05%|15/80|

MAE(pretrain)仅计数参照，不作为第三轨迹预测backbone。dynamic/all上下参照、每窗口状态、城市表、静态候选数量见CSV。

## 预处理核验边界

5个开发窗口已用真实nuPlan SDK对象调用官方ScenarioNet/UniTraj原函数体，核对类别、历史token、mask、排序和预算。为避免安装与地图加载，本轮用轻量函数harness执行，未认证完整磁盘转换/loader/插值流水线；正式接入第三backbone前仍需完整端到端转换核验。future为无效零占位，不读取GT。

筛查仅显示固定预算是否有截断机会，不证明headroom或可学习性，不据此声称第三backbone有效。