"""Render audit evidence, never run an experiment or read legacy outcomes."""
import json,csv,hashlib,ast
from pathlib import Path
O=Path('outputs/time_source_audit_v1');S=O/'source'
def J(n):return json.loads((O/n).read_text(encoding='utf-8'))
def write(n,t):(O/n).write_text(t,encoding='utf-8')
def ref(p,key):
 text=(S/p).read_text(encoding='utf-8');lines=text.splitlines();line=next((i+1 for i,v in enumerate(lines) if key in v),None)
 return f'{p}:{line}' if line else p+'（见函数体）'
T=J('TIMESTAMPS.json');C=J('CATALOG_RECOUNT.json');F=J('TRAINING_SPLITS.json');M=J('LOCAL_MINI_METADATA.json');N=J('CANDIDATE_COUNTS.json')
table=[]
def add(model,stage,item,code,state,dep,availability,used,consistent,evidence):
 table.append(dict(backbone=model,stage=stage,item=item,code=code,state_time=state,generation_range=dep,availability=availability,actually_read=used,timing_consistency=consistent,evidence=evidence))
for model in ['SF','WF']:
 wf=model+'/Wayformer/wf_dataset.py';util=model+'/Wayformer/utils.py';feat='selector_selection_conditioned_v1/dev_vendor/cross_backbone/features.py';acq='selector_selection_conditioned_v1/dev_acquisition.py';core='selector_selection_conditioned_v1/dev_vendor/cross_backbone/legacy_core.py'
 add(model,'窗口','anchor与入选',ref('data_size_learning_curve_v1/data.py','initial_lidar_timestamp'),'anchor=0','历史覆盖−2..0；未来完整性0.1..3','选择条件包含未来可评分性；不进入输入','用于固定窗口集合','常规评分域条件，单独披露','计划元数据+代码；994个固定开发窗口')
 add(model,'坐标','原点/旋转',ref(wf,'def collect_agents'),'0','当前ego rear_axle位姿','在线状态的离线记录','是','当前时刻为0时，早于首评分帧','代码+5窗口时间戳；未读取位姿数值')
 add(model,'候选','类别/有效性/首见序号/100上限',ref(util,'max_agents = 100'),'−2..−0.1','历史对象顺序、三类；前后端时间戳mask；先100上限再筛选','离线标注；生成平滑依赖窗口未知','是','未见未来候选筛选','代码；不把mask称为天然全历史完整')
 add(model,'候选','historical-distance排序',ref(wf,'def collect_agents'),'−2..−0.1；坐标基准0','历史最小距离；坐标为当前ego参考','离线标注+当前定位','是','未见anchor后状态','代码')
 for cols,description in [('0–1','位置'),('2','朝向'),('3','标注速度标量'),('4','首见track序号'),('5–7','动态类别one-hot'),('8','相对历史首帧时间')]:
  add(model,'agent输入',cols+' '+description,ref(util,'def extract_agent_feature'),'−2..−0.1','对应历史行；位置/朝向转到当前ego坐标','离线标注（时间列/序号是计算量）','是','时间末端早于0；归一化另列','代码+时间采样实测')
 add(model,'ego输入','9列动力学行',ref(util,'def sampled_tracked_ego_to_tensor'),'−2..−0.1','历史后轴位置、朝向、速度、加速度、转向角、角速度与时间','状态日志；在线可用性/延迟未认证','是','归一化使用0时刻位姿','代码+时间采样实测')
 add(model,'地图','静态车道几何',ref(wf,'def get_map_features'),'静态；查询中心0','静态HD map与当前ego定位，半径裁剪','静态+当前定位','是','不是事后轨迹路线输入','代码')
 add(model,'地图','route roadblock',ref(util,'def get_neighbor_lanes_polygon'),'scene级元数据','get_route_roadblock_ids查scene.roadblock_ids；最初生成方式/时间范围未恢复','未知；不能证明是在线导航','API被调用，但route参数未在几何函数体使用','当前SF/WF未发现route值流入模型','函数AST检查：参数Name Load次数=0')
 add(model,'地图','交通灯',ref(wf,'get_traffic_light_status_at_iteration'),'0','当前iteration交通灯状态写入matrix颜色编码','状态日志；在线等价假设','是','早于首评分帧','代码；本轮不读灯状态值')
 add(model,'selector','0–4 名次/K/N',ref(feat,'rank ='),'最晚0（坐标）；候选−0.1','本模型原生池与排序；固定预算','历史/当前派生','是','不依赖D','代码')
 add(model,'selector','5–68 历史pair',ref(feat,'def history16'),'−2..−0.1；坐标基准0','history16及四段pair','离线标注+计算','是','早于评分首帧','代码')
 add(model,'selector','69–84 TopK均值',ref(feat,'ctx ='),'−2..−0.1；坐标基准0','原生TopK历史16D均值','离线标注+计算','是','早于评分首帧','代码')
 add(model,'selector','85–87 ego末帧动力学',ref(feat,'ctx ='),'−0.1','ego历史最后行速度/加速度/角速度','状态日志','是','早于评分首帧','代码+末历史时间实测')
 add(model,'selector','88–119 present pair',ref(acq,'def present'),'0','当前tracked_objects；缺失时末两帧历史外推到0','离线标注/历史计算；不读未来','是','0 < 实测首评分帧约0.1','代码+当前时间实测')
 add(model,'selector','120–183 donor派生future16',ref(core,'def future_features'),'输入最晚0；预测覆盖0.1..3','pool历史−2..−0.1、history_times、present/ego_present0；冻结donor预测；0.5..3采样','预测量；前端训练范围与交叉拟合另列','是','未来是模型输出，不是本窗口GT输入','motion.predict/core源码；未运行donor')
 add(model,'评分','输出30帧/GT30帧',ref(wf,'def collect_future'),'实测约0.1..3','get_ego_future_trajectory采样索引2,4,..60；rear_axle转到ego0坐标','评分真值','仅评分；SF训练监督','未发现首评分帧与当前帧重叠','5窗口真实API时间戳+当前代码；未读取轨迹数值')
 add(model,'训练期','backbone目标与缓存时轴',ref(wf,'def build_mapping'),'当前提取代码对应0.1..3；历史缓存具体anchor未记录','SF新受控模型使用旧mini训练缓存；WF历史版本绑定未恢复','训练监督，不参与部署可用性判定','用于训练','不能用形状30代替历史时轴认证','训练manifest/代码；旧缓存anchor时间未知')
 add(model,'训练期','donor监督/资格mask','selector_risk_veto_v1/vendor/skill_context_selector_v2/motion.py:26','对应训练scene未来30帧','当前可见车辆+未来完整性控制监督；部署skill_eligible仅present类别/可见性','训练监督','训练读GT；部署未读本窗口GT','资格mask训练/部署分开','motion源码+冻结交叉拟合协议')
u='UniTraj/unitraj/datasets/base_dataset.py';a='UniTraj/unitraj/models/autobot/autobot.py';sn='scenarionet/scenarionet/converter/nuplan/utils.py'
for stage,item,code,state,dep,av,used,cons in [
 ('窗口','原定默认时序',ref(u,'current_time_index'),'转换序列第20帧为current','past_len21/future_len60；目标从第21帧开始','转换后的离线序列','是','默认逻辑明确；与anchor的映射尚待认证'),
 ('坐标','目标中心和朝向',ref(u,'def get_agent_data'),'current','center_objects当前位置/heading；ego使用waypoint车体中心','离线标注+定位','是','相对current定义；不能把后轴差异视为固定全局平移'),
 ('候选','入池、mask、排序、目标槽',ref(u,'valid_past_mask'),'21帧历史至current','至少一帧有效；当前距离；当前无效记1e10；15槽包含目标','离线轨迹+计算','是','有潜在并列顺序依赖，未认证转换'),
 ('agent输入','x/y与mask',ref(a,'agents_in = torch.cat'),'历史至current','原生坐标转换后的x/y；valid mask','离线标注','是','后续帧是GT，不应进入此分支'),
 ('ego输入','ego重复槽',ref(a,'ego_in = torch.gather'),'历史至current','目标自身行及重复目标token；仅xy/mask','离线状态','是','维持原生目标槽规则'),
 ('ego生成','前向差分velocity',ref(sn,'vel = ego_track'),'标记为t的速度依赖t与t+0.1','ScenarioNet forward difference；当前速度包含下一帧位置','离线计算','会存入通用输入，但AutoBot.forward不读取速度通道','此字段有未来依赖，不能复制用于selector；当前AutoBot未见消费路径'),
 ('地图','几何/route标志',ref(sn,'"is_sdc_route"'),'静态几何；场景中心在序列首帧','route roadblock经修正写is_sdc_route；UniTraj地图几何流程未消费此标志','静态；route来源未知','xy几何是；route标志未见读入','原生转换地图范围/中心需端到端认证'),
 ('交通灯','动态地图状态',ref(u,"traffic_lights ="),'整段转换序列','preprocess读取整段dynamic_map_infos，但AutoBot.forward只读roads xy/mask','离线灯状态','当前AutoBot预测未见消费动态灯分支','不能据数据文件含未来灯状态判断模型实际使用'),
 ('selector','0–4、5–68、69–84','待登记AutoBot184D适配','未冻结','当前距离名次/K14；历史有效性/静态类别/集合均值尚待登记','待定','尚未实现','不可宣称原184D无需改动'),
 ('selector','85–87、88–119 present','待登记适配；SF/WF present源码已审计','拟用同一物理current，未冻结','ego动力学来源和缺失历史回退需要规则','待定','尚未实现','如current改为anchor−0.1，不能继续读anchor present'),
 ('selector','120–183 donor','待登记适配；冻结donor历史覆盖已知','输入最晚时刻待current规则冻结','静态CV、短历史动态CV/donor域需分别登记','预测量','尚未实现','不读取本窗口futureGT'),
 ('评分','原生输出/GT',ref(u,'obj_trajs_future = obj_trajs_full'),'current下一帧开始','默认60步；拟议30步未冻结；车体中心目标','评分真值','get_loss在预测后计算；非预测输入','当前切分代码无首帧重叠；实测尚待完整认证'),
 ('训练期','only_train_on_ego','UniTraj/unitraj/configs/config.yaml','训练目标域','默认False；拟议True须注册冻结','监督范围','未训练','不能把默认全目标和拟议ego-only混称一致')]:
 add('AutoBot',stage,item,code,state,dep,av,used,cons,'只读代码；待端到端认证实测')
with (O/'TIME_SOURCE_TABLE.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(table[0]));w.writeheader();w.writerows(table)
lines=['# 信息时间、来源与评分对照表','', 'SF/WF当前评估的操作性定义：anchor为当前0；模型显式历史到−0.1，但坐标归一化、交通灯和selector present依赖0。因此不能把−0.1当作完整系统的决策时刻。评分从约+0.1开始、到约+3.0。原训练任务未找到独立书面“决策时刻”记载；当前配置/代码为事实定义，旧训练缓存时轴不能独立认证。','', '实测只覆盖预先固定5个开发窗口的时间采样API，没有读取位置/预测/误差。这支持当前采样合同，不认证离线标注的在线可获得性。未知可用性不能倒推出保证实时可用。','', 'AutoBot默认current为转换第20帧，GT从第21帧开始；其anchor映射、30步训练方案、适配特征和参考点尚未冻结。本轮不替用户选修复方案。']
for model in ['SF','WF','AutoBot']:
 lines+=['',f'## {model}','', '|环节|信息项|代码位置|状态时刻|生成依赖范围|来源/可获得性|实际读入|与原时序一致性|证据|','|---|---|---|---|---|---|---|---|---|']
 for r in [x for x in table if x['backbone']==model]:lines.append('|'+ '|'.join(str(r[k]).replace('|','／') for k in list(r)[1:])+'|')
lines+=['','## 审计后待决策','', '- 当前SF/WF未发现“present与首评分帧重叠”，无需仅因历史结束于−0.1而自动删帧。','- SF/WF route API读取的是DB scene roadblock字段；当前几何函数没有使用该参数。Route原生成过程仍未知，不能把未消费字段说成已证明的泄漏。','- ScenarioNet当前速度由下一帧差分而来；AutoBot只读xy/mask，未见该速度消费。适配selector若使用此速度，会形成新的时间问题，须另行处理。','- ScenarioNet全段track set的构造可能影响等距离/当前无效候选的枚举；本轮只给计数上下界，不认证原生ties。','- 对历史训练缓存缺失的时间/SDK版本绑定保留未知；本轮不重新解释全部旧结果为线上确认。']
write('时间与来源对照表.md','\n'.join(lines)+'\n')
sf=F['SF'];wf=F['WF'];dur=M['durations'];csvrows=[{k:r[k] for k in ['path','recording','duration_s','lidar_rows','earliest_lidar_us','latest_lidar_us','bytes']} for r in dur]
with (O/'MINI_DB_DURATIONS.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=list(csvrows[0]));w.writeheader();w.writerows(csvrows)
write('训练来源与划分.md',f'''# mini训练来源、隔离与时长

本轮实际SF资产是skillformer_seed_20261003，SHA256={sf['checkpoint_sha256']}，并非最早的历史SF权重。绑定的受控训练manifest为33训练recordings/888样本、9开发recordings/307样本；训练与开发recording交集0，vehicle-day交集{len(sf['vehicle_day_overlap'])}：{', '.join(sf['vehicle_day_overlap'])}。70epochs/3920updates，固定最终第70轮checkpoint，不按dev选择。原VAE/z冻结，历史输入与权重精确版本绑定仍不齐全。不能把其dev组称为完全隔离vehicle-day的验证集。

SF训练从1195缓存样本中按recording加盐哈希划分，截取ego+前18个缓存neighbor行；保留缓存次序，历史文档已明确该次序未保证恢复训练时native-distance身份。Native输入labels30帧，目标只有ego。VAE/z可能见过mini开发轨迹，这属于已披露来源边界。

WF恢复的当前缓存：train1195样本/{wf['train_recordings']}recordings，val265样本/{wf['validation_recordings']}recordings；交集{len(wf['recording_overlap'])}recordings、{len(wf['vehicle_day_overlap'])}vehicle-days、{len(wf['scenario_token_overlap'])}scenario tokens。完整列表在TRAINING_SPLITS.json。缓存生成代码分别在同一DATA_PATH上按场景类型限额取train/val，未显式执行集合差或分组划分，val_ratio=.2是每类抽取数量，不是互斥切分保证。代码默认复用各自pkl。保存best val_loss和last两类checkpoint；当前使用last.ckpt，不能当作best-val权重。当前本机配置max_epochs70/batch16，动态时间seed；训练目标只有ego。

这是恢复缓存的确证，历史last.ckpt确实用了哪份缓存版本仍未恢复，不能把当前缓存交集直接提升为历史训练全过程的独立证明。缓存SHA及元数据来源见TRAINING_SPLITS.json和WF_CACHE_TOKEN_PROJECTION.json。

结论：AutoBot不能直接照搬这两套mini验证名单并声称隔离等价。需要按vehicle-day重新注册mini训练/checkpoint验证划分；质量验证集从剩余池独立预留，尚未划定。

本机WSL实际查询官方mini白名单下64个DB/52recordings，只读lidar时间戳。逐DB时长见MINI_DB_DURATIONS.csv：最短{min(r['duration_s'] for r in dur):.6f}s，最长{max(r['duration_s'] for r in dur):.6f}s，合计{sum(r['duration_s'] for r in dur):.6f}s。该合计是分片时间范围之和，不宣称无重叠总驾驶时长。原始DB未全文件哈希，读取列与路径见LOCAL_FILES_READ.csv。
''')
write('目录全量复算.md',f'''# 目录元数据全量复算

原计数脚本原样执行，网络在复算进程内禁止。7个新增归档JSON、SUMMARY、旧说明和原计数脚本已上传到/root/autodl-tmp/time_source_audit_v1/inputs/catalog_full/。原4个目录与分区/mini目录来自服务器已存在文件。复算结果全部SUMMARY字段逐项相同：{C['unique_recordings']}recordings覆盖的已编目官方归档，排除历史/mini及其vehicle-day、已选100及其vehicle-day后，剩余{C['remaining_recordings']}recordings/{C['remaining_vehicle_days']}vehicle-days。原4个归档小计480/103，精确匹配。

完整范围是train Boston/Pittsburgh/Singapore/Vegas1–6，以及val/test；不把它称为所有可能nuPlan版本的普遍上限。服务器之前752包含与已选100同日的272，不能与完整剩余1020比较；对应口径是480/103。数据文件未下载、DB未打开、没有挑scene。

mini52来源映射在原SUMMARY：33 train、10 val、9 test。新增开发/封存已保守排除这些recordings及其vehicle-day。官方split名不代替训练外来源证明。

303=20现有封存+283候选vehicle-days是未扣质量集及其他用途的目录条件上限；不证明303个统计独立样本，也不证明检验力足够。质量集未划定，不发生实际扣除。训练源限定mini并不能证明以后无需保留独立质量数据。

证据：CATALOG_RECOUNT.json、original_count_stdout.log、上传哈希清单；原脚本SHA={C['original_script_sha256']}。本轮不做标签/ICC/检验力模拟。
''')
write('AutoBot导入依赖.md','''# AutoBot导入依赖：源码审计

UniTraj unitraj/models/__init__.py 无条件导入AutoBot、MTR、Wayformer、FMAE、EMP、SMART。因此即使只请求AutoBot，标准package导入也会触达MTR依赖。

MTR.py顶层导入ops.knn.knn_utils及transformer模块；后者触达ops.attention。knn_utils、attention_utils及attention_utils_v2会尝试导入CUDA扩展，但均有嵌套ImportError捕获，失败后print并pass。故“会尝试导入MTR扩展”成立，“不编译就一定无法导入AutoBot”不成立。真正调用MTR CUDA函数仍需要扩展，不能据pass认为MTR可运行。

标准包还会加载其他模型第三方依赖，因此缺少其他包仍可能使导入失败。本轮未安装环境、未执行AutoBot/MTR package导入、未编译扩展；结论是源码调用链，实际环境导入是否成功留到新独立环境认证。不修改现有仓库的注册表或两个旧环境。

源码完整哈希与import节点见SOURCE_SNAPSHOT.csv和IMPORT_GRAPH.json。MTR CUDA fallback及transformer进口链在对应源码快照；不把AST分析包装成实际运行认证。
''')
lines=['# AutoBot候选影响面：源码规则复现计数','','主规则：21帧/10Hz，五类物体，历史至少一帧有效；当前帧到ego车体中心的距离，当前无效记1e10，15槽含ego/14非ego。用开发DB历史位置和类别计数；没有转换、模型前向或结果读取。','','|current约定|全部窗口|历史完整|历史不足|Top14含静态比例范围|Top14含<2帧比例范围|边界并列窗口|','|---|---|---|---|---|---|---|']
for r in N['summaries']:
 lines.append(f"|anchor{r['current_offset_s']:+.1f}s|{r['total_windows']}|{r['history_complete_windows']}|{r['incomplete_windows']}|{100*r['window_static_rate_lower']:.2f}%–{100*r['window_static_rate_upper']:.2f}%|{100*r['window_short_rate_lower']:.2f}%–{100*r['window_short_rate_upper']:.2f}%|{r['cutoff_tie_windows']}|")
lines+=['','比例分母是该约定下历史完整的窗口。历史不足的窗口保留在总队列，不默默删除或填零；原生处理方式尚待注册。current=anchor−0.1不是已选择的修复方案，仅为预先指定的第二种计数。','', '重要限制：ScenarioNet用整段scene的all_objs set构造track字典，本轮不读未来以复现这个枚举，故用canonical token顺序+NumPy argsort只作参考点；另外提供所有cutoff ties下的计数范围。54/48个窗口有边界并列，不能把参考点写成原生完全一致。平面排序的float32坐标旋转/场景平移仍需端到端认证，本轮范围主要覆盖显式边界ties，不是对所有数值舍入的理论保证。','', '坐标中心按nuPlan后轴位姿、朝向及Pacifica rear_axle_to_center换算车体中心；保留与SF/WF参考点差异。逐窗口记录及完整/缺帧标志见CANDIDATE_WINDOWS.csv。', '', '这只是来源代码规则复现的影响面，不是ScenarioNet→磁盘→UniTraj dataloader认证，也不代表静态物体对误差的因果影响。']
write('候选影响面计数.md','\n'.join(lines)+'\n')
write('审计报告.md','''# 时间与来源只读审计：结果

完成五项核查，输出在新目录。未训练、未前向、未转换、未读取gain/预测/收益；封存DB未访问，仅用原分区ID。原科学结果未修改。

1. **当前SF/WF的时间重叠疑点未被实测支持。** 5个固定开发窗口的实际采样：20帧历史约−2..−0.1，present/归一化位姿/交通灯在anchor0，30评分帧从约+0.1至+3。原始时刻保留微秒抖动。当前模型完整输入支持anchor0，不是−0.1。暂不需要仅据这个疑点删帧或重算gain。
2. **mini验证隔离存在实质边界。** 当前受控SF：33/9recordings、888/307samples，recording交集0但vehicle-day交集4，checkpoint固定第70轮。WF恢复缓存：1195/265samples，train43/val42recordings；共享42recordings、30vehicle-days及125scenario tokens。WF历史缓存→last.ckpt精确绑定仍未知；不能将恢复缓存事实冒充历史全过程证明。
3. **1020/283出处已复算闭合。** 原脚本全SUMMARY字段相同，旧4归档小计480/103。303恢复为未扣未来质量集用途的目录条件上限，不是独立性或检验力保证。
4. **AutoBot标准导入会触达MTR。** CUDA扩展缺失的ImportError被捕获，所以不能断言必须编译MTR才能导入AutoBot；其他依赖和完整导入仍待独立环境认证。
5. **适配影响面不小。** current=anchor时，Top14包含静态候选的窗口比例约61%，含不足2帧候选约10%；因原生track枚举/并列未运行认证，报告上下界。current=anchor−0.1有74个窗口历史不足，不能静默换窗。

另外：SF/WF route API被调用，但route参数未被当前几何函数消费；其来源生成范围仍未知。ScenarioNet ego速度用下一帧前向差分，AutoBot仅读xy/mask，不消费该速度；今后selector不得直接据字段时间戳当作当前可用速度。离线标注生成窗口未知这一数据集限制保留，不能据当前无显式重叠认证在线部署。

下一项决策是重新登记AutoBot的mini train/checkpoint验证vehicle-day划分，以及184D静态/短历史适配；本轮没有划质量集、改变时域、修复管线或重跑旧实验。旧训练缓存的完整历史时轴、VAE/z绑定及端到端转换认证尚未补齐。

详表：时间与来源对照表.md、训练来源与划分.md、目录全量复算.md、AutoBot导入依赖.md、候选影响面计数.md。结构化证据与源文件SHA随目录交付。本报告按真实证据范围区分代码、时间实测和未认证事项。
''')
# Local source reading/derivation manifest; raw database hashes remain explicitly uncomputed.
readrows=list(csv.DictReader((O/'SOURCE_SNAPSHOT.csv').open()))
for n in ['TIMESTAMPS.json','CATALOG_RECOUNT.json','TRAINING_SPLITS.json','LOCAL_MINI_METADATA.json','CANDIDATE_COUNTS.json','SF_TRAINING_COMPLETION_PROJECTION.json']:
 p=O/n;readrows.append(dict(path=str(p.resolve()),snapshot='local metadata derivation',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
with (O/'EVIDENCE_MANIFEST.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=['path','snapshot','sha256','bytes']);w.writeheader();w.writerows(readrows)
checks=dict(timestamp_sample_count=len(T['samples']),timestamps_pointwise_nonoverlap=all(r['pointwise_time_nonoverlap'] for r in T['samples']),full_catalog_matches_original=C['all_summary_fields_identical'],four_archive_subtotal=[C['four_archive_recordings'],C['four_archive_vehicle_days']],candidate_rows=len(list(csv.DictReader((O/'CANDIDATE_WINDOWS.csv').open()))),mini_DBs=M['mini_db_count'],mini_recordings=M['mini_recordings'],SF_recording_overlap=len(sf['recording_overlap']),SF_vehicle_day_overlap=len(sf['vehicle_day_overlap']),WF_recording_overlap=len(wf['recording_overlap']),WF_token_overlap=len(wf['scenario_token_overlap']),sealed_access=False,forward=False,training=False)
assert checks['timestamp_sample_count']==5 and checks['timestamps_pointwise_nonoverlap'] and checks['full_catalog_matches_original'] and checks['candidate_rows']==1988 and checks['mini_DBs']==64
write('DELIVERY_CHECKS.json',json.dumps(checks,ensure_ascii=False,indent=2))
print(json.dumps(checks,ensure_ascii=False))
