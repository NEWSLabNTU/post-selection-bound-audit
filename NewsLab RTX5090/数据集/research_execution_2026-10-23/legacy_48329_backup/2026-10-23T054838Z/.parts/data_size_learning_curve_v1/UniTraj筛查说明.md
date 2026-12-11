# 第三backbone低成本筛查：仅操作说明，本轮未执行

1. 固定UniTraj版本、待接模型和配置；从代码核对该统一实现的candidate类型/历史可用性规则、距离参考center、排序与max-agent预算，注明预算是否包含ego/target。不能把统一实现结论归给原官方repo。
2. 核对checkpoint的训练数据、上游预训练和验证来源；与新evaluation recordings及vehicle-days做交集审计。来源不明则不能叫独立训练外验证。先检查模型的数据格式、坐标系与预测时域能否适配nuPlan，不能假定现有SF/WF缓存可直接使用。
3. 仅用80 development recordings的既定outcome-blind窗口，按模型原生candidate规则统计N、N>K窗口比例、recording等权比例和独立可用recording数量；不forward、不生成gain、不训练。20 sealed recordings不参与。截断率高只表明有选择机会，不能证明headroom或可学习收益。
4. 根据数据/来源兼容性与截断机会选一个模型；在任何该模型收益可见之前，注册native DistanceTopK与learned同budget比较的J、标准预测指标、split和资源预算。若K或ego定义不同，保持其原生预算，不为了与SF/WF一致改K。
5. 之后另外执行第三模型首次价值审计；描述oracle空间与实际held-out learned utility的不同，不因min指标较好临时替换已冻结主指标。本文件不授权本轮自动执行该任务。
