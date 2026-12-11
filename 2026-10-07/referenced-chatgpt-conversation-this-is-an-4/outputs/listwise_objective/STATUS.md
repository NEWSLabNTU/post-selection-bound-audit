# 当前执行状态

2026-10-10。本轮已获用户授权执行完整三组objective实验。冻结缓存已送到新服务器；4200个184D矩阵在本地完成去重表示的字节一致性验证，服务器恢复后还将再验证。

新服务器有16核CPU配额。GPU依赖需约3.05GB且下载受限，正式训练前转为该服务器CPU，三组同环境重跑。CPU依赖已完成安装，Torch2.7.1+cpu/NumPy2.0.2/SciPy1.15.3；4200个矩阵恢复及baseline loss/梯度、确定性和no-op/list排序预检全部通过。实测0.016–0.022秒/update，所有训练位于服务器。

用户此前明确要求暂停过夜，保留40/360条已完成inner trajectories。2026-10-10已在原服务器48329恢复并完成同一CPU环境的完整实验。旧服务器不参与计算；已完成模型校验后复用，未完成trajectory从原seed重新开始。360条inner trajectories、30个独立选步、90条scratch refits全部完成；最终审计核验36000次inner-val及1800次outer-test决策。暂停记录见pause.json，最终证据见results/audit/final_audit.json。

本轮A：SF +15.050mm、WF +9.222mm；B：SF +10.684mm、WF −5.509mm；C：SF +5.749mm、WF −16.371mm。B改善WF oracle percentile(50.14→36.62)，其它99scene均值点估计(7.911→15.575mm)，但灾难负尾反弹使全100均值为负。C未抑制这一问题且削弱排名；两组未通过预定双模型条件。完整解读见实验结果.md。

协议见PROTOCOL.md和plan.json。预定360条inner trajectories、30个独立选步、90次scratch refits。A原2BCE+RankNet、B整list CE、C=B+期望负收益惩罚；184D、MLP、split、motion-donor隔离、native K与独立gains保持。
