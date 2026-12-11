import json
from r4_cards import add,cards,R

add(69,'Luke Rowe;Martin Ethier;Eli-Henry Dykhne;Krzysztof Czarnecki','arXiv v2 PDF1–22，含附录A–M全读',
'FJMP：INTERACTION1s→3s与Argoverse2 5s→6s，多agent联合预测，LaneGCN变体+关系预测+DAGNN，6联合输出模式。',
'输入保留所有当前可见合格agent；A2A100m、地图20/10m；无固定K输入（K6指输出模式）。两阶段分别训练图预测器和联合解码器。',
'学习三类influencer/reactor/no-interaction边，按最低概率去环；剪未来条件交互图而非删整个输入agent历史，无截断外单换。',
'附录L.1 Table11在同已训模型推理时用未来GT启发式图替代学图，另单列训练/推理都GT图。是特权图诊断，不是全部输入动作误差最优，也不保证上界。',
'图预测部署用历史和地图；Argo2全agent minADE0.812→GT推理0.807；GT训练推理0.789。正文稀疏/稠密GT图另有实验，不能混作相同冻结模型比较。',
'对非因子化、稀疏/稠密图、proposal及teacherforcing；无随机单删/单补入、无F分解。',
'附录G官方留出；INTERACTION最终train+val重训后测试。报告标准联合指标和交互难例指标，无预登记、封存车日或多重校正。',
'这是道路预测里学习选择图与未来真值图的直接对照，进一步坐实C2宽泛范式已有。差别是GT启发式图而非穷举单次输入动作oracle，且输入所有agent仍在。',
'we replace the predicted interaction graphs at inference time with the ground-truth interaction graphs','附录L.1 pp.17–18，Table11',
'部分重叠/部分重叠/相邻/部分重叠/部分重叠/相邻',[
'§3/附录L裁交互图但保留历史输入，无固定K单动作H。','附录L.1同模型学图/GT图已有，GT图不是输入动作最优。','§4无条件删除补入分解。','§3学no-interaction并剪边，非单agent删除净收益。','附录M错误influencer预测会伤reactor，但无日级H/L。','附录G官方测试，非封存车日。'])
add(57,'Conghao Wong;Beihao Xia;Ziqian Zou;Xinge You','PDF 1–21，含附录A–D全读',
'SocialCircle+行人ETH/UCY、SDD及NBA；Transformer/MSN/V2/E-V2，街景8→12步0.4s，NBA5→10步；best-of20。',
'§4.1近50邻居构建角度平均表征；训练改造骨干600epoch；反事实测试固定训练模型。分区数等于历史步数，不等于agent K。',
'§4.3置零社会/物理表征；§4.4额外插入人为线性/曲线邻居、修改场景障碍；不是同场景截断外真实身份替换，新增邻居未配对先删。',
'无动作最优oracle或枚举；best-of20仅输出指标，干预用于解释诊断。',
'角度表征历史可用；没有训练部署输入选择器或oracle兑现。',
'有空社会/物理分支及人工插入，未固定同o估F/F_excess，无均匀随机候选或学单删。',
'ETH/UCY留一，SDD60/20/20视频划分，NBA50k随机样本65/10/25；附录B纠正旧文univ划分不一致；附录D多训练曲线，无车日封存。',
'固定模型人工邻居插入及零干预已有。输出随人工输入变化可证明模型响应，不能仅凭这一点把作者的因果性说法提升为真实人类行为因果识别。',
'placing an extra neighbor agent that does not exist in the scene','§4.4 p.11',
'部分重叠/相邻/部分重叠/相邻/部分重叠/相邻',[
'§4.4固定模型人工插入，无单次删除替换最优H。','§4只有诊断无部署选择收益。','§4.3/4.4零干预及补入先例，无同o均匀随机超额。','§4.3清空社会表征非学习单删。','§4.4响应依方向距离速度异质，无日级H/L。','附录B划分纠正及D多次训练，不是封存车日。'])

if __name__=='__main__':
 p=R/'reviewed_cards.json';d={x['id']:x for x in json.loads(p.read_text(encoding='utf8'))};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8');print(len(d))
