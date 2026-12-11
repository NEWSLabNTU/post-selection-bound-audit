import pathlib,json,hashlib,csv,datetime,os
out=pathlib.Path('/root/autodl-tmp/column_list_v2');base=out.parent
F=json.loads((out/'dependencies.json').read_text());samples=json.loads((out/'sample_evidence.json').read_text());snap=json.loads((out/'snapshots_before.json').read_text());scopes=json.loads((out/'snapshot_scopes.json').read_text())
after={};changes=[]
for dirname,items in snap.items():
 d=pathlib.Path(dirname);new=[]
 paths=[d/i['name'] for i in items] if dirname in scopes else sorted(d.iterdir())
 for p in paths:
  s=p.lstat();new.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
 after[dirname]=sorted(new,key=lambda x:x['name'])
 if sorted(items,key=lambda x:x['name'])!=after[dirname]:changes.append(dict(directory=dirname,before=items,after=new))
(out/'snapshots_after.json').write_text(json.dumps(after,separators=(',',':')))
comparison=dict(directories=len(snap),entries=sum(len(v) for v in snap.values()),changes=changes,unchanged=not changes,scope=scopes)
(out/'snapshot_comparison.json').write_text(json.dumps(comparison,indent=1))
manifest=json.loads((out/'source_manifest.json').read_text());dedup={}
for m in manifest:
 p=m['path']
 if p in dedup:
  assert dedup[p]['sha256']==m['sha256'];dedup[p]['fields_accessed']=sorted(set(dedup[p].get('fields_accessed',[])+m.get('fields_accessed',[])))
 else:dedup[p]=m
for p in (out/'sources').rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(out/'sources')
 if rel.parts[0]=='nuplan':orig=base/'confirmation_assets_v1/nuplan-devkit/nuplan'/pathlib.Path(*rel.parts[1:])
 else:orig=base/rel
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 if str(orig) not in dedup:dedup[str(orig)]=dict(path=str(orig),sha256=h,copy=str(p),copy_sha256=h)
 assert dedup[str(orig)]['sha256']==h
manifest=sorted(dedup.values(),key=lambda x:x['path']);(out/'source_manifest.json').write_text(json.dumps(manifest,separators=(',',':')))
U={'SF':'/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py','WF':'/root/autodl-tmp/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py'}
semantics=[('x','m','固定锚点 ego 局部坐标','R(rot)·(agent.center−anchor.rear_axle) 的 x 分量','donor','保留供体运动轨迹，与列 1、2 一起保留'),
 ('y','m','固定锚点 ego 局部坐标','同上 y 分量','donor','与列 0 使用同一坐标变换'),
 ('body_heading','rad','固定锚点 ego 局部坐标','wrap_angle(agent.center.heading + rot)','donor','身体朝向随供体自身状态变化，和供体坐标保持同一轴定义'),
 ('speed_magnitude','m/s','旋转不变的速度模','sqrt(velocity.x² + velocity.y²)','donor','供体自身运动；没有 vx、vy 两个输入列'),
 ('first_seen_track_id','无量纲整数，以 float32 存储','来源窗口的首次出现编号','track_token_ids[agent.track_token]，按窗口内首次出现递增','candidate_i','模型读取该编号；属于来源窗口标识，建议复用被替换候选 i 的编号并保持 sidecar token 映射'),
 ('is_pedestrian','0/1','类别','tracked_object_type == PEDESTRIAN','donor','供体类型属性；列 5:8 作为整体 one-hot'),
 ('is_vehicle','0/1','类别','tracked_object_type == VEHICLE','donor','同上'),
 ('is_bicycle','0/1','类别','tracked_object_type == BICYCLE','donor','同上'),
 ('relative_history_time','s','窗口内相对时间','past_timestamp[t].time_s − past_timestamp[0].time_s','recompute_from_target_timestamps','时间属于窗口采样网格；按目标窗口实际历史时间戳减首帧时间重算，不能把来源窗口绝对时间带入')]
columns={}
for model in ['SF','WF']:
 offset=0 if model=='SF' else -4
 columns[model]=[]
 for i,(meaning,unit,frame,formula,rule,reason) in enumerate(semantics):
  line=[178,179,180,181,182,183,184,185,186][i]+offset
  calc=[f'{U[model]}:{line}']
  if i in [0,1,2]:calc.append(f'{U[model]}:'+('267-269' if model=='SF' else '254-256'))
  if i==8:calc.append(f'{U[model]}:'+('239-240' if model=='SF' else '228-229'))
  columns[model].append(dict(index=i,meaning=meaning,unit=unit,coordinate_system=frame,formula=formula,code=calc,missing_frame_value=1,forward_reads=True,
   forward_read_location=f'{U[model]}:'+('653-674' if model=='SF' else '567-588'),
   additional_position_embedding_reads=i<3,donor_value_rule=rule,donor_reason=reason))
ego=[('rear_axle_local_x','m'),('rear_axle_local_y','m'),('rear_axle_heading_plus_rot_wrapped','rad'),('rear_axle_velocity_2d.x','m/s'),('rear_axle_acceleration_2d.x','m/s²'),('wrap(tire_steering_angle + rot)','rad'),('dynamic_car_state.angular_velocity','rad/s'),('int(history_time_s − first_history_time_s)','s，整数截断'),('constant_zero','无量纲')]
listobj=dict(schema='column_list_v2',status='provisional_for_human_confirmation',frozen=False,models=columns,ego_columns=[dict(index=i,meaning=m,unit=u) for i,(m,u) in enumerate(ego)],
 coordinate_system=dict(origin='锚点/当前帧 ego.rear_axle',rotation='rot = −anchor.rear_axle.heading + π/2',positive_y='ego 前方',positive_x='ego 右方',fixed_over_history=True,time='非 ego 列8是距首历史帧的相对秒；另有缓存 history_times 为距锚点的相对秒，两者不同'),
 missing=dict(non_ego='9列全部为1；筛选只检验首末时间，不保证中间20帧有效',forward='内部全1缺失帧不会由长度 padding mask 单独屏蔽，9列仍进入投影'),
 motion_direction=dict(body_heading_present=True,scalar_speed_present=True,velocity_components_present=False,direction_from_speed_alone=False,direction_from_valid_displacements='理论可由有效帧位移得到，但本轮不计算或替代身体朝向',low_speed='无本轮新增处理规则；保留输入 heading，后续人工决定'),
 sorting=dict(formula='min_t {x_t²+y_t²；若 x_t=y_t=0 则该帧值置1e8}',frames='20帧历史，非逐帧移动的ego原点',unit='m²',call='CPU float32 torch.argsort(stable默认False)',tie='无显式次级键，不保证稳定；沿用原CPU argsort总次序截断',same_key_both_models=True,budgets=dict(SF=18,WF=19),
  limitations='WF native.npz 没有保存 dist2，故无法报告相对原缓存键值的差；逐项 pool/tokens 次序已复现。SF 最大差0。全1缺失行的xy为(1,1)，排序未排除它们；本轮保持原公式。'),
 map=dict(input='native.npz:matrix，L×20×32',included=['LANE/LANE_CONNECTOR baseline centerlines','left/right lane boundaries','traffic-light four-hot status','segment/polyline indices'],units='坐标m，其余指示/编号无量纲',frame='同一固定锚点ego局部坐标',query_radius_m=100,max_lanes=60,points_per_polyline=21,segments_per_polyline=20,
  direction='保存有序的前后中心线端点，保留baseline_path点序方向；没有独立行驶方向/heading字段，也未读取DB核验车道合法行驶方向',walkable_elements_in_input=[],crosswalk='虽然查询CROSSWALK且配置数量5，返回只使用LANE+LANE_CONNECTOR；不写入matrix',missing='未使用的向量通道初始0；缺少车道时没有专用哨兵重建；batch长度padding由forward创建',rebuild_performed=False,
  caveat='中心线、左边界、右边界分别按最小距离独立排序；tls_data未跟随中心线重排。关联一致性不由当前代码保证，本轮不重建或更改地图。'),
 donor_consistency=dict(local_geometry='保留供体0:3并不旋转平移，内部局部轴定义和身体heading仍一致；速度模和one-hot可一起保留',window_dependent_columns=[4,8],
  scene='和目标地图/ego/其他agent的场景关联不保证自洽。保留来源ego局部坐标不等于映射到目标真实道路；本轮不做匹配或特征分布计算',unknown_columns=[],human_decision='确认列4复用候选编号、列8按目标历史时间戳重算；如果采样间隔不同，供体位置/速度是否重采样留待后续，当前不执行'),
 execution_status=dict(A='complete',B='complete',C='permutation_verified_WF_saved_key_difference_unavailable',D='complete_input_inventory_direction_semantics_limited',E='suggestions_only',F=F['status']))
(out/'column_list.json').write_text(json.dumps(listobj,ensure_ascii=False,indent=2))
L=['# column_list_v2：列语义列表（待人工确认）','本列表不冻结。仅描述现有输入并提出供体建议；没有进行替换、匹配或模型前向。','']
def table(head,rows):return '\n'.join(['| '+' | '.join(head)+' |','|'+'---|'*len(head)]+['| '+' | '.join(map(str,row))+' |' for row in rows])
rules={'donor':'取供体','candidate_i':'取被替换候选 i','recompute_from_target_timestamps':'按目标窗口时间戳重算'}
for name in ['SF','WF']:
 L += [f'## {name} 非 ego 9 列','缺失帧每列均为 1；下表含义适用于有效帧。所有 9 列均进入 interaction 的线性投影，列 0–2 还进入位置嵌入。内部全 1 帧不被长度 mask 单独屏蔽。','',table(['列','含义','单位/坐标系','计算出处','供体建议','理由'],[[c['index'],c['meaning'],c['unit']+'；'+c['coordinate_system'],'；'.join(c['code']),rules[c['donor_value_rule']],c['donor_reason']] for c in columns[name]]),'',f'模型读取：`{U[name]}:'+('653–674' if name=='SF' else '567–588')+'`。','']
L+=['## ego 行与非 ego 行不同','ego 不属于供体池；不能将其列 4–8 解释成非 ego 的编号、one-hot、相对时间。','',table(['列','ego 含义','单位'],[[i,m,u] for i,(m,u) in enumerate(ego)]),'','ego 计算：SF utils.py:190–218；WF utils.py:186–215。interaction 分支仍读取全部 9 列；专用 ego-history 分支只取前 8 列（SF:686–696；WF:600–610）。','',
 '## 坐标、时间与缺失','原点是锚点 ego 后轴，旋转角为 `−anchor_heading+π/2`，+Y 为前方、+X 为右方；20 帧历史共用此原点和旋转，不逐帧变化。非 ego 列8是距首历史帧的相对秒，首帧0，末帧约1.9秒；缓存 `history_times` 则距锚点、约−2至−0.1秒。两者不是绝对时间。','',
 '非 ego 行初始化为全1；首末时间过滤 (`last>=1.8 & first<0.5`) 不保证中间全部有效。供体有效性沿用 composition：5:8 是严格0/1且和为1，并要求20帧全部有效。没有新增低速朝向处理。输入有身体heading、标量速度，没有vx/vy；不能仅由速度模获得运动方向。有效位移原则上可表示运动方向，本轮不计算。','',
 '## 排序、地图与供体自洽性','排序公式与限制：'+listobj['sorting']['formula']+'，单位m²，20帧取最小值；两模型键相同，SF K=18、WF K=19。`argsort()`未设置stable=True且无次级键，并列沿用原CPU次序。全1缺失行没有被此距离公式排除。','',
 '地图 matrix 实际包含车道/连接车道中心线端点、左右边界、信号灯编码与段/线编号，固定锚点ego坐标、m；查询半径100m、最多60条线、每条21个点组成20段。查询半径不是每个点都落在100m内的裁剪约束。人行横道虽被查询且有配置，未写入matrix；输入没有人行道或其他可步行区域。只有有序端点表示的线方向，没有独立的行驶方向字段。','',
 'matrix坐标字段（32维末端负索引）：−1/−2=前端点x/y，−3/−4=后端点x/y，−12/−13=左边界x/y，−14/−15=右边界x/y；−5=lane flag，−6=段编号，−7=线编号，−8至−11=信号灯编码；−17/−18=上上个中心线点x/y。向量其余未赋值通道为0。','',
 listobj['map']['caveat'],'',listobj['donor_consistency']['local_geometry']+'。'+listobj['donor_consistency']['scene'],listobj['donor_consistency']['human_decision'],'',
 '## 核对证据与人工决定','完整样本输入范围见 `report.md` 与 `sample_evidence.json`；窗口、供体与依赖核查见 `dependencies.json`、`window_time_checks.csv`。','',
 '- 确认列4复用候选编号、列8按目标采样时间网格重算的建议。','- 低速身体朝向与位移运动方向的使用规则留待下一步决定。','- 输入没有可步行区域，决定后续是否需要额外地图来源；本轮未重建。','- 确认接受默认不稳定排序，并注意WF原始键差值不可得、两模型K不同。','- 地图独立排序与信号灯关联问题仅记事实，后续是否处理由人工决定。','- 未发现无法判定的非ego列；地图有序点的合法行驶方向未从DB核验。']
(out/'column_list.md').write_text('\n'.join(L),encoding='utf-8')
R=['# column_list_v2 执行报告','执行范围：A–F CPU只读核查；列表与建议待人工确认，不冻结、不开始下一轮。','',
 '## 环境与第0步','机器：`ssh -p 48329 -o BatchMode=yes root@connect.bjb1.seetacloud.com`；只使用此主机、现有密钥，无密码/凭据读取。','',
 '开始检查 nvidia-smi 远端时间 2026-10-14 16:43:46（仅按命令原文记录，未假定其为客户端时区）。RTX4090，驱动595.71.05，CUDA报告13.2，显存1/24564MiB、利用率0%、无GPU进程。首个SSH因受限DNS失败，之后获自动审批放行网络并成功。','',
 '起始df：/dev/md0 50G、已用46G、可用4.4G（4,680,257,536字节），高于1GB停止阈值。free -g：内存总1007G、已用44G、free89G、available949G、swap0。初始nproc=128。运行前本机与远端指定输出目录均不存在，后新建。','',
 'Python使用现有Miniconda 3.10做元数据和报告；CPU纯张量排序使用现有confirmation环境Python3.9.25、Torch2.7.1+cu118、NumPy2.0.2，与SF原导出侧记录一致。所有Python nice19；PYTHONDONTWRITEBYTECODE=1、CUDA_VISIBLE_DEVICES空、OMP/MKL/OPENBLAS/NUMEXPR/VECLIB线程上限1。未加载任何checkpoint，未调用模型。','',
 '白名单SHA256：`abb5e9d21ac8cf6f4074452f2c3261a5855dcd5e7729dcbe97fdf25263b4bda4`。queue994窗口、80recordings；N/K逐个读取feature_index，只由queue选窗口。与文件所给hash前后缀一致；composition代码同样读取该plan，但允许的四份composition输出不含完整plan SHA，故未另读未授权输出来声称从旧报告独立复核完整值。H注册正文没有另行读取，以本次文件明示的组装路径为依据，并核实data.py到原生模块的导入链。','',
 '## 代码与输入出处','每个实际输入路径、SHA256、访问字段见 `source_manifest.json.gz`（gzip压缩JSON），源码副本保存在 `sources/`。无既有脚本被执行或修改；源码副本与原字节SHA一致，因此没有副本修改差异。','']
sourceonly=[m for m in manifest if 'copy' in m]
R += [table(['原路径','SHA256'],[[m['path'],m['sha256']] for m in sourceonly]),'',
 '组装：SF utils.py:162–286、wf_dataset.py:160–240；WF utils.py:162–265、wf_dataset.py:162–199。data.py:73–94将白名单场景组装写入native.npz。SF `confirmation_experiment_v1/confirmation_experiment_v1/extract.py:10–38`从project导入diagnostics.extract，验证ego+18与20/2s、30/3s。WF data.py:50、90直接使用collect_with_tokens。','',
 '模型预测读取：SF wayformer.py:36–41、84–92→utils.py:705–718；WF wayformer.py:99–107→utils.py:619–632。仅检查代码，未运行这些方法。','',
 '## A、B、E：列语义、坐标与供体建议','完整逐列列表见 `column_list.md` 和 `column_list.json`。非ego列为x、y、身体heading、标量速度、首次出现编号、行人/车辆/自行车one-hot、距首历史帧相对时间。全部9列进入interaction projection；ego行语义另列。所有打印样本20帧均one-hot有效、列8严格递增；没有以样本数值推导单位，单位来自代码与API语义。','',
 '每个模型窗口标识升序前3目标：00ac88d0f2df5fd7__0、01762326fd065290__0、0196fea0b66f5cfb__0。SF打印S0第16–18位与截断外第19–21位；WF打印S0第17–19位与截断外第20–22位。下面每个向量顺序均为列0至8，数值是20帧最小/最大值。','']
for r in samples:
 R += [f'### {r["model"]} {r["scene_id"]} 输入范围',table(['pool索引/类别','track token','min[0..8]','max[0..8]','有效帧'],[[str(a['pool_index'])+'/'+a['part'],a['token'],'['+', '.join(f'{x:.8g}' for x in a['min_20'])+']','['+', '.join(f'{x:.8g}' for x in a['max_20'])+']',a['valid_frames']] for a in r['agents']]),'']
R+=['## C：排序复算','先用有效首帧的列4重建过滤后原始顺序（首次出现编号升序），严格按源公式CPU float32计算，再调用相同版本Torch默认argsort。每项pool索引、tokens、baseline前K均一致；SF还逐项复现保存的original_indices。下面名次从1起。','',
 table(['模型','窗口','N/K','第K键m²','第K+1键m²','边界并列','原缓存键最大差'],[[r['model'],r['scene_id'],f'{r["N"]}/{r["K"]}',r['rank_K_key_m2'],r['rank_Kplus1_key_m2'],r['boundary_tie'],r['key_max_difference_vs_saved'] if r['saved_key_available'] else '不可得：WF native未保存dist2'] for r in samples]),'',
 '六个样本全pool均没有键值并列。SF/WF公式相同、预算不同，首次出现编号可因不同对象提取顺序不同；并列的跨模型排序不保证一致。没有新增并列规则，没有计算任何匹配特征分布。','',
 '## D：地图输入','代码与字段见column_list。样本每模型每窗口均60条LANE/LANE_CONNECTOR线，每条20段；左/右边界各60条，输入人行横道0、人行道/其他可步行要素0。缓存不区分普通车道与连接车道的独立类别flag，不能分别计数这两类；本轮不从地图DB重建。','',
 table(['模型','窗口','线数','端点x/y min→max m','左边界min→max m','右边界min→max m'],[[r['model'],r['scene_id'],r['map']['lane_and_connector_count'],str(r['map']['centerline_segment_end']['min_m'])+' → '+str(r['map']['centerline_segment_end']['max_m']),str(r['map']['left_boundaries']['min_m'])+' → '+str(r['map']['left_boundaries']['max_m']),str(r['map']['right_boundaries']['min_m'])+' → '+str(r['map']['right_boundaries']['max_m'])] for r in samples]),'',
 '中心线起端点范围另见sample_evidence.json。可重建来源为原生scenario.map_api的get_proximal_map_objects和baseline_path/left_boundary/right_boundary；本轮缓存足够，未打开地图DB。地图点序保留方向，但合法行驶方向语义未独立核验。','',
 '## F：扩展来源、依赖与时间核查','逐个模型全部窗口分类见window_classification.json.gz；完整80条DB元数据见extended_db_metadata.csv。补齐方法与composition_meta_v1/code/meta_count.py:50–61一致：只查log元数据和MergedPointCloud时间范围；vehicle-day按固定的recording日期|veh编号定义（同原代码:42、133），并核对log.logfile等于分片文件stem。窗口track标识来自只取tokens的complete.json，SF另对agent_tokens核对；不读取轨迹位置。','']
for name,M in F['models'].items():
 R += [f'### {name} 分类与完整分组',f'994窗口：目标{M["target_windows"]}，N≤K {M["non_target_windows"]}；80recordings中目标来源{M["target_recordings"]}，仅N≤K来源{len(M["only_non_target_recordings"])}。','',
  '只有N≤K窗口的recordings：','\n'.join('- '+r for r in M['only_non_target_recordings']),'',
  f'完整连通分量{M["groups"]}；同vehicle-day关系0、共享轨迹标识关系0、同城闭区间重叠关系0、缺失时间fallback关系0。原目标recordings分组变更0，新增连边0。','',
  table(['城市','含目标组：参与拆分','无目标组：直接D'],[[c,v['groups_with_target'],v['groups_without_target_direct_D']] for c,v in M['groups_by_city'].items()]),'',
  '供体只计非ego且20帧均有效；以下N>K列与composition原计数逐项一致。去重口径沿用(recording,track token)，两窗口类别之间可重复，不把两边去重计数直接相加。','',
  table(['城市','类型','N>K实例','N≤K实例','N>K去重轨迹','N≤K去重轨迹'],[[c,t,M['donors']['instances']['target'][c][t],M['donors']['instances']['non_target'][c][t],M['donors']['unique_recording_plus_track']['target'][c][t],M['donors']['unique_recording_plus_track']['non_target'][c][t]] for c in M['groups_by_city'] for t in ['vehicle','pedestrian','bicycle']]),'']
R+=['### 完整时段核查','每模型994个窗口均核对实际20历史/30评价时间戳，共99,400个模型窗口帧引用（两模型同一994锚点，底层49,700个独立时间戳引用）。历史采样DB行偏移2,4,…,40；评价2,4,…,60，来源数据库20Hz、模型10Hz。代码出处nuplan_scenario.py:311–343、429–447，scenario_utils.py:4–31，nuplan_scenario_queries.py:403–447、494–555。','',
 '只取lidar_pc的token/time及ego_pose.token以核对关联存在，未取未来位置、速度、姿态或真值轨迹；没有调用scenario或原始state读取函数。缺失采样帧0、越界0、锚点不符0；有history_times的缓存与从实际时间戳生成的float32相对秒逐项一致。完整timestamp证据见all_window_timestamps.json.gz，逐窗范围见window_time_checks.csv。','',
 '## 收尾、隔离与修复记录',f'快照比对：{comparison["directories"]}个已登记既有目录、{comparison["entries"]}项文件/子目录的名称、大小、mtime_ns无变化。DB父目录只对queue白名单的80分片做stat，不枚举其他recordings。快照见snapshots_before/after.json.gz、snapshot_comparison.json。根目录顶层名称定位单列在00_directory_locator.json，未打开其中无关目录。','',
 '结束nvidia-smi（end_environment.json）仍无GPU进程，显存1MiB、利用率0%。结束free -g total1007、used44、free88、available949、swap0；df可用4,670,926,848字节。结束nproc因继承OMP_NUM_THREADS=1输出1，与起始未限线程时128不同。所有已启动SSH/Python及nvidia/df/free/nproc命令在wait/communicate后退出；PID与退出码记于执行日志。打包/复制后另做最终进程检查。','',
 '结果隔离：未打开gains.npz、features*.npz、evaluation/，未读h_run_v1/h_precount_v2或A输出；未访问封存/质量集、未下载任何原始数据；只复制本轮报告、计数、时间证据、代码。native.npz从未加载labels成员；complete.json对象只访问tokens，其余字段未访问、打印、保存。feature_index读取N/K等元数据；前置预览日志曾打印其文件SHA映射，未打开对应结果文件、未读取指标。','',
 '自身脚本修复：1）初次python3不在SSH PATH，退出127、未建远端目录；定位现有Miniconda后重跑成功。2）样本证据history_times字段最初误标为historical_timestamps_us，实际内容是距锚点相对秒；已改为history_relative_to_anchor_s，原日志保留并在此更正。3）收尾脚本误将Python包名写成/root/autodl-tmp/confirmation_experiment_v1/extract.py，FileNotFoundError退出；通过common.py:26–28明确sys.path后解析为嵌套包真实路径，读取与SHA已完成。4）报告脚本第一次通过Windows默认GBK标准输入发送中文，远端Python按UTF8解析失败；改为显式UTF8标准输入/输出后重跑。没有修改任何既有代码或数据。','',
 '## 未冻结事项与执行限制','A/B完成；C逐项排序完成但WF未保存原键，缓存键最大差无法给出；D模型输入地图清单完成，合法行驶方向未独立核验、无法把LANE与LANE_CONNECTOR分别计数；E仅建议；F完成。没有触发目录存在、空间不足、时间越界或F缺失元数据停止条件。','',
 '- 人工确认列4复用候选编号、列8按目标实际历史时间戳重算，尤其是采样间隔不同是否允许重采样。','- 人工决定低速身体heading与位移运动方向后续怎样使用；本轮保留身体heading，不推导替代。','- 人工决定没有可步行区域输入是否需要额外来源；不把查询但未入模的人行横道当作模型输入。','- 人工确认默认argsort并列规则、K差异、WF原缓存键不可得的限制。','- 人工决定地图三类线独立排序与信号灯未同步重排的关联问题是否需后续修复。','- 完整依赖无新连边、原分组无变化，时段无越界；仅记事实，不解读模型结果。','',
 '交付目录：服务器/root/autodl-tmp/column_list_v2/；本机指定outputs/column_list_v2/。大证据JSON仅压缩以控制几MB体积；column_list.json为普通JSON。复制后SHA核验另见delivery_verification.json。']
(out/'report.md').write_text('\n'.join(R),encoding='utf-8')
(out/'report.json').write_text(json.dumps(dict(status='finished_for_human_confirmation',columns_file='column_list.json',dependencies_file='dependencies.json',sample_file='sample_evidence.json',snapshot=comparison,limitations=['WF native has no saved dist2','legal lane travel direction not independently checked','composition allowed outputs contain no complete plan hash','H registration body not accessed'],no_model_forward=True,no_result_metrics_accessed=True,no_next_stage_started=True),ensure_ascii=False,indent=1))
print('REPORT_COMPLETE',json.dumps(dict(source_inputs=len(manifest),snapshot_directories=len(snap),snapshot_entries=comparison['entries'],unchanged=comparison['unchanged'],F=F['status'],files=[dict(name=p.name,bytes=p.stat().st_size) for p in sorted(out.iterdir()) if p.is_file()])))
