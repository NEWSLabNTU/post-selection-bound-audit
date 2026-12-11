import json
from r4_cards import add,cards,R

add(40,'Ngan Linh Nguyen;Myungsik Yoo','出版方HTML全文§1–5、参考文献及图表说明全读；PDF被拒',
'PerG/HiVT，Argoverse官方划分，2s→3s，多agent。',
'§3/4整体训练；50m等面积椭圆，无固定K。',
'§3.3依速度朝向裁剪局部agent/地图边；最终仍全agent全局交互。无单换。',
'§4 min-of-6为输出指标，无输入oracle。',
'历史筛边可部署；验证/测试比较HiVT，无oracle兑现率。',
'§4.4模块、半径、编码级数消融；无随机删除/补入。',
'官方留出、验证调参；未报告封存车日。',
'自适应邻域已有；局部裁边与删除整个输入agent不同。',
'we discard the edges that lie outside the elliptical area.','§3.3.1',
'部分重叠/相邻/相邻/相邻/相邻/相邻',[
'§3.3局部裁边，非冻结K单换上限。','§4无oracle兑现。','§4无条件补入。','§4无学单删/随机删。','§4无日级H/L。','§4官方划分非封存车日。'])
cards[-1]['venue']='IET Intelligent Transport Systems 18(7),1196–1209（出版方HTML）'
add(58,'Avishkar Saha;Oscar Mendez;Chris Russell;Richard Bowden','正文10页+CVF补充6页全读',
'DGG通用图模块，但§4.2实际做ETH/UCY、SDD、SportVU轨迹预测；Social-STGCNN及DAGNet骨干。',
'§3端到端联合训练图和骨干；每节点连续度数学习后硬化，K可变，不冻结。',
'边排名Gumbel采样、度数高斯重参数、可微top-k，前向离散mask；不是原生输入身份单删/外部单换。',
'节点分类可用真实类别指导图；补充B明确轨迹任务禁用该辅助loss，仅未来轨迹损失，无真实最优图oracle。',
'历史特征选择图；补充A.3推理关闭随机噪声，端到端预测误差比较，不报告oracle兑现。',
'全图、固定度DGM与自适应DGG；随机边扰动只在节点分类鲁棒性，不是轨迹随机单删对照。',
'按骨干公开训练/测试协议；补充详述分类划分，未报告轨迹车日相依、预登记或封存。',
'一般GNN论文确有轨迹预测输入邻居选择实验，必须保留A；ETH/UCY平均ADE/FDE相对骨干改善12.6%/23%，不能写成冻结模型输入上限。',
'the training signal is entirely from the downstream task.','补充B.1 p.2',
'部分重叠/相邻/相邻/部分重叠/相邻/相邻',[
'§3/4.2选择轨迹交互邻域，但无固定K冻结单换H。','补充B无轨迹oracle对齐。','§3无删除补入F。','§4.2学习删边对照全图，非单删且无随机轨迹对照。','补充A.6随机噪声属分类，不是轨迹H/L。','补充B沿用骨干协议，无封存车日。'])
cards[-1]['venue']='ICCV 2023（CVF官方出版页/补充）'
add(64,'Seungjin Kim;Reza Jafarpourmarzouni;Christopher Neff;Hamed Tabkhi;Vinit Amrutlal Katariya','PDF 1–15含附录A–C全读',
'EdgeVTP车辆联合预测，NGSIM与CHD高/平视，5Hz 3s→5s，GIN+小Transformer+Bezier一次解码。',
'§3.2半径后取最近K；选定K16，扫8/12/16、半径20/30/40。§4完整训练80epoch，非冻结。',
'半径门控/截断交互边；训练超K时均匀随机抽K，推理始终最近K；无截断外单换。',
'无输入oracle；NGSIM扫参数后选三运行点不是逐窗口事后最优。',
'当前位置可部署选邻居；报告预测与端到端延迟，未与oracle对齐。',
'附录A/B预算半径与模块消融；随机抽K是训练正则，没有部署随机选择效果对照；无F分解/学单删。',
'§4沿用标准划分，NGSIM选运行点再用于CHD；延迟重复平均，不是车日统计。无预登记封存。',
'硬邻居预算及随机训练采样已有；论文将远邻噪声作性能下降解释，未建立固定模型的最坏损失与改善上限联系。',
'inference always uses the deterministic K-nearest selection.','§3.2 p.4',
'部分重叠/相邻/相邻/相邻/部分重叠/相邻',[
'§3.2固定邻居预算但重训且无单动作H。','§5调参运行点不是同窗口oracle。','§3.2无条件插入增量。','附录A预算消融非学习单删竞争策略。','附录A远邻噪声性能下降，未做日级H/L。','§4标准划分无封存车日。'])
add(67,'Antonius Bima Murti Wijaya;Paul Henderson;Marwa Mahmoud','PDF v2 1–7全读，无附录',
'MOT Head Tracking21三密集人群场景，Trajectron++、SocialVAE、MART、DSTIGCN；8→12步及25→50步，像素minADE/FDE。',
'§3/4聚类重定义输入并训练预测器，非冻结；群数动态无固定K。',
'同场景方向/距离聚类，LOF十帧更新，以质心替换成员；另随机保留完整个体轨迹基线。非单agent身份交换。',
'GT轨迹输入是干净数据参考，不是输入选择oracle；没有穷举单动作。',
'基于当前/历史几何可部署聚类；固定GT评估数据比较三输入来源，无oracle兑现。',
'§4.5、Tables4–6含随机子采样整轨迹对照；无同o删除补入、无单删no-op。',
'§4.2方法使用不同机器配置，只在各模型内部比；未充分说明独立划分/随机重复，不报告预登记或相依处理。',
'输入群体压缩与随机选择对照已有。注意作者“所有情况都胜随机”与Tables5/6不符：MART场景04随机A50=7.47优于聚类7.96；DSTIGCN03为8.528优于11.584，不照抄概括。',
'deciding at random whether to include each individual’s full trajectory','§4.5 p.6',
'部分重叠/相邻/部分重叠/部分重叠/部分重叠/相邻',[
'§3质心替换多agent，但不是冻结K单换H。','§4.5无输入oracle兑现。','§4.5有随机输入子采样，非同o精确补入超额。','§4.5随机整轨迹保留先例，但无学习单删净收益。','Tables4–6改善退化并存，非日级H/L。','§4不同配置与统计细节不足，无封存车日。'])

if __name__=='__main__':
 p=R/'reviewed_cards.json';d={x['id']:x for x in json.loads(p.read_text(encoding='utf8'))};d.update({x['id']:x for x in cards});p.write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf8');print(len(d))
