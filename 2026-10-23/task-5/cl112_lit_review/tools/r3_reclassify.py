# -*- coding: utf-8 -*-
"""Apply the user's narrowed A scope without changing completed reading records."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; raw=R/'raw'
m=json.loads((raw/('pre_r3_a_reading_manifest.json' if (raw/'pre_r3_a_reading_manifest.json').exists() else 'a_reading_manifest.json')).read_text(encoding='utf8'))
c=json.loads((raw/'reviewed_cards.json').read_text(encoding='utf8')); done={x['id'] for x in c}
b_reason={
7:'选择动态特征而非输入 agent；按新范围降为 B。',
25:'跨领域 oracle fidelity，C2 宽泛范式不再主张新颖性。',26:'跨领域机会分解与选择上限，非预测输入 agent 选择。',
27:'图像输入选择，非轨迹预测或驾驶输入 agent。',28:'跨领域分区选择推断，非轨迹输入 agent。',29:'上下文规划/选择的跨领域范式，非驾驶输入 agent。',
36:'解释方法的通用删除/插入检验，按用户指定跨领域 B 范围。',37:'通用上下文可靠性分析，非预测输入 agent 选择。',38:'评估纪律/鲁棒性基准；C6 不再主张新颖性。',
42:'§III/IV 为全连接邻居软注意力与时间平滑，无实际 agent 筛除或门控；稀疏图仅列未来工作。',
43:'摘要及 §III-A/B、IV：全连接社交图，选择和裁剪对象为地图中心线，非输入 agent。',
44:'§3.2 Eq.2–4 的选择限定训练监督目标；未选 agent 仍有边际监督，非输入 agent 筛除。',
49:'筛选观察时间窗而非 agent 身份；按输入 agent 范围降级。',
53:'摘要为行人动作/外观特征及类别/时间稀疏图，非周围输入 agent 选择。',
54:'世界模型反事实诊断，属于用户明定 B 范围。',62:'端到端/VLA 解释诊断，属于用户明定 B 范围。',63:'端到端驾驶反事实诊断，属于用户明定 B 范围。',
65:'摘要、§III/IV：修复输出轨迹假设集合；随机 donor/candidate 对照不等于 oracle 对可部署选择，无输入 agent 操作。',
66:'人体姿态/情感特征，非车辆/行人周边输入 agent 选择。',70:'VLA token 剪枝，用户指定降为 B。',71:'视觉 token 剪枝，非输入 agent。',72:'3D 检测 token 剪枝，用户指定降为 B。',73:'视觉 patch/token 选择，非轨迹输入 agent。',74:'跨领域 token 选择，非轨迹输入 agent。',75:'LLM 历史上下文选择，非轨迹输入 agent。',
76:'协同感知通信者选择，用户指定 B；非轨迹预测输入筛选。',77:'协同感知通信时机/伙伴选择，用户指定 B。',78:'V2V 协同感知选择，用户指定 B。',79:'协同感知空间通信选择，用户指定 B。',80:'协同感知伙伴选择，用户指定 B。',81:'协同感知协作者选择，用户指定 B。'}
overrides={39:'§3.3 在道路使用者预测中裁剪历史观察并扰动目标朝向，保守保留为输入 agent 扰动 A。',45:'§3.1–3.2.1/Fig.1 将附近 agent 与地图纳入 context，并以自适应半径检索，保留输入 agent 裁剪 A。',58:'虽为通用 GNN，摘要明确将自适应邻居选择用于轨迹预测，符合用户要求升回/保留 A。',47:'摘要描述冻结预测器的邻居选择与消融蒸馏，属于直接风险；仅软件禁运记录也保留待核 A。',48:'摘要涉及轨迹预测输入 agent 的机制扰动与诊断，保留直接风险 A；仅禁运记录不冒称全文已读。'}
rows=[]
for i,x in enumerate(m,1):
 x=dict(x);x['original_index']=i
 if x['id'] in done:
  x['grade']='A';x['reclassification_reason']='用户明确要求已读 20 篇保持 A；已完成全文、实验及所提供附录审读。'
 elif i in b_reason:x['grade']='B';x['reclassification_reason']=b_reason[i];x['reading_status']='仅读摘要/范围筛查；实验设定阅读待逐项核实'
 else:x['grade']='A';x['reclassification_reason']=overrides.get(i,'任务与操作属于轨迹预测/驾驶输入 agent 选择或扰动；'+x['reason'])
 rows.append(x)
found=json.loads((raw/'b_foundation_cards.json').read_text(encoding='utf8'))
for x in found:
 x=dict(x);x.update(grade='B',original_index='F7',reclassification_reason='用户指定只追溯 oracle 上限与可部署选择范式；不进入 A，也不计上限。');rows.append(x)
a=[x for x in rows if x['grade']=='A'];b=[x for x in rows if x['grade']=='B']
(raw/'r3_classification.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
(raw/'r3_a_manifest.json').write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8')
s='# A/B 重新分级表\n\n适用 2026-11-08 最新用户裁定：已读 20 篇保留 A；其余仅保留预测/驾驶输入 agent 操作或预测中的 oracle–可部署选择比较。A 上限 50（超过才停止），滚雪球仅对 A。C2 宽泛范式与 C6 纪律不再主张新颖性。\n\n'
s+=f'当前 A {len(a)} 项（全文已读 {len(done)}），B {len(b)} 项（原候选降级 {len(b_reason)}，F7 指定 4）。没有因全文不可得降级。B 分级不等于已读完摘要及实验设定；待核状态在卡片/UNVERIFIED 单列。\n\n|原编号|题目与来源|级别|保留/降级理由|\n|---|---|---|---|\n'
for x in rows:s+=f"|{x['original_index']}|[{x['title']}]({x.get('url','')})|{x['grade']}|{x['reclassification_reason'].replace('|','/')}|\n"
(R/'AB_RECLASSIFICATION.md').write_text(s,encoding='utf8')
(raw/'SCOPE_UPDATE_R3.md').write_text(s.split('|原编号|')[0]+'\n优先顺序：#47/#48 可读版本核验；#41、#35、#59、#60、#56、#32 全文。前一版 81/80 停止点已获用户授权恢复；旧文件保留历史，当前以 R3 为准。\n',encoding='utf8')
print('A',len(a),'B',len(b),'completed',len(done))
