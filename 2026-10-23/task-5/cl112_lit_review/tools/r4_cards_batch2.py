import json
from r4_cards import add,cards,R

add(34,'Katrin Renz;Kashyap Chitta;Otniel-Bogdan Mercea;A. Sophia Koepke;Zeynep Akata;Andreas Geiger','正文12页及作者公开补充11页全读',
'CARLA模仿规划，PlanT对象Transformer与PlanCNN；Longest6闭环DS/RC/IS/车辆碰撞，228k样本起、最多95小时数据。',
'30m内车辆、两段路线token；联合辅助未来属性训练。相关性评估保持已训模型和执行专家固定，但不是CL112冻结预测ADE实验。',
'§4.3 PlanT注意力选最高对象；PlanCNN逐对象遮蔽后量输出相对原输出L1。仅把选中一个车辆交给规则专家执行，其余车辆隐藏；不是同一预测器的一次删除/替换。',
'RFDS为受限专家DS/全信息专家DS，不是未来真值最优选择；PlanCNN穷举遮蔽衡量输出敏感性而非GT收益H。',
'历史/当前对象注意力部署；PlanT选一对象RFDS96.82±2.12%，CNN82.83±6.79%，距离29.13±0.54%；无最优动作兑现率。',
'注意力、遮蔽敏感性、最近距离比较；无随机单删/随机补入，亦无同o的F分解。',
'正文三次评估均值SD；补充§3.4三训练种子各三评估；补充§2.1规则参数在Longest6子集调优，非封存确认。',
'选择与移除可做规划相关性诊断已有明确先例；关键差别是输出变化、规则专家信息限制与预测真值收益三种量不能互换。',
'we restrict the observation of the expert to a single vehicle.','正文§4.3',
'部分重叠/部分重叠/相邻/部分重叠/部分重叠/相邻',[
'§4.3逐对象移除但不是预测真值最优单动作H。','§4.3可部署选择对全信息专家，不是同动作oracle。','§4.3无条件插入或随机补入期望。','§4.3学注意力选择对象，非学习单删净收益。','§4.3输出敏感性与执行效用不同于日级H/L。','补充§2.1/3.4有调参和种子方差，无封存车日。'])
add(39,'Manuel Muñoz Sánchez;Emilia Silvas;Jos Elfring;René van de Molengraft','PDF 1–6全读，无附录',
'WOMD轨迹预测，CV/LSTM/MotionCNN/MultiPath++，1s→8s；原验证集三分之一作测试，54903车辆、6958行人、1784骑行者。',
'先原始训练模型固定测试扰动，后用混合扰动数据重训；无固定agent K。',
'去全部地图、去历史只留最新状态、目标朝向90度错误影响场景坐标；不是删整个agent身份或外部单换。',
'无最优输入动作oracle；minADE为多轨迹输出指标。',
'无部署选择策略；检验输入降质与重训鲁棒性。',
'原始/扰动/重训模型对照，没有随机agent选择或删除补入分解。',
'§3/4标准独立测试，逐轨迹误差差分布、中位数及四分位；无预登记、车日相依或封存。',
'扰动不总导致误差上升，MultiPath++对朝向错误尤其脆弱；重训改善特定扰动不能代表普适鲁棒性。保留既有A级，新增标准下不以agent操作纳入。',
'there are a significant number of cases for which the perturbed data leads to better predictions.','§4.3，p.6',
'相邻/相邻/相邻/相邻/部分重叠/相邻',[
'§3扰动地图/历史/朝向，非固定K输入身份单换。','§4无oracle和部署选择对齐。','§3无删除与条件补入分解。','§4重训鲁棒模型非学习单删策略。','§4.3误差变化异质性与改善先例，但没有日级H/L。','§3测试划分，非封存车日。'])
add(45,'Yang Zhou;Hao Shao;Letian Wang;Steven L. Waslander;Hongsheng Li;Yu Liu','PDF 1–21，含附录A–G全读；图中乱码文字以图注及表格核对',
'Argoverse1/2多模态预测，HiVT、ProphNet、mmTransformer、DenseTNT、QCNet骨干；2→3s或5→6s，6输出模式。',
'新训练refinement模块与quality评分；上下文半径随速度及迭代变化，2–10m，不固定agent K；文本未清楚声明所有骨干参数冻结，不补推。',
'按轨迹锚点检索局部agent/地图，并迭代修正输出；不是只改一次输入。',
'§3.3质量监督以同轨迹各迭代GT误差的最大最小归一化；不是穷举输入动作H，训练用未来真值。',
'质量网络只用部署时特征判断是否refine/停止，阈值0.5；Algorithm1质量下降时返回当前结果，不声称回滚至最优。',
'固定/自适应迭代、半径、锚点和坐标编码消融；无随机agent/单删no-op/条件补入基线。',
'官方训练验证测试；32epoch训练，延迟均值SD不同于模型种子CI；无预登记、封存车日相依。',
'事后质量监督到部署停止已有；附录F指出非每条轨迹都受益。它改变预测架构和多轮输出，不能直接当作CL112单动作兑现率。',
'not every trajectory benefits from refinement','附录F，p.14；Fig.11 p.16',
'部分重叠/部分重叠/相邻/相邻/部分重叠/相邻',[
'§3.2局部上下文检索，非固定K单换H。','§3.3事后质量标签训练部署停止，无同输入动作oracle兑现。','§3无删除补入分解或精确随机期望。','§4消融非学习单删竞争策略。','附录F非每轨迹受益，但无日级H/L。','§4/附录A标准验证调参，无封存车日。'])

if __name__=='__main__':
 p=R/'reviewed_cards.json';old=json.loads(p.read_text(encoding='utf8'));d={x['id']:x for x in old};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8');print(len(d))
