本轮目的：跨距离Top-K backbone的fixed-budget downstream-conditioned agent selection泛化诊断；数据消融须满足独立样本门槛。

冻结模型只读评估：原v3 WF可评估64 scenes；同场景SF/WF交集64。SF原生单模式，WF概率Top6；3秒30帧，MR=最终误差>2m。全部15 policies先场景内平均；不当作15倍独立样本。

|模型|方法|N/recordings|baseline ADE(m)|mean U(mm)|trimmed U(mm)|worst5 U(mm)|cluster CI(mm)|
|---|---|---|---|---|---|---|---|
|SF|A|64/6|0.552969|-0.020|-0.154|-103.467|[-3.343,15.720]|
|SF|B|64/6|0.552969|-14.468|-12.100|-220.597|[-20.218,17.953]|
|WF|A|64/6|0.843383|-0.483|1.789|-200.105|[-15.827,1.271]|
|WF|B|64/6|0.843383|-25.986|-11.879|-438.804|[-28.998,-9.703]|

A=原inner-stopped BCE2RankNet强对照；B=Listwise。Cohort为开发队列的技术可评估子集，不是自然分布confirmation。CI只作recording聚类描述性不确定性。

补充预测指标：

|模型/方法|modes|minADE baseline→selected|minFDE baseline→selected|MR baseline→selected|
|---|---|---|---|---|
|SF/A|1|0.552969→0.552989|1.594642→1.602830|0.2969→0.2958|
|SF/B|1|0.552969→0.567437|1.594642→1.669415|0.2969→0.2927|
|WF/A|6|0.370457→0.365443|0.890423→0.878888|0.1719→0.1500|
|WF/B|6|0.370457→0.375251|0.890423→0.901629|0.1719→0.1448|

D剩余池审计：195890 metadata candidates，统一排除所有530次既往尝试的±60秒扩展窗口后，剩余0个注册窗口。理由：strict_isolation_remaining_development_pool_exhausted。确认池3个recordings内容继续封存。此结论不等于全部nuPlan-val耗尽。

独立危险监督仍为v3的2个episode/2个recording；不开展三组训练。5个episode仅资源节点；未来样本量根据30pp配对召回改善与统计精度规划。

SF技术失败记录、每policy/fold/seed、两种veto反事实诊断、每scene原始完整轨迹、fingerprints和重复/order/native sanity均随报告保存；没有更新selector/risk/motion/trajectory模型。

辅助诊断（只针对各policy实际选中的Top1，先policy内计算再scene平均；不等于exhaustive swap oracle）：

|模型/方法|完美拒绝所有D<0后U(mm)|完美拒绝D<-0.5后U(mm)|catastrophic/all scene-policy|catastrophic/executed|unique catastrophic scenes|swap rate|
|---|---|---|---|---|---|---|
|SF/A|18.396|2.062|0.2083%|0.2096%|1|99.3750%|
|SF/B|23.146|-8.860|0.8333%|0.8351%|3|99.7917%|
|WF/A|18.843|4.702|0.7292%|0.7856%|1|92.8125%|
|WF/B|20.705|-7.135|1.8750%|2.0225%|4|92.7083%|

稳定性（新场景由15个固定训练模型分别预测，fold仅指旧训练来源，不是新场景上的5个独立test folds）：

|模型/方法|3seed均值(mm)|seed sample std(mm)|positive seeds|positive teacher-fold means|
|---|---|---|---|---|
|SF/A|[2.46, -3.242, 0.721]|2.922|2/3|3/5|
|SF/B|[-16.038, -13.557, -13.808]|1.366|0/3|0/5|
|WF/A|[-5.04, 1.044, 2.547]|4.017|2/3|2/5|
|WF/B|[-27.913, -23.442, -26.604]|2.299|0/3|0/5|

未来门槛：要检测30pp配对召回改善，在预注册discordance .3/.5/.7、每比较双侧alpha .025和power .8假设下，分别约需29/54/76个独立held-out配对事件；这是敏感性规划，recording相关性会进一步限制有效样本量。召回95%Wilson区间最坏半宽≤15pp需要39个独立测试事件。绝不能把训练集总episode数、policy/seed/action重复代替这些测试单位。

工程核验时在第一次样本量gate计算前修正Wilson半宽实现并新增检验；原source/registration保留。模型、输入、选择、gain计算、主实验统计口径没有更改。

阶段判断：强对照A在新场景的Top1 mean U接近零；B两个backbone中心收益均下降，且WF perfect-catastrophic veto仍负，说明只消除灾难Top1不足以恢复B收益。WF A多模态minADE/minFDE点估计改善，但未构成SF/WF总体稳定成功或独立confirmation。补充指标与Top1 ADE不同，不能据此临时换监督/选方法。

D核验仅包含预注册tagged metadata候选、边界裕量与当前60秒排除规则；由于uniform排除了技术失败尝试的邻域，不能解释为其它token都不具备WF技术可用性。要继续增加未开发独立监督，需要额外未使用recordings，或另行预注册更密集同recording诊断；后者不自动增加独立episode，也不能混入本轮计数。

完成验收：全部128 scene-model记录、3840 scene-policy记录、source/model/input/feature/trajectory SHA、每场景SF/WF时间与GT对齐、全candidate排列恢复后的模型输入相等、独立指标重算通过；GPU forward已结束。
