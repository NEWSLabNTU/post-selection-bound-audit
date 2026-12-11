# -*- coding: utf-8 -*-
"""Persist full-reading cards; facts transcribed from locally acquired public papers."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'r3_classification.json').read_text(encoding='utf8'))
cards=[]
def add(index,authors,pages,task,budget,actions,oracle,policy,controls,stats,finding,quote,qref,grades,reasons):
    x=next(x for x in rows if x['original_index']==index)
    c={k:x[k] for k in ['id','title','year','url','venue']}
    c.update(short='#'+str(index),authors=authors.split(';'),pages=pages,task=task,budget=budget,actions=actions,oracle=oracle,policy=policy,controls=controls,stats=stats,finding=finding,quote=quote,qref=qref,relations=list(zip(grades.split('/'),reasons)))
    cards.append(c)

add(1,'Khaled S. Refaat;Kai Ding;Natalia Ponomareva;Stéphane Ross','PDF 1–8，全篇，无独立附录',
'真实驾驶日志回放的规划相关性排序；CNN+GBDT，约5400万训练、1100万测试planning iterations（不同驾驶日志）；非nuPlan预测ADE评估。',
'§IV/V按排名分配昂贵处理，展示K=1/3/5/10/20/30/40；低优先对象仍用廉价模型处理，不等于彻底从场景删除。排序器独立学习，未定义冻结预测器单动作分析。',
'§III实验标签来自规划器活跃约束改变轨迹的幅度，分三级；另提出黑盒f({ai})与f(空集)差异的逐对象插入定义，但明确留作未来研究。无截断外单换、压紧或尾槽约束。',
'§V用真值相关性排序的IDCG归一化DCG，属于排序理想基准；不是按未来真值误差穷举输入动作所得H。',
'§IV用历史、当前属性及上一周期预测和规划（不是未来真值）实时排名；§V在不同日志测试集NDCG@1=.9291，对启发式.4743；没有ADE oracle兑现率。',
'提出空场景插入影响，未实验比较条件删除/补入F；无随机单删/同场景均匀补入基线。',
'§V不同日志训练/测试，按planning iteration平均；未报告预登记、封存确认、车日聚类或多重比较处理。',
'预算化agent排序、自动离线标签和可部署排序已有早期先例；空场景插入影响定义早于#35，但此文没有该定义的实证。',
'Other agents are still being processed using more efficient, and potentially less accurate, models.','§I，PDF p.1',
'部分重叠/部分重叠/部分重叠/相邻/相邻/相邻',[
'§III/V优先级和K预算已有，未做固定K单删单换真值上限。','§IV/V离线标签训练历史排序、留出比较理想排序；非同动作ADE兑现。','§III提出空集与单对象插入之差，未做保留K−1的条件补入或随机超额。','§I低优先对象用廉价模型而非学单删，没有随机单删净收益。','§V排名质量而非日级H/L。','§V独立日志测试，未报告封存车日协议。'])
add(3,'Jiachen Li;Fan Yang;Hengbo Ma;Srikanth Malla;Masayoshi Tomizuka;Chiho Choi','PDF 1–17，正文及补充§8–11全读',
'nuScenes车辆/行人联合预测：2s历史→4s，约8k/2k/2k训练/验证/测试，minADE20/minFDE20；另6粒子模拟与Human3.6M骨架。GMP+DDQN硬边选择+LSTM软图注意力生成。',
'§4.3边数无上下限，可全保留或全删除；预测期间滑窗动态选择。§4.6/附录§8固定GMP，但RL选择器与SGA-MG交替优化；整个预测器并非始终冻结。',
'§4.3逐边保持或翻转，最多10个RL步骤；从全连接图剪边，非单个输入agent身份的压紧/尾槽替换，无外部候选。',
'§6.1粒子模拟true+soft知道真实交互图，作为性能上界；nuScenes无真实图，§11.2明确仅粒子实验用它。没有穷举单动作H，min-of-20是输出轨迹指标。',
'§4.3当前历史和节点上下文驱动DDQN；训练奖励用未来真值MSE及改善符号，测试不需真值；nuScenes车辆4s minADE .63(full+soft)→.54(dynamic)，不报告相对输入oracle的兑现率。',
'比较full+soft、ELBO、static/dynamic、无GMP；无随机agent选择、删除补入分解或随机单删对照。',
'§6.1粒子三独立run均值/SD；nuScenes独立训练/验证/测试。附录参数经验设定；未报告预登记、封存车日或相依校正。',
'学习丢弃冗余agent交互及由预测误差监督已有；局部冻结的交替训练不能等同CL112冻结主模型。粒子真实图上界也不能写成真实驾驶单次输入动作oracle。',
'there is no lower/upper bound on the number of selected edges.','§4.3，PDF p.4',
'部分重叠/部分重叠/相邻/部分重叠/部分重叠/相邻',[
'§4.3屏蔽交互边，未固定K且无单换H。','§6.1真实图上界仅粒子模拟，§6.2真实驾驶无输入oracle。','§4多边选择无删除补入F或条件随机期望。','§4.3/6.2学习边删除对照全连接，预测器交替微调且无随机单删。','§6.1全空交互仍可预测均匀运动，未量日级H/L。','§6/11留出和模拟三run，非封存车日纪律。'])

add(5,'Christopher Hazard;Akshay Bhagat;Balarama Raju Buddharaju;Zhongtao Liu;Yunming Shao;Lu Lu;Sammy Omari;Henggang Cui','PDF 1–4，无附录',
'LaneGCN在nuPlan训练，随机2000验证样本，8s预测；ego预测作为规划代理，非真实规划器。',
'§3/4使用预训练交互模块，无新增重要度训练标签；未设固定输入K，测试删除后重跑既有模型。',
'§4.2删除注意力排名第1/2/3对象，另全删邻居；无替换或原生截断外来源。重要度是注意力贡献向量L2范数，不只是softmax标量。',
'Table1分别量预测输出之间L2差和对真值预测误差差；无逐窗口全动作最优H，无no-op最大值。',
'历史特征产生可部署重要度排序；报告重要度与删除影响Pearson/R²，而非以减少预测误差为目标的策略oracle兑现。',
'有单删和全删，未有随机删、插入、同o补入超额。',
'随机验证抽样，Table1相关性分析；未报告按车日处理、预登记、封存或多重比较校正。',
'同数据域nuPlan已有单agent移除与真值误差差关联；第1对象注意力与输出变化Pearson .477、与真值误差变化.228，二者不可混同。无固定K单换上限。',
'remove each of them, and measure how the predicted ego trajectory will change.','§4.2，PDF p.2',
'部分重叠/部分重叠/相邻/部分重叠/部分重叠/相邻',[
'§4.2真实nuPlan既有模型单删，但无全动作最优H或固定K单换。','§3/4历史排序对删除效应关联，不是同动作oracle兑现。','§4.2无插入或随机条件基线。','§4.2按注意力选择删除但非学增益且无随机净收益。','Table1已区分输出敏感性与真值误差变化，未做日级H/L。','§4.1随机验证2000样本，非封存车日。'])
add(9,'Mengmeng Liu;Hao Cheng;Michael Ying Yang','PDF 1–12，含附录A/B',
'PnS接GATraj（ETH/UCY留一场景3.2→4.8s）和LAformer（nuScenes2→6s）；min-of20或5/10输出。',
'§3.3/4.1选top-2前驱编码辅助解码；Fig1明确所有邻居仍参与交互；§3.4联合训练骨干，不冻结。',
'从并发同场景历史邻居选择前驱，替代地图引导模块；附录20m、±90度筛选可回退空前驱；不是删除原生输入或截断外单换。',
'§3.5用目标未来位置与候选历史L2最近做前驱监督标签，非穷举输入动作预测误差oracle；输出best-mode训练/评估也不同于H。',
'部署用历史交叉注意力给前驱概率；nuScenes无地图minADE10 1.32→1.19，已有地图.93→.93；无上限兑现率。',
'对无前驱模块、1/2/3前驱、L1/L2标签、阈值消融；无随机选择、删除/补入分解。',
'§4训练/验证/测试与留一场景；验证超参，无预登记、封存车日、多重校正或依赖处理。',
'同场景历史引导和可学习top-K已有；它增加选择分支、保留全部交互邻居，不能当作固定K输入筛选的同设定先例。',
'all the neighboring agents are still considered for interaction modeling in both methods.','Fig.1，PDF p.1',
'部分重叠/部分重叠/相邻/相邻/相邻/相邻',[
'§3.3选前驱但Fig1保留所有交互，非固定K单动作H。','§3.5真值前驱训练历史选择，无oracle兑现。','附录B可空前驱，无同o补入分解。','§4.3前驱数量消融非学删除净收益。','§4.5候选缺失局限非日级H/L。','§4.1标准留出，无封存车日。'])
add(14,'Pei Liu;Haipeng Liu;Xingyu Liu;Yiqun Li;Junlan Chen;Yangfan He;Jun Ma','PDF 1–7，实读v2（2025-03），无附录',
'DMTP条件扩散+场景编码+GRU/KAN解码，WOMD576012个9s序列，1s→8s，联合minSADE/minSFDE/sMR/mAP。',
'未限定固定agent K；训练完整预测器，在测试集作事后特征归因，无独立部署筛选器。',
'§III-E用静止不交互agent替代目标历史基线，邻居/交通灯/地图用缺失基线，近似Shapley；未给具体子集采样数。模块消融另见IV-E/F。',
'§III-D/E未来真值参与误差归因，近似Shapley不是全部单删单换max收益；未穷举H。',
'无由归因训练历史选择器或oracle兑现；报告特征组全局及场景重要度。',
'特征存在/缺失归因，不分固定同o删除与补入，无均匀随机agent对照。',
'§IV训练/验证/测试，未报告预登记、封存、车日聚类、多重校正；Shapley近似细节不足，不补猜。',
'在真实驾驶联合预测中做真值辅助事后归因；全局按场景内最大再跨场景平均，不是day权重H。不能将作者关于解释性证明鲁棒性的论断当作已建立因果结论。',
'we modify the Shapley Value method by using a static, non-interacting agent as the baseline.','§III-E，PDF p.4',
'部分重叠/相邻/部分重叠/相邻/部分重叠/相邻',[
'§III-E/IV-D输入缺失的真值辅助归因，无单动作最优H。','§IV-D事后解释，无可部署选择与oracle对齐。','§III-E有缺失基线贡献，无固定o的F_excess。','§IV-E模块消融非学删agent竞争策略。','§IV-D已分析场景重要度差异，不是日级H/L。','§IV未报告封存车日协议。'])
add(23,'Kang Ding;Hongsong Wang;Jie Gui;Lei He','PDF 1–17正文与参考文献全读；文中所称补充材料未包含，获取状态另列UNVERIFIED',
'GameAD端到端驾驶：SparseDrive类查询骨干；nuScenes700/150场景训练/验证，Bench2Drive base1000片段与220路线；开放环规划L2/碰撞/PRE和闭环分数。',
'§3.2检测top-K/地图top-K′，§3.3各ego模式取risk top-M；正文未给这些具体值。§4.2先感知再端到端训练，非冻结预测器。',
'§3.3对计划与预测agent模式/时刻的最坏碰撞风险选top-M，稀疏交互mask加risk logits；非单次输入删除替换或同场景截断外换入。',
'max是对预测行为模式/时间的风险max，不是未来真值下动作误差oracle；PRE评估用GT障碍盒，不是可部署输入信号。',
'推理按感知和预测计算风险；验证比较基线与模块消融，无oracle兑现率。',
'§4.4模块消融，未报告随机agent选择、单删no-op或删除插入分解。',
'验证集调riskβ/历史帧数，闭环标准220路线；正文无预登记、封存车日、聚类或多重校正。补充未知。',
'风险优先top-M规划交互已有；其minimax风险不能混作CL112真值收益上限，端到端重训也不同于冻结后替换。',
'only the M agents with the highest risk values are retained.','§3.3，PDF p.8',
'部分重叠/部分重叠/相邻/部分重叠/相邻/相邻',[
'§3.3风险稀疏agent交互，无固定K单动作H。','§4部署风险筛选有留出比较，无同动作oracle。','§3.3多对象mask，无条件补入F。','§3.3/4.4筛选及模块消融，无随机单删。','§4.1最坏预测碰撞风险/PRE不同于H与L。','§4验证超参非封存车日；补充未得。'])

if __name__=='__main__':
    p=R/'reviewed_cards.json';old=json.loads(p.read_text(encoding='utf8'));new={c['id']:c for c in old}
    new.update({c['id']:c for c in cards});p.write_text(json.dumps(list(new.values()),ensure_ascii=False,indent=2),encoding='utf8')
    (R/'r4_completed_cards.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2),encoding='utf8')
    print('Full-read cards:',len(new),'R4:',len(cards))
