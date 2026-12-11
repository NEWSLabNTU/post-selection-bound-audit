import json
from r4_cards import add,cards,R
p=R/'r3_classification.json'; rows=json.loads(p.read_text(encoding='utf8'))
x=next(x for x in rows if x['original_index']==37)
x.update(grade='A',priority='P2',reclassification_reason='B摘要与§6.3/附录D显示WOMD直接删除输入agent，且有随机删除训练增强对照，按用户规则升回A。')
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
add(37,'Gaurav Ghosal;Amrith Setlur;Daniel S. Brown;Anca D. Dragan;Aditi Raghunathan','arXiv v1 PDF1–25，正文、参考文献与附录A–E全读',
'WOMD AV轨迹预测MultiPath++；另有线性模拟、Waterbirds及控制任务。WOMD采用CausalAgents人工无关agent标签。',
'无固定K；MultiPath++约21M参数在100训练shards重训120epochs；ENP先学习非伪相关标签，再用标签指导增强，非固定预测器的推理输入优化。',
'训练时随机删除被标无关的agents；测试统一移除人工标注无关agents，置零数据和valid字段。无截断外单换。',
'理论部分有Bayes最优比较，WOMD人类标签不是逐动作GT ADE oracle，没有穷举H。',
'轻量MultiPath++预测标签准确率84.9%；附录D.3说明WOMD不采用测试时ENP增强，因为测试输入已经人工删去无关agent；不能称其为部署选择器兑现。',
'Table2比较普通训练、随机删除所有类型agent的增强、人工标注增强、ENP增强；minADE分别.817/.815/.801/.774。无单次删除净收益、同o补入或F_excess。',
'标注数据20%训练、80%测试；线性模拟五次run，未报告车日封存、预登记及相依校正。',
'直接处理预测输入agent删除并有随机删除基线，必须列A；主要结论是上下文相关的增强标签改善重训鲁棒性，不是冻结模型输入最优收益。',
'we randomly delete all spurious agents with 10% probability','附录D.3，PDF p.24',
'部分重叠/相邻/相邻/部分重叠/部分重叠/相邻',[
'§6.3/附录D直接删除输入agent，但重训且无固定K单换H。','§5理论最优及§6.3人类标签不等于同动作输入oracle兑现。','附录D没有条件补入或随机补入差。','Table2有学习相关性指导删除与随机删除增强，非推理单删净收益。','§3/6讨论上下文依赖及删无关对象的鲁棒性，无日级H/L。','附录D划分标注数据，无封存车日协议。'])
p=R/'reviewed_cards.json';d={x['id']:x for x in json.loads(p.read_text(encoding='utf8'))};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8'); print(len(d))
