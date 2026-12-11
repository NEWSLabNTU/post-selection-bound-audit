import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'r3_classification.json').read_text(encoding='utf8'))
# Abstract and experimental-setting notes; not full-paper assessments.
notes={
7:('摘要、§6及附录B实验设定','医学表格、Spam、MiniBooNE、MNIST/CIFAR；以CMI oracle作贪心动态特征选择的理论参照，学习摊销选择器；不是agent选择。'),
25:('摘要、§3.6及附录A.2设定','LiveCodeBench1055、MATHL5、GPQA198、HumanEval164；固定五个Qwen3.6成员，公共测试验证器属于部分oracle；LLM路由。'),
26:('摘要、实验Tables1–3','8 checkpoints、6模型族；ARC/Hella/GSM/MMLU样本300/300/200/300，区分机会与可实现收益并给选择有效区间；LLM路由。'),
27:('摘要、§4实验设定','远程皮肤影像6数据集、9冻结骨干、10随机种子；随机、oracle、confidence选择与F1比较；不是轨迹agent。'),
28:('摘要、§5.1','TabZilla/TabRepo/TALENT/ASlib MAXSAT及PROTEUS，5种子5折及test-instance cluster；算法/模型选择。'),
29:('摘要、§2','LongBenchV2 503样本，部分transductive含168 SFT样本，152独立test；Qwen2.5-7B LoRA、18k/9k/6k文本预算。'),
36:('摘要、§5','Banglore房价与CERN回归，IG/SHAP及随机排序期望删除插入AUC；通用特征解释。'),
38:('摘要、§IV实验设定','冻结六种E2E/VLA，nuScenes/NAVSIM246场景，移除行人的图像inpaint/LiDAR操作和夜间风格；按用户指定端到端诊断类B。'),
49:('出版方PDF摘要、§4.1与Table8','Argoverse2 24988验证场景，5s→6s、6模态、31邻居；删除时间证据窗口诊断输出位移，非删除整个邻居agent。'),
53:('arXiv2311.15512摘要、§IV-A/B','PIE/JAAD第一视角，.5s→.5/1/1.5s，best20；筛行人的动作/外貌类别与时刻属性，不是选择输入邻居。'),
54:('摘要、§4','nuPlan Val14/Test-hard/random、InterPlan及长尾；世界模型攻击后固定攻击器再训练PlanR1规划器，按用户指定世界模型诊断类B。'),
62:('arXiv2603.00696摘要、§4.1/4.2','highD文本化场景，LC-LLM Llama3/Mistral/Qwen；验证集4s恒速潜在碰撞场景，对车辆类型/速度/位置文本做最小反事实使安全决策翻转；LLM规划诊断B。'),
63:('摘要、§4.1','nuScenes100验证场景，3历史帧→10s闭环，tbsim扩散100步、16rollouts挑最对抗；世界模型场景生成B。'),
66:('摘要、§4.1–4.5','243 YouTube/TED/vlog片段，169/39/35主体划分；33身体关节与情感流，1s→.5/1/2/3s；随机情感是特征而非周边agent。'),
70:('摘要、Experiments/Experimental Settings','Impromptu-VLA/Qwen2.5-VL视觉token；nuScenes6019测试样本，25/50/75%剪枝，L2/碰撞/道路相交指标；用户指定VLA token类B。'),
71:('arXiv2303.05078摘要、§6.1','WOD798/202/150序列，单帧LiDAR SST+CenterPoint，24epochs，动态停止并回收token；3D检测非预测agent。'),
72:('摘要、§4与§5.1','nuScenes检测及nuScenes-R，ViT-B/L、24epochs、保留1/2、1/3、1/10；§4另对固定规划器作对象数量分析，但不满足新A级轨迹预测输入动作条件。'),
73:('摘要、§4.1/4.2','nuScenes/Argoverse2验证集3D检测，StreamPETR ViT-L，8帧历史与64queries；patch尺寸/语义细化，不是输入agent。'),
74:('摘要、§4.1','nuScenes28k/6k及NAVSIM85k/12k；DINOv2-S、世界模型各12epochs，随机/grid/attention/几何token基线；不是邻居agent选择。'),
75:('摘要、§4设定pp.8–9','SUMO/LimSim++ 23 ID、13 OOD、27未见路线条件；ScienceWorld18任务40轮，滚动20条经验；GPT-4o/4.1mini历史文本选择，非周边agent。'),
76:('摘要、§IV数据与设定','AirSim-CP五无人机，四种视觉退化/位姿设定，10–20k图像、60/20/20划分、ResNet18；语义分割通信伙伴选择。'),
77:('摘要、§4.1','AirSim-MAP五至六无人机，单请求、多请求、部分支援三类；另ModelNet多视角3D分类；感知通信分组非轨迹输入。'),
78:('摘要、§4.1/4.2','UE5四图/四天气/六时段，203K LiDAR、402K RGB，7:3划分30epochs三次平均；PointPillars+SVA协作3D检测。'),
79:('摘要、§5.1','OPV2V、V2X-Sim、DAIR-V2X、CoPerception-UAVs，汽车/无人机相机/LiDAR检测；AP@.5/.7对通信字节，非轨迹预测。'),
80:('摘要、§V-A/B','V2X-R/V2X-Radar/UAV3D-mini，端到端softgate→topK特征，车辆K1、无人机K4相机；协同感知。'),
81:('arXiv2307.16517摘要、§VII-A','OPV2V/V2XSet/V2V4Real，AP@.3/.5/.7，历史2帧、异步及带宽建模；GNN挑协作者，感知非轨迹。')}
out=[]
for i,(read,setting) in notes.items():
 x=next(x for x in rows if x['original_index']==i)
 out.append(dict(id=x['id'],original_index=i,title=x['title'],url=x['url'],year=x['year'],read=read,setting=setting,reason=x['reclassification_reason'],level='B：仅读摘要和实验设定，非全文'))
(R/'r4_b_reviews.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print('B setting notes',len(out))
