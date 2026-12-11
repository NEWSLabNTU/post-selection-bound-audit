# SF/WF fixed-budget selection：开发集数据规模学习曲线

状态：探索性开发研究；本文件在新的 exhaustive gains、20/40/64 selector训练与outer-test比较之前冻结。此前已观察同一开发池40-recording旧A方差pilot与其描述性均值，故本轮不能称全新确认。当前客户端日期2026-10-11；注册以真实UTC时间另存，不用文件名盐值当日期。20个sealed recordings不访问；不执行UniTraj工具/模型，只交付筛查说明。

研究问题：同一184D、同一MLP与2BCE+RankNet协议下，增加独立训练recordings是否改善held-out recordings的fixed-budget selection收益。SF K=18、WF K=19，各自native preprocessing/candidate pool，ego不计入K。Frozen predictors和mini-only来源范围证明复用；D=原生Top1 ADE(S0)-Top1 ADE(swap)，D<-.5m只称trajectory ADE catastrophic harm。

样本：原80 ordinary-development recordings、每recording独立vehicle-day；复用capacity审计固定15s时间网格与cap20 outcome-blind anchors，预计994窗口，未读取任何新gain重新筛窗。按city分层SHA排序分5 outer folds，每city每折4 recordings，共16 test/64 train。每fold用同一个预先固定city分层顺序，取每city5/10/16得到20/40/64嵌套训练子集。子集只看ID/city；单次固定subset draw，不据收益重复抽样。每规模4 inner folds，组隔离；20组每inner-val约5 recordings，停止选择噪声单独报告，不将其混称样本量的纯因果效应。

前端：本轮独立数据增量仅作用于A selector。原5 frozen old-Val100 motion donors/VAE/z不重训；旧donor全部未见这80个recordings；outer fold f固定使用old donor f，所有规模/inner folds/seed相同，不借用其余新数据。此限制明确区分selector数据扩量与端到端front-end扩量；允许SF-derived未来预测信息，暂不消融。X=原shared120+per-agent future16 pair，feature输入显式白名单排除labels。LayerNorm-only，不拟合额外全数据mean/std。

模型：原LayerNorm184→64→SiLU→32→SiLU→1，14321参数；AdamW lr=.001 WD=.0001，clip5，512随机pairs/合法action-window/update，eps=1e-5，loss=2BCE+RankNet；三seed 20261006/07/08，初始化torch.manual_seed(seed+outer_fold)，pair RNG同规则。决策maxscore>0取argmax，否则no-op；并列第一按原action索引。训练仅有legal swap的窗口，窗口等权；每update完整遍历该训练组全部可训练窗口，GPU共享完整batch前向后做一次optimizer.step，故有效epoch=update，action数/窗口数/总exposure另报。向量化与逐scene旧loss/gradient须先通过数值对照，不改变full-population update语义。没有未来GT输入、no-op额外特征、risk gate、新loss或LR schedule。

候选checkpoint50/100/250/500/1000；每条inner trajectory从同一初始化连续到1000。每backbone×outer fold×size独立选step：3seed utility先窗口平均、每inner-val recording窗口平均、再所有本规模cross-fitted inner-val recordings等权mean U；同值取较早step。inner各折曲线及其分别argmax步数只诊断，不能各挑最优混合。选定后3seed从头refit该规模全部20/40/64 recordings，仅评固定16 outer-test一次。连续inner trajectories=2×5×3×4×3=360；refit=90。技术失败不得静默替换、删除或将truncated窗口U填0；可复现修复记录保留，不能改变scene抽样。N<=K结构性utility0；其原生baseline与multimodal指标仍单独核验，无法forward则明确报告这些指标的技术缺失，主U结构性计数保留。

标签生成：各模型独立exact exhaustive r=1；action顺序(o=0..K-1,i=K..N-1)，subset按各自native distance order恢复。输出D/J0、oracleG1、beneficial比例与random mean/Top5% mean描述性。原生fp32模型，TF32关闭、确定性eval；固定同scene batch8评估全部swaps，每scene baseline+首/中/末action核验singleton差<=2e-5m，repeat/order/native复现<=1e-5；最终所有旧/新选中action用singleton重新评估主U并检查D缓存，不能用batch误差给结论加分。若batch校验失败，该scene注册为技术未通过并先修实现，不挑数据。

主估计量：每window先平均3seed U，再每recording所有固定窗口平均，最后80recordings等权；N<=K的U恒0。95% two-sided recording-mean tCI保持原冻结方法，报告其对重尾/同fold共享模型和CV refit随机性的限制；fold和seed不是独立recording，另列逐fold/seed。差异CI对相同recording的paired U差，同样先seed平均。条件N>K次要口径明确分母，不用全体截断比例简单换算。

主扩量对比 Δ64-40：SF和WF两者paired tCI下界>0，才称存在cross-backbone继续扩量的证据（固定两模型intersection-union，不额外多重校正）；若只有一个通过，分别报告、保留联合门槛；跨0记无法判定，不能宣称平台或学不到。次要Δ64-20回答较大范围数据规模变化，Δ40-20纯描述；次要显著不得替代主扩量判据。未通过64-40但64-20通过只能称长区间增加有效，不能保证继续超过64仍有效。旧A15policy平均与新A3seed配对辅助，不能归因纯数据数量。

价值判据与扩量判据独立：新64 A在SF/WF的mean U两个tCI下界>0才说明本开发协议下两模型有正收益证据；学习曲线向上但U仍负不能称实用成功。+10mm为全窗口规划目标，不是点估计最低门槛，不从实际结果改规划效应。WF方差pilot未认证303资源下可确认，故本轮不自动打开sealed，无论开发结果多好。

报告：mean U、relative ADE、两侧各10% trimmed mean、worst5/10%、catastrophic policy/action及recording事件计数、执行率、beneficial、oracle percentile/regret/capture、D/J0；WF固定Top1 ADE主指标、minADE@native probabilityTop6/minFDE@6/MR@6(3秒，2m final miss)补充；SF单mode同定义。所有动作仍由Top1 ADE标签训练，补充指标不能选step/方法。报告各规模step、epochs、有效训练windows/actions、各inner fold的最优步数分散、3seed稳定性。未见新尾部仍可能存在；不能据低SD保证安全或把ADE harm写成驾驶风险。

下一步解释：64-40联合通过→值得继续规划独立数据扩量；64-20改善但64-40不确定→有限数据扩量信号，顶端斜率未判定；均无清晰差异→证据不足，结合效应CI判断研究投入，不临时改loss/architecture/threshold。全部原数据/模型来源、代码/注册/子集/训练选择hash和错误修复记录随报告保留。
