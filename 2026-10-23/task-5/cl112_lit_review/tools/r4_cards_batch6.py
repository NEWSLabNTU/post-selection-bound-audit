import json
from r4_cards import add,cards,R
add(51,'Wan Yu;Fuyun Liu;Huiqi Liu;Ming Chen;Liangliang Zhao','MDPI官方PDF1–26，含附录A.1–A.2全读',
'PLMT-Net Argoverse1车辆2s→3s；局部时空编码/全局交互/6模态Laplacian解码。',
'K=ceil(.8候选数)，不是固定agent数；本地交互按距离/速度/方向筛，global仍聚合所有agent编码；端到端训练64epochs。',
'物理评分top80%局部邻居、物理先验attention、门控混合自身和邻居；非原生K中单删换。',
'无输入oracle；best-of6是真值辅助输出指标，不能当选择谁的上限。',
'只用历史物理量a=1,b=1,c=.1部署；无同模型oracle兑现。',
'比较70/80/90%与阈值.1；去物理筛选改50m半径；无随机输入选择、单删/补入分解。',
'官方训练/验证/测试划分，80%由比较结果选择；无封存车日、预登记或依赖统计。',
'已有历史物理先验的top-K邻居筛选，但预算按比例变化，全局路径仍可传其他agent，不能视为冻结模型输入整个agent删除。',
'The top K agents ranked by Aij are retained','§3.3.1 p.7',
'部分重叠/相邻/相邻/部分重叠/相邻/相邻',[
'§3.3/3.4局部筛邻居并有全局路径，无固定K单动作H。','§4无oracle/selector兑现。','§4.2无条件F。','§3.3门控/筛选存在，非随机单删竞争。','§5.2明确噪声鲁棒性留未来，无H/L。','§4官方划分而非封存车日。'])
add(68,'Rajesh Kannan Megalingam;Naveen Prasaad Selvarajan;Pritty Vijay','MDPI官方PDF1–38全读，无另附录',
'Argoverse1车辆2s→3s；TCN-MHSA、LaneGAT、FusionNet、6模态；Jetson部署。',
'空间阈值邻域；§4.5部署自适应actor/lane裁剪未详述规则/固定K；训练后固定模型做解释。',
'§4.7.2每个邻居单独特征置零，保留ego及其他邻居；§4.7.3把邻车向外移2/5/10/20m；不是真实候选身份替换。',
'测干预前后输出平均欧氏变化，不是相对未来GT的误差改善；无输入oracle/枚举H。',
'attention和部署裁剪不使用未来；无学习收益选择器/上限兑现。',
'单删诊断已有，未随机删除竞争或同o插入F；噪声扰动不是随机agent选择。',
'100验证场景逐邻居置零，场景内平均再跨场景统计均值.25m SD.37 max2.89；无车日封存、预登记或相依校正。',
'单个输入agent置零后固定模型响应的明确先例。响应大小不是GT收益；梯度Z=1.89不能直接作为统计显著性证据。',
'while keeping the feature representation of the ego vehicle and all the other neighboring vehicles the same.','§4.7.2 p.22',
'部分重叠/相邻/相邻/相邻/部分重叠/相邻',[
'§4.7.2逐邻居置零但优化目标不是GT ADE。','§4无输入oracle兑现。','§4.7.3几何移动不是删后同场景补入。','§4.7.2解释排序不是学习单删策略。','§4.7场景敏感性统计已有，无日级H/L。','§4.7验证100场景，无车日封存。'])
add(82,'Yulong Cao;Chaowei Xiao;Anima Anandkumar;Danfei Xu;Marco Pavone','arXiv2209.08744v1 PDF1–26含附录A–C全读',
'AdvDO nuScenes150验证场景2s→6s；AgentFormer、Trajectron++有/无地图；规则/MPC规划回放。',
'无固定K，固定已训预测器评测；另列对抗重训防御实验。',
'对一个adv agent历史动力学连续扰动，PGD30步并物理约束；非删除或同场景候选替换。',
'白盒攻击使用模型参数、所有历史和未来真值，最大化预测误差；数值优化非全局穷举最坏L，也无有益动作H。',
'攻击不是只用历史的部署收益选择器；跨模型转移只减少模型知识，不可写成无未来信息策略。',
'search/search*及固定起点/终点攻击比较；没有随机agent单删/补入基线；附录随机方向是数据增强。',
'150官方验证场景；human study5驾驶者50轨迹；无预登记或封存车日；附录VR分式方向与正文文字不一致，按正文定义说明。',
'明确把单agent输入扰动分为自身motion及他人interaction影响，并检验预测变化对规划的危害；不等于CL112单删换同动作空间L/H关系。',
'the adversary has access to both model parameters, history trajectories and future trajectories of all agents','§3 p.5',
'部分重叠/相邻/相邻/相邻/部分重叠/相邻',[
'§3/4固定预测器输入agent扰动，但连续攻击非离散单删换。','§3攻击读未来，非历史部署上限兑现。','§4无删/补分解。','§5无学习单删竞争。','§5及附录C敏感性/最坏攻击已有，未日级H/L。','§5官方验证无封存车日。'])
if __name__=='__main__':
 p=R/'reviewed_cards.json';d={x['id']:x for x in json.loads(p.read_text(encoding='utf8'))};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8');print(len(d))
