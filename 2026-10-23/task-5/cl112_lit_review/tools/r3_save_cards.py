# -*- coding: utf-8 -*-
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
C=json.loads((R/'reviewed_cards.json').read_text(encoding='utf8'))
new=[]
def card(id,short,title,authors,year,venue,url,pages,task,budget,actions,oracle,policy,controls,stats,finding,quote,qref,relations):
 new.append(dict(zip(['id','short','title','authors','year','venue','url','pages','task','budget','actions','oracle','policy','controls','stats','finding','quote','qref','relations'],[id,short,title,authors,year,venue,url,pages,task,budget,actions,oracle,policy,controls,stats,finding,quote,qref,relations])))
card('knowmtp','KnowMTP','KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving',['Rufan Bai','Tianyi Xue','Tiantian Zhou','Weiwei Wu','Changle Li','Yuhuan Lu'],'2026','CVPR Findings 2026（CVF 官方论文页及 PDF 水印）','https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html','正文 10 页（980–989）及独立 Appendix A 1 页，均已读',
'车辆为主的多 agent 轨迹预测，WOMD 与 nuPlan；GameFormer、MTR、BeTop、EDA；历史 1s/2s，预测 8s（§5.1）。',
'§4.2/4.3 top-K；附录 A 网格 K∈{3,5,10,20}、R∈{5,10,20,30}，最终 K=5 或10。§4.4 明确使用原训练损失训练整合后的基线，非证明冻结模型仅换输入；调参所用 split 未说明。',
'按历史状态嵌入 L2 相似度保留 top-K，另以 TTC/TET/TIT 的安全嵌入相似度选 top-K（不是直接按碰撞风险从大到小）；含局部区域半径 R。不是至多单删/单换，无原生截断外、压紧尾部槽约束；两个过滤器集合组合细节不充分。',
'无每窗口 GT 输入选择 oracle 或全部合法动作穷举；附录 exhaustive 指 K/R 超参数组合，不能写成 oracle。',
'§4 只用历史位置/速度/朝向/类型及安全指标；§5.1 有 train/val/test 数量，nuPlan 189377/23672/23672，不是全量 nuPlan 车日确认。无上限兑现率。',
'Table 3 去除 pos/vel/angle/type/safety；没有同一 o 条件的补入、随机删除/补入精确期望，也没有单删 no-op 策略竞争。',
'未报告预登记、封存一次确认、vehicle-day 等权或聚类推断。附录按预测效果搜索 K/R，未交代锁定集；正文个别口头“all metrics”与 nuPlan MR 小幅变差不一致。',
'直接先例是模型兼容的历史运动/安全驱动输入选择，在真实预测数据上比较准确率与效率；不等于冻结预测器上的单动作 headroom。Table 2 MTR minADE 1.4211→1.2120，同时 MR .3111→.3156。',
'only the historical states of the most relevant agents are fed into the model.','§4.1，PDF p.4（983）',
[['部分重叠','§4/5 固定数量邻居过滤并在 nuPlan 评估，缺单动作真值穷举上限。'],['部分重叠','§4.2/4.3 历史输入选择已做；无同动作 oracle 与封存车日兑现。'],['相邻','§4/5 没有删除/空槽补入的条件分解。'],['部分重叠','§4/5 用筛选与基线比较，但非学习单删对随机单删。'],['相邻','§5.5/6 有失败案例，无日级 H/L 关系。'],['相邻','§5.1/附录 A 有数据划分和网格调参，无指定封存及相依协议。']])
card('2606.10688','Self-Supervised Relevance','Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis',['Luca Lusvarghi','Javier Gozalvez','Pablo Urbano Hidalgo'],'2026','arXiv 作者后印本；VTC2026-Spring 官方录用列表已匹配（DOI 未核）','https://arxiv.org/abs/2606.10688','1–5，方法、实验、参考文献完整；无独立附录',
'SUMO 模拟车辆，CARLA Town01 的 T 字路口地图，Autoware 规划器；LightGBM 预测对象相关性。不是在 CARLA 跑全部动力学（§II/III）。',
'无固定 K；按道路距离300m收集对象；对象维度与10s模拟未来真值注入固定 Autoware 规划模块；另训练 LightGBM（§II-A/III）。',
'每次将单个对象加入完全空的参考场景，比较5s规划轨迹；没有 CL112 在 K−1 个保留邻居上的空槽补入，也没有同场景截断外单换（§II-B）。',
'逐对象计算规划输出相对空场景的 ADE；这是两条规划轨迹的距离，非相对未来真值的预测损失改善，不取 max/no-op 上限。',
'LightGBM 由 ego 状态/目标及对象运动和预测轨迹回归相关性；数据中的对象预测轨迹由 SUMO 向未来推进得到真值，因此实验证据不等于纯历史部署输入。§III-B 仅评估相关性回归，未评估选择后预测收益兑现。',
'§II-B 显式对比删除与单对象加入空场景，解释两个互相遮蔽重要度的对象；无条件于同一 o 的均匀随机补入对照、无 F_excess。',
'10000 场景，密度50–400辆/km²，80/20训练测试，Bayesian超参搜索、RMSE早停50轮；未说明独立调参集、预登记或按录制日推断（§III-B）。',
'相对空场景做逐对象插入并学习回归影响已有先例；RMSE .5m/R² .79、.9ms/object 是相关性估计，不是预测净收益。作者将其他对象称 confounders，不据此认同所有因果识别主张。',
'Instead, we selectively add each object to an empty reference scenario.','§II-B，PDF p.2',
[['部分重叠','§II-B 逐对象输入干预，度量是规划输出变化，非预测损失最优上限。'],['部分重叠','§III-B 从离线干预监督训练快评分器，但未报部署选择收益或同动作上限。'],['部分重叠','§II-B 明确单对象加入空场景，缺 K−1 条件、随机补入及 F_excess。'],['相邻','§III-C 提议过滤，未实验学习单删竞争策略。'],['部分重叠','§II-B 讨论多对象遮蔽单删影响，未量化 H/L 或日级关系。'],['相邻','§III-B 80/20划分，不是封存车日评估。']])
card('2106.15321','Soft Attention','Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?',['Laurent Boucaud','Daniel Aloise','Nicolas Saunier'],'2021','arXiv 预印本，实读 v1','https://arxiv.org/abs/2106.15321','1–8 全文含参考文献；无独立附录',
'行人 ETH/UCY 五场景，8步观察12步预测（3.2s/4.8s）；复现 VAIN、Social-Ways、Social-BiGAT 为单输出 MSE 模型，取消原 GAN（§IV/VI）。',
'无固定邻居 K；最后观察时刻在场的邻居均可输入，缺失历史零填充；全模型训练及继续微调（§VI）。',
'§V-A 训练时以均匀采样数量及[0,1]随机点轨迹替换全部社交信息；§V-B 为整个 social/trajectory 模块加两个 L0 hard-concrete门，不是逐人单删，随机来源不是其他同场景agent。',
'无输入动作事后最优上限；§IV 批评未来真值挑输出的评估解释，研究自身用单输出，不是 oracle兑现比较。',
'训练学门，测试取确定门值；gate置零社交模块；留一场景测试，没有逐窗口单动作选择器。',
'正常/随机社交/门控三种训练；不是 frozen/no-op vs学习单删与随机单删。',
'§VI 五场景留一测试，另外训练/验证调参；五次重复报均值SD，场景均值平均；无车日、预登记、封存一次确认。',
'§VII Tables II–IV 社交门可置零且精度未差；Social-BiGAT ADE .69→随机.65/门控.62。作者指出门控继续训练可能解释部分改善，不能全部归因于删除。模型数“三/四”及 social-forces/ways 名称有内部不一致。',
'The attention gate is consistently set to zero whereas the trajectory gate always keeps its original value of one.','§VII-c，PDF p.5',
[['部分重叠','§V/VI 随机替换邻居及门控社交输入，非冻结固定K单动作上限。'],['相邻','§VI 留出测试门控模型，无同动作oracle兑现。'],['相邻','§V随机替换是合成噪声且用于训练，不是条件空槽补入增量。'],['部分重叠','§V-B学习关闭社交输入并对照正常模型，非逐人单删或随机删除期望。'],['高度重叠','§VII/VIII 不用社交信息也可维持精度，直接限制敏感性/精度证明有效上下文利用的宽泛主张；未做日级H/L。'],['相邻','§VI 留一场景与重复均值SD，未报告车日封存纪律。']])
card('2312.04540','Sim-to-Real Causal Transfer','Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations',['Ahmad Rahimi','Po-Chien Luan','Yuejiang Liu','Frano Rajic','Alexandre Alahi'],'2023 首版；实读2025 v2','arXiv 预印本，实读 v2','https://arxiv.org/abs/2312.04540','1–17，含 Appendix A–D、全部方法与实验',
'ORCA 行人模拟；ETH/UCY、NBA、JRDB 迁移。AutoBots、D/S-LSTM、Trajectron++、STGCNN、Multi-Transmotion（§5/附录）。',
'场景agent数变化：ID均值13.03，OOD约21/30，非固定截断K14；监督因果 regularizer 微调10epoch，非冻结host（附录B/C）。',
'逐个删除邻居并重新模拟 ego未来，标注直接/间接/非因果效应；另增密度及随机删非因果训练增强。无同场景截断外替换；真值反事实发生变化（§3.3）。',
'§3/5 枚举单删因果效应 E_i=两次模拟真值轨迹距离，ACE比较预测变化与真值变化；不是在固定未来真值下 max误差收益，不是 CL112 H。',
'历史轨迹预测器加对比/排序regularization；没有选择输入的部署策略或oracle兑现；Fig5按真值因果强度采样比较估计斜率。',
'有原模型、vanilla sim2real、随机非因果drop augmentation；没有补入分解、条件随机输入替换、学习单删对随机单删。',
'模拟ID训练20k/测试2k，OOD各2k；五随机种子模拟，三种子ETH/UCY；Table6选三种子best而其他图均值需区分；未报告车日封存（附录A/B/C）。',
'§3.2和附录C揭示单个非因果标签不保证联合移除无效，间接因果关系容易被漏标；AutoBots对间接效应低估。与C5解释风险直接相关，但没有 H/L 或收益日排序。',
'we remove only one agent at a time.','Appendix C，PDF p.16',
[['部分重叠','§3.3 逐个单删和AutoBots，度量是重模拟因果效应而非固定真值收益上限。'],['相邻','§5评估训练正则化后的预测性能，无输入策略oracle兑现。'],['相邻','§3.3 仅删除，无补入及条件随机超额。'],['相邻','§5.2随机删除非因果agent是训练增强，不是部署学习单删。'],['高度重叠','§3.2/附录C指出个体标签、联合移除、间接效应影响敏感性解释；无日级H/L。'],['相邻','附录A/B多seed与holdout，非封存车日纪律。']])
card('2107.14202','Human Counterfactual','Human Trajectory Prediction via Counterfactual Analysis',['Guangyi Chen','Junlong Li','Jiwen Lu','Jie Zhou'],'2021','arXiv 预印本；ICCV来源需出版方页核验','https://arxiv.org/abs/2107.14202','1–11，含 Appendix A/B 全部内容',
'行人ETH/UCY，附录SDD；STGAT、Social-STGCNN、PECNet；8步历史/12步未来（§4/附录B）。',
'无固定agent预算；改变预测模型训练目标，原/反事实两次推理共享权重；非冻结模型仅换输入（§3.3–3.5）。',
'用零/均值/随机向量替换历史轨迹特征或图节点输入，同时固定interaction adjacency，最终输出是factual减counterfactual；非删除指定邻居或外部agent换入（§3.3/3.5）。',
'§4.1 从20个生成输出按GT取最近，仅是min-of-20评估，未比较输入选择oracle或部署收益。',
'替换规则训练与推理固定，random训练U[-.1,.1]而测试用期望零；没有选择具体输入agent策略。',
'Table2 zero/mean/random counterfactual特征；不是对同一被删对象o的同场景随机补入，也未报告F/F_excess。',
'ETH/UCY留一场景、SDD标准train/test；计时重复3次不是精度不确定性。无预登记、封存确认或依赖聚类（§4.1/4.2）。',
'预测任务中反事实替换与差分已做，但差分在输出/特征层，并非CL112的损失收益分解。STGAT复现 .47/.93→.40/.77；全模型重训，不能当frozen输入替换收益。',
'we replace the history trajectory features in the system with the imagined trajectory or its embedding.','§3.3，PDF p.4',
[['部分重叠','§3.3/3.5轨迹输入反事实替换，非agent身份单换穷举H。'],['相邻','§4.1 min-of-20输出指标不是部署选择兑现上限。'],['相邻','§3.3差分是两次预测输出，不是删除后补入的损失差。'],['相邻','§3.5不学习选择删哪个邻居。'],['部分重叠','§1/3分析环境偏差及社交依赖，不是日级H/L。'],['相邻','§4/附录B有留出场景，无指定封存车日纪律。']])
by={x['id']:x for x in C}
for x in new:by[x['id']]=x
(R/'reviewed_cards.json').write_text(json.dumps(list(by.values()),ensure_ascii=False,indent=2),encoding='utf8')
(R/'r3_completed_cards.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf8')
print('total completed',len(by))
