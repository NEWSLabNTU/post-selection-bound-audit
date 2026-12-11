import json
from r4_cards import add,cards,R
add(61,'Sandra Carrasco Limeros;Sylwia Majchrowska;Joakim Johnander;Christoffer Petersson;David Fernández Llorca','arXiv2212.03806v1 PDF1–16全读；正式TRC版本未逐版核差异',
'XHGP，nuScenes标准预测挑战2s→6s，10输出模式；异质agent/车道图、图遍历和GRU。',
'前80m后20m侧50m；动态边20m、agent-lane10m；无固定输入K。先训练模型再固定做解释。',
'GNNExplainer逐样本优化边/特征mask；§VI-C人工添加车辆、改自行车轨迹、移除前车；另对邻居随机历史帧遮蔽。',
'解释优化目标保持原模型最高概率预测，非未来GT误差最优；无穷举输入动作H。',
'注意力来自历史，实例解释优化不是学习部署的输入收益选择器；没有oracle兑现。',
'TableIII随机遮蔽的是agent历史帧，不是随机挑完整agent删除；有手工增删，未同o条件F或截断外均匀超额。',
'标准留出验证、解释fidelity/sparsity与定性反事实；无预登记、封存车日、相依或多重比较校正。',
'固定模型输入增删诊断已有；§V的fidelity定义不能直接解释为ADE收益。全部agent遮蔽minADE10 .94→.99，移除地图→2.11，区别于单动作H。',
'we mask random frames of the agents that interact with the focal agent.','§VI-C p.12',
'部分重叠/相邻/部分重叠/相邻/部分重叠/相邻',[
'§VI-C固定模型人工增删但无K/穷举H。','§V解释mask保持原预测，不是oracle部署收益。','§VI-C增删已有，缺条件空槽F与随机超额。','§V实例优化解释不等于学习单删竞争策略。','§VI-C扰动敏感性已有，非日级H/L。','§VI标准数据划分，无封存车日。'])
add(46,'Tianyu Qiu;Eric Ouano;Fernando Palafox;Christian Ellis;David Fridovich-Keil','arXiv2505.00213v3 PDF1–20，含附录A–C；2026会议版OpenReview被验证页阻挡',
'PSN Game新版题名A Player Selection Network for Scalable Game-Theoretic Prediction and Planning；4/10/20agent仿真及CITR行人，1s历史、5s滚动预测/规划。',
'PSN可阈值.5选可变数量或rank固定1/2邻居；20agent先近邻截至10再PSN；学习mask并通过固定可微博弈求解器训练，非冻结AutoBot。',
'连续mask训练时重权共享代价，推理阈值化剔除玩家及其状态、动力学和目标；不补入截断外agent。',
'已知真值目标和GIN推断目标两组，不是按GT ADE穷举最优子集；All全玩家博弈也不是oracle上界。',
'PSN仅用历史位置/状态，GIN估目标；§3.5预测评估只对ego用选择，非ego仍解完整博弈，不能将选择人数当整场景加速倍数。',
'对距离/kNN/梯度/Hessian/代价演化/BF/CBF/全玩家；无随机删或F分解。',
'模拟训练迁移CITR无微调；表报告bootstrap均值与最大SE，但无车日封存预登记；附录ADE公式写求和而未除步数，度量定义有报告不一致风险。',
'已提供历史驱动学习agent剔除与固定人数启发式对照；不提供同动作集穷举上限或上限兑现。',
'For the non-ego agents, we use actions obtained from the full game.','§3.5 p.7',
'部分重叠/部分重叠/相邻/部分重叠/相邻/相邻',[
'§3.2/4筛博弈agent，非固定预测器单删换H。','§4比较真值/推断目标，不是最优输入与部署对齐。','§4无删除补入分解。','§3.3学习多agent剔除，缺随机单删净优势。','§4无日级H/L。','Tables2–5 bootstrap而非车日封存。'])
cards[-1].update(title='A Player Selection Network for Scalable Game-Theoretic Prediction and Planning (PSN Game)',url='https://arxiv.org/abs/2505.00213',year='2025首版；2026 v3',venue='arXiv预印本v3；DOI10.65109/nzap5192对应会议记录，未取得该版全文')
add(50,'Abhishek Silwal;Anku Jaiswal','出版PDF1–25全读，无附录',
'nuScenes子集ego预测3s→6s，五种LSTM编码解码架构比较，车道6条各20点。',
'硬筛K=5（距离/TTC），MLP物理门控，整模型联合训练；测试固定模型做全邻居置零/噪声。',
'top5及软门控、全邻居表征置零、ego位置高斯噪声；无截断外替换。',
'无真值最优输入、穷举或H。',
'历史距离、相对速度、朝向进入MLP，直接部署；五模型重训结果不能当同冻结模型选谁的净效果。',
'ego-only、attention、topK、gate、topK+gate重训；固定模型zero-neighbor/zero-lane及高斯噪声；无随机单删/单补入。',
'子集规模与具体划分未清楚报告；早停15，标准化称whole dataset（隔离范围不明）；无封存车日或统计推断。',
'§3.5/4.4全邻居去除后评价预测损失，部分支持输入敏感性先例；全部架构比较不能归因于冻结模型选择收益。',
'All of the neighbor representations were replaced by zero tensors','§3.5(b) p.9',
'部分重叠/相邻/相邻/部分重叠/部分重叠/相邻',[
'§3.3 K5及全邻居置零，缺单删换枚举H。','§4.1重训架构比较无oracle兑现。','§3.5全空而非同o补入。','§3.4门控学习已有，非随机单删对照。','§4.4误差退化和敏感性已有，无H/L。','§3.4数据隔离报告有限，无车日封存。'])
add(52,'Wei Xu;Ruochen Li;Xiaodong Du;Bingjie Li;Lei Xing','出版PDF1–15全读，无另附录',
'PowFormer：车辆Argoverse2s→3s、TrajNet++及ETH/UCY行人；AutoBot式时空Transformer和learnable proposal多模态。',
'无固定输入K：符号K有特征维/输出模式等多义；端到端重训。',
'Softmax分母加1，等效零值虚拟对象吸收注意力；全邻居可获极低权重；没有实际删/替换身份或枚举。',
'best-of输出指标不是输入oracle；无事后动作最优。',
'历史输入注意力可部署，未在同冻结模型比较策略与上限。',
'移除OWA/proposal后重训的架构消融，没有输入单删随机或条件F。',
'标准数据训练验证/网格调参，未报告车日封存、相依或预登记。',
'软忽略无关agent先例，和Soft Attention门控相邻。表1 AutoBots与PowFormer minFDE都1.10，正文称提升19%；MR .10也未优于HiVT .09，不能复述作者的这两项优势。',
'This allows the entire model to be trained in an end-to-end manner.','Introduction p.1',
'部分重叠/相邻/相邻/部分重叠/相邻/相邻',[
'Approach pp4–6软抑制输入交互，非单动作H。','Experiments无oracle部署比较。','Ablation p12无输入删除补入分解。','OWA pp4–5学习近零权重，非单删竞争。','Experiments只有注意力图及指标，无H/L诊断。','Experiments p7–12未报告封存车日。'])

if __name__=='__main__':
 p=R/'reviewed_cards.json';d={x['id']:x for x in json.loads(p.read_text(encoding='utf8'))};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8');print(len(d))
