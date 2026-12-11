# -*- coding: utf-8 -*-
"""Validate aggregate/audit artifacts and format the registered final report; no scoring."""
import collections,datetime,hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent;A=P/'aggregate_results_supp04';SEEDS=(20261007,20261008)
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dt(s):return datetime.datetime.fromisoformat(s)
S={s:load(A/('summary_%d.json'%s)) for s in SEEDS}
I=load(A/'INPUT_SUMMARY.json');audit=load(A/'FINAL_AUDIT_SUPP04.json');binding=load(P/'RUNTIME_BINDINGS_SUPP04.json')
assert binding==load(A/'RUNTIME_BINDINGS.json')==audit['runtime_hashes']
assert all(audit['protected_artifacts_unchanged'].values())
assert not any(x['is_this_worker'] for x in audit['processes'])
assert not any(x['is_this_controller'] for x in audit['controllers'])
assert not list(A.glob('STOP_*'))
assert I['final_windows']==5949 and I['excluded_windows']==5 and I['annotated_windows']==5927
assert sha(A/'INPUT_SUMMARY.json')==load(A/'DONE_inputs_shared')['summary_sha256']
assert S[SEEDS[0]]['stats']['resampling']==S[SEEDS[1]]['stats']['resampling']
assert S[SEEDS[0]]['stats']['CV']==S[SEEDS[1]]['stats']['CV']
verified=[];remote_only=[]
for p in A.glob('DONE_*'):
    for name,want in load(p).get('artifacts',{}).items():
        if (A/name).is_file():assert sha(A/name)==want;verified.append(name)
        else:remote_only.append(name)
for name in ['cl197_runtime.py','seed_worker.py','score_and_analyze.py','statistics_core.py']:
    assert sha(P/name)==binding[name]
expected_stops={1:'3e69fc611dc0deafc5c66a693300785d2f4c3caa83bdadca25df9f0521764dba',
                2:'2133154763509a6ce300f5a82f66caadff2b90fdacbbc38f8bee05338d96a416',
                3:'b90f50afe2121d33e8e69f83b1e50187fd7a4565d70879cbdf0bf63f0785e536'}
for n,want in expected_stops.items():assert sha(P/('REPORT_CL197_STOP_%02d.md'%n))==want
access={};indices={}
for seed in SEEDS:
    access[seed]=[json.loads(x) for x in (A/('WOMD_TRUTH_ACCESS_%d.jsonl'%seed)).read_text(encoding='utf-8').splitlines()]
    indices[seed]=collections.Counter(x['window_index'] for x in access[seed])
    assert all(x['seed']==seed for x in access[seed])
    assert all(dt(x['time'])>dt(load(A/'DONE_all_ledger_shared')['time']) for x in access[seed])
    assert all(dt(x['time'])<=dt(load(A/('DONE_score_%d'%seed))['time']) for x in access[seed])
    c=S[seed]['counts'];assert c['windows']==5949 and c['annotated']==5927 and c['cv_unavailable']==0
    assert S[seed]['domain_diagnostic_pass']==(S[seed]['stats']['model_minus_CV']['ci95'][1]<0)
    assert S[seed]['domain_diagnostic_pass']
    assert audit['seeds'][str(seed)]['score_complete_chunks']==5949
    assert audit['seeds'][str(seed)]['ledger_complete_chunks']==5949
assert len(access[20261007])==5950 and len(access[20261008])==5949
assert indices[20261007][0]==2 and indices[20261008][0]==1
assert indices[20261007]-collections.Counter({0:1})==indices[20261008]
assert len(indices[20261008])==5949 and set(indices[20261008].values())=={1}
assert (A/'WOMD_TRUTH_ACCESS_20261007.jsonl').read_bytes().startswith((P/'aggregate_results/WOMD_TRUTH_ACCESS_20261007.jsonl').read_bytes())
new_launch=[load(q) for q in A.glob('LAUNCH_*_resume_*.json')]
assert len(new_launch)==4 and {x['stage'] for x in new_launch}=={'score','stats'} and all(x['gpu'] is None for x in new_launch)
for seed in SEEDS:
    for side in ['in','out']:
        m=S[seed]['stats']['label_'+side+'_matched']
        assert m['n']>=150 and m['mean']<.55 and m['ci95'][1]>.53
validation=dict(runtime_hashes_match=True,protected_artifacts_unchanged=True,all_processes_exited=True,
    local_done_artifacts_verified=sorted(set(verified)),remote_only_done_artifacts=sorted(set(remote_only)),
    shared_bootstrap_indices=True,shared_CV_results=True,truth_access_counts={str(s):len(access[s]) for s in SEEDS},
    failed_read_duplicates=1,unique_scored_windows_each=5949,no_forward_on_resume=True,original_stop_reports_unchanged=True)
with (P/'VALIDATION_FINAL_CL197.json').open('x',encoding='utf-8') as f:json.dump(validation,f,indent=2)

def fmt(x):return '不可定义' if x is None else '%.9g'%x
def metric(seed,key,median=False):
    m=S[seed]['stats'][key];v=m.get('median') if median else m.get('mean',m.get('value'))
    ci=m.get('median_ci95') if median else m.get('ci95')
    return fmt(v)+((' ['+', '.join(map(fmt,ci))+']') if ci is not None else '')+'；n='+str(m['n'])
def table(spec):
    rows=['| 量 | 20261007：值 [95% CI]；n | 20261008：值 [95% CI]；n |','|---|---|---|']
    for name,key,median in spec:rows.append('| '+name+' | '+' | '.join(metric(s,key,median) for s in SEEDS)+' |')
    return '\n'.join(rows)+'\n'

report='''# CL197 WOMD 探路第二阶段最终报告

完成日期：2026-11-15（Asia/Taipei）。最终状态：两颗种子的评分与统计完成，DONE_run_shared已生成，无新STOP。最终分析集合 **5,949窗口**，其中有标注 **5,927窗口**。两颗种子均通过域外诊断。换入、换出两侧各两颗种子的标注信号等级均为 **无法判断**；决定二对应“可用窗口≥150、其余”行，即“探索性”。本文只报告登记量与判读线落点，不作训练投入结论。

## 1. 绑定、集合与核对

执行主派发及补充01–04。判读规则SHA `dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8`；CL196报告SHA `ac6088c98c446e424002223828bf2a4bfd4da117b69b9c5c3ec44707d89cd27e`；原windows.jsonl SHA `2dc8724f422dad61a50ac636c1284bd5af87d0a072b9047ac8ec8384eaa8f544`。两颗权重SHA分别为 `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645`、`2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381`。

原5,954窗口中，按补充03在输入阶段排除5个空地图掩码IndexError，剩余 **5,949**；5≤59。异常均为绑定common_utils.py第197行、find_true_segments调用栈内的 `index 0 is out of bounds for axis 0 with size 0`。未补地图，未改变原生处理。排除不依据预测误差。排除日志留在241；SHA `30f566067d45a02d0356617d875b88dbc293177c71270de96421880cb6aee43d`。全部第二阶段分母、标注分析和重抽均排除这5窗，仍使用原始零起始窗口序号构造随机流。

绑定base_dataset.py SHA `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`：上游批量处理第124–129行将preprocess/process/postprocess包在try中，第131行原文 `except Exception as e:`，第135行原文 `if output is None: continue`。本次允许的排除与其跳过失败场景的方向一致，但捕获严格限于补充03指定异常。

| 核对 | 20261007 | 20261008 |
|---|---:|---:|
| S0与原生输出/collate逐位一致（共享输入） | 5,949/5,949 | 5,949/5,949 |
| Track.id与槽位一致（共享输入） | 5,949/5,949 | 5,949/5,949 |
| 删除后放回原槽位逐位复原（共享输入） | 78,996/78,996次 | 78,996/78,996次 |
| 同一S0重复前向窗口数 | 5,949 | 5,949 |
| 轨迹xy最大差；门限≤1e-5m | 0m | 0m |
| 模态分数最大差；门限≤1e-6 | 0 | 0 |
| Top-1不一致数；要求0 | 0 | 0 |

L=0为902窗，L≥2为4,932窗，L≥32为2,061窗；有标注且可做全表拟合为4,915窗。无标注22窗只退出标注分析。全表零变异、留出不可做、留出分母为0均为0窗。历史有效帧三分位切点20、21，前向前固定；三个层分别为<20、[20,21)、≥21。

## 2. 定义与区间

自车Top-1 ADE使用场景帧21–50，单位mm，Top-1并列取原工具规定槽位；按场景等权。H为最优替换H_swap，含不动作、下限0；Hdel为原CL152的policy-legal最优删除，L=0时0；W为最坏替换损失，L=0时0。Hcomb为原CL152合并删除/替换的量，仅并列，不进入任何判读线。随机替换对所有合法(o,i)均匀；边界替换按原CL152识别，有当前距离定义的窗口n=4,754，其余不以0补入。

H/E为总体均值之比。收益最高5%按H排序、取ceil(0.05×5,949)=298窗。95%区间采用PCG64(20261114)、2,000次场景重抽的2.5%与97.5%分位数；两颗种子及配对差共用同一批完整集合重抽索引。有缺失量时，在每次抽样内仅对该量有定义的场景求均值。各表的n逐量列出。

全表拟合与单元格留出预测复用原CL172最小二乘。每窗留出20%单元格（向下取整、至少1个），保证每行每列有训练单元，最多重抽100次；使用SeedSequence([20261114,197,原始窗口序号])。R²中位数与四分位单列。

候选数对齐限L≥32：D为最优删除；U1为每候选取max_o后对全部候选等权均值；U32为100次无放回抽32候选后的最优替换均值，SeedSequence([20261114,155,原始窗口序号,32])；Uall为全候选最优替换。不含弃权允许负值，含弃权版本单列；相邻差在同一批重抽上计算。

顺序对照为取出每个占用槽位o、其余压紧，再把同一个对象放到最后占用槽；分别报告每窗动作均值、绝对值均值、每窗最大值的场景均值。

## 3.1 域外诊断

'''
report+=table([('模型−常速度配对ADE（mm）','model_minus_CV',False),('常速度ADE（mm）','CV',False),
               ('模型原生ADE E（mm）','E',False),('WOMD E / nuPlan开发集E','E_over_nuPlan',False)])
report+='''
两颗配对差的95%区间上界均<0，**均通过**。nuPlan分母分别为324.95481599264366、316.0639528117274mm；误差比值不设判读线。

## 3.2 误差、结构与候选数

'''
report+=table([('H（mm）','H',False),('H/E','H_over_E',False),('Hdel（mm）','Hdel',False),('W（mm）','W',False),
               ('均匀随机替换收益（mm）','random_swap',False),('边界替换收益（mm）','boundary',False),
               ('H中位数（mm）','H',True),('收益最高5%的H总量份额','top_5pct_H_share',False),
               ('Hcomb（mm；不进判读线）','Hcomb',False),('Hcomb/E（不进判读线）','Hcomb_over_E',False),
               ('全表R²中位数','R2',True),('全表R²>0.9占比','R2_above_09',False),
               ('交互残差RMS（mm）','interaction_rms',False),('仅换出项RMSE（mm）','row_only_rmse',False),
               ('仅换入项RMSE（mm）','col_only_rmse',False),('留出预测R²中位数','holdout_R2',True)])
report+='\n| R²四分位 | 20261007：Q1 / Q3 | 20261008：Q1 / Q3 |\n|---|---|---|\n'
for key in ['R2','holdout_R2']:
    report+='| '+key+' | '+' | '.join(fmt(S[s]['stats'][key]['q25'])+' / '+fmt(S[s]['stats'][key]['q75']) for s in SEEDS)+' |\n'
report+='\n候选数对齐主表（不含弃权）：\n\n'
report+=table([(key+'（mm）','alignment_raw_'+key,False) for key in ['D','U1','U32','Uall','U1_minus_D','U32_minus_U1','Uall_minus_U32']])
report+='\n含弃权版本及全部区间在附表A逐项列出。顺序对照与删除、替换并列：\n\n'
report+=table([(name,key,False) for name,key in [('顺序动作收益均值（mm）','order_mean'),('顺序动作绝对收益均值（mm）','order_absolute_mean'),
    ('每窗最大顺序收益（mm）','order_max'),('最优删除Hdel（mm）','Hdel'),('最优替换H（mm）','H')]])
report+='''
## 3.3 标注对照与信号等级

只称“被标注者选中/未被选中”。标注设计口径为20秒内任意时刻、五人并集、无显式负标签；实际文件沿CL196绑定的全部现有labeler_results取并集，不补足或抽取五人（发布记录中存在4/5/6/7份结果）。按发布scenario_id关联本次91帧短场景，不重建20秒父段。两侧分母不同，不互相比较。

换入主量为所选截断外候选效应高于未选候选的配对概率；换出主量为未选上下文对象效应高于所选对象的概率，并列记0.5；先窗内全部跨类对子平均，再场景等权。距离匹配为每个所选对象匹配同集合最近距离名次的未选对象，等距取前名次。全部标注量限有标注且L≥2的窗口；配对概率另排除该比较中缺乏两类对象的窗口，端点与所选率按各自定义的集合计数。类型层只比较同类型对子。

'''
report+=table([(name,'label_'+side+'_'+key,False) for side,side_name in [('in','换入'),('out','换出')]
    for name,key in [(side_name+'主量','main'),(side_name+'距离匹配主量','matched'),(side_name+'绝对效应主量','absolute'),
                     (side_name+'绝对效应匹配主量','absolute_matched'),(side_name+'200次置换主量','permutation')]])
report+='''
| 侧/种子 | 可用窗口 | 正面线（下界>0.5且点值≥0.55） | 无信号线（全区间在[0.47,0.53]） | 登记信号等级 |
|---|---:|---|---|---|
'''
for side in ['in','out']:
    for seed in SEEDS:
        m=S[seed]['stats']['label_'+side+'_matched']
        report+=f"| {'换入' if side=='in' else '换出'}/{seed} | {m['n']} | 点值{fmt(m['mean'])}<0.55，不满足 | 上界{fmt(m['ci95'][1])}>0.53，不满足 | 无法判断 |\n"
report+='''
四组均已因点值<0.55未满足正面条件；不把绝对效应对照改写为“换入有益”。绝对效应只按登记主量列数，不新增两尾阈值。均匀基线、负距离名次基线、最近换入/最远换出端点基线、类型与历史分层、符号对照、置换、端点命中率及命中差均见附表A。置换采用SeedSequence([20261114,1973,原始窗口序号])、每窗200次。

均匀基线：换入使用所选率；换出使用1−所选率。附表A同时保留两侧原始所选率。命中差分别在其非弃权窗口计算，不用全部窗口基线均值代替窗口内差。标注拟合集合内，替换弃权为0/1窗，删除弃权70/63窗（种子20261007/20261008）；弃权不进对应命中差。

两颗种子的均匀基线相同：换入0.0399821041 [0.0381700679, 0.0418655468]；换出0.720316814 [0.71588744, 0.724822239]；各n=4,915。换出区间由所选率区间作1−x的端点反序变换。

可用窗口<150的层均标“无法判断”：换入骑行者25、换出骑行者36、换入历史中层97、换出历史中层35。不合并缺乏共同支持的层。

## 4. 判读线逐条落点

| 决定一条款 | 数字/核对 | 所在线侧 |
|---|---|---|
| 停1：S0-4截断率<20% | 第一阶段5,051/5,954=84.8337%；第二阶段保留集合5,047/5,949 | 均≥20%，未触发 |
| 停2：第一阶段流程/版本问题未解决 | CL196转换失败0，ID对接30,477/30,477；本次原生失败5窗按补充03排除，评分接口按补充04修正并完成 | 无未解决的第一阶段流程/版本停止项 |
| 停3：两颗通过诊断且H/E区间上界都<1% | 两颗通过；上界分别14.4785584%、16.1474537% | 均>1%，未触发 |
| 须先排查1：通过诊断且R²中位数<0.5 | 0.990503737 / 0.988238867 | 均≥0.5，未触发 |
| 须先排查2：实现对照不一致 | 四项登记核对均通过；顺序对照量见3.2 | 四项在规定门限内；顺序量未登记额外二值门限，不增设 |

WOMD H/E点值13.7950256%、15.3910299%，与规则所列nuPlan约20%、22%并列。按“其余情况”条款不以H大小作投入结论；训练比例/投入不在本次执行中决定。

| 决定二 | 适用行 | 落点 |
|---|---|---|
| 换入 | 可用窗口2,507≥150；两颗均通过诊断；信号等级均“无法判断”，属“其余” | 探索性 |
| 换出 | 可用窗口4,770≥150；两颗均通过诊断；信号等级均“无法判断”，属“其余” | 探索性 |

未落入“两颗都正面”或“两颗都无信号”行；不记为一次有效的未见信号。

## 5. 补充04接口修正与续跑审计

补充04 SHA `c313a5cf5940c89b93891632692f0a86ab90b9b2f44e1e520847460db96af390`；批准补丁SHA `381a3f3fc4d00c1f789cbd95e8a3e8726bdbf6621df41ed2f89a3f8863a03a6a`。只改score_and_analyze.py：

新增第53行（原来无该行）：
```python
m30=np.asarray(mask)[:30]
```
原第59行 → 新第60行：
```python
cv=ES.ade(ref['cv'],np.asarray(gt,dtype=float),mask) if ref['available'] else None
cv=ES.ade(ref['cv'],np.asarray(gt,dtype=float),m30) if ref['available'] else None
```
原第60行 → 新第61行：
```python
order_ade=[ES.multimodal_metrics(tr,pr,gt,mask)['top1_ade'] for tr,pr in zip(order_traj,order_probs)]
order_ade=[ES.multimodal_metrics(tr,pr,gt,m30)['top1_ade'] for tr,pr in zip(order_traj,order_probs)]
```
另一处ES.RP.references原第58行、新第59行，传的是21帧历史掩码，保持原行。逐行及AST审计确认全部ES调用仅这三处。SC.score_window、CL152及其他计算代码均未改。

合成测试直接提取修补后包装器的实际AST调用语句，使用60帧未来gt/mask及21帧历史，三处ES调用全部执行；两种第31帧以后取值/掩码均不影响前30帧结果，也不再抛掩码长度异常。未打开WOMD文件、未运行模型。见TEST_SUPP04_WRAPPER_INTERFACES.log和SUPP04_INTERFACE_AUDIT.json。

评分源文件SHA从 `74f52184a17ec50ddc1a2c118cf0538223238c63a97dbd50271452fbe305d05c` 改为 `6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589`。其余9个运行文件SHA不变。部署前、部署后、最终回收时均与RUNTIME_BINDINGS_SUPP04.json一致。

09:11:16将STOP_worker_20261007、STOP_controller_shared移入stage1/stop03_archive；保留原字节及SHA，旧评分源文件与绑定清单一并归档。总控PID3669986用既有DONE跳过所有gate和ledger，从种子20261007窗口0重做未落盘评分，再做20261008与统计。没有重新模型前向。输入续跑1次（补充03），评分续跑1次（补充04），前向断点续跑0次。

评分取用未来真值 **11,899次，其中1次属于停止前的失败读取**：20261007共5,950次（窗口0两次），20261008共5,949次。两颗各有5,949个完整评分块；失败读取未增加分析窗口。输入阶段整场景反序列化5,955次（485次事后补记＋5,470次进程日志），立即清除未来帧，按补充03不计为评分取用；累计含未来字段场景反序列化 **17,854次**。每次评分读取均在两份账本完成后，访问记录先写并fsync。完整原始日志按字节附入WOMD_TRUTH_ACCESS_LOG.md；历史失败记录和旧披露保留，重复展示不重复计数。

## 6. 动作、耗时、GPU与磁盘

每颗种子：原生5,949＋删除78,996＋替换2,323,622＋顺序78,996＝ **2,487,563动作**；两颗 **4,975,126动作**。重复前向门另23,796个S0样本，不在账本动作总数内。前向前已报告按CL165/CL167速度折算的每颗前向2232.282179秒、评分434.864947秒；以下为本次实测。

| 用时（秒） | 20261007 | 20261008 |
|---|---:|---:|
'''
for name,values in [
    ('重复前向门',[load(A/('DONE_gate_%d'%s))['elapsed_s'] for s in SEEDS]),
    ('账本前向与身份检查',[load(A/('ledger_%d/SUMMARY.json'%s))['forward_and_identity_seconds'] for s in SEEDS]),
    ('账本阶段总用时',[load(A/('ledger_%d/SUMMARY.json'%s))['elapsed_s'] for s in SEEDS]),
    ('本次成功评分阶段',[load(A/('DONE_score_%d'%s))['elapsed_s'] for s in SEEDS]),
    ('统计阶段',[load(A/('DONE_stats_%d'%s))['elapsed_s'] for s in SEEDS])]:
    report+='| '+name+' | '+' | '.join(fmt(v) for v in values)+' |\n'
report+='''
前向均在RTX5090 GPU0顺序运行，highest、确定性算法、批大小上限128、批次不跨窗口。两颗账本分别于01:53:12、02:31:58完成。评分与统计为CPU独立进程，CUDA_VISIBLE_DEVICES为空。

| 阶段/种子 | PID | GPU | 启动时空闲MiB | 同卡计算进程PID/占用MiB |
|---|---:|---|---:|---|
'''
for stage in ['gate','ledger']:
    for s in SEEDS:
        d=load(A/('LAUNCH_%d_%s.json'%(s,stage)))
        peers='；'.join('/'.join(x.strip() for x in line.split(',')[1:]) for line in d['same_gpu_processes'])
        report+=f"| {stage}/{s} | {d['pid']} | {d['gpu']} | {d['free_mib']} | {peers} |\n"
for d in sorted(new_launch,key=lambda x:x['time']):
    report+=f"| {d['stage']}/{d['seed']} | {d['pid']} | CPU | — | — |\n"
report+='''
补充03继续前stage1占用370,839,552B；484窗缓存370,663,424B，平均765,833.520661B/窗，按5,954外推4,559,772,782.016529B。先前空闲下降60,018,941,952B中，本任务当时全部占用仅370,839,552B，其余未归因于本任务。

前向前空闲274,097,516,544B，估算两份完整账本36,631,852,738B，加10GB评分/统计预留后余227,465,663,806B，因此保留full格式：每动作6模态、60帧5参数及模态分数/身份。未使用xy30降容，未删缓存。
'''
report+=f"\n最终10:22:02，stage1占用{audit['stage1_du_bytes']:,}B，/mnt/evo剩余{audit['free_bytes']:,}B，未触发50GB线。所有任务工作进程与总控已退出。\n"
report+='''
长阶段均脱离SSH运行。按用户更新，启动后10分钟检查，稳定后每小时检查。本次09:21确认评分进度，10:21确认DONE_run_shared。此前03:04曾SSH超时，仅尝试一次VPN重连成功；远端进程未因此重启。没有连接243、训练、调参、增添分片或按误差筛选。

## 7. 交付与复核

最终运行源文件SHA、受保护输入/账本索引/完成标记、共享重抽索引、两颗共同CV结果、完整评分数、未来访问记录数与阶段时间顺序均核对。全部本机可得DONE引用文件SHA通过；账本INDEX/HEADER的原SHA也经远端最终审计确认未变。逐窗和逐动作数值、轨迹与对象明细留在241，不外传。复核清单见VALIDATION_FINAL_CL197.json。停止报告01–03 SHA保持不变。

本报告、WRAPPER_BINDING.md、全部脚本、WOMD_TRUTH_ACCESS_LOG.md、aggregate_results_supp04聚合/审计证据、测试日志与SHA清单一并交付。探路不与WOMD官方榜单比较，不作为WOMD训练模型的复现结论；20分片仍按登记视为已看过。

## 附表A：全部聚合量、可用窗口数、区间及中位数/四分位

以下是已存聚合JSON的完整排版，未重新计算场景分数、拟合或重抽。Hdelall仅附录并列；计数字段annotated_fit_*均限定有标注且L≥2的集合，swap/deletion_abstention为相应全集弃权数。history_1/2/3对应<20、[20,21)、≥21帧。

均值/比值表均附95%区间。中位数表中E、H、Hdel、W、R²及留出R²附中位数区间；其余附加中位数与四分位为点值，未另行计算区间。

'''
numbers=(P/'NUMERIC_TABLES_CL197.md').read_text(encoding='utf-8').split('\n',1)[1]
report+=numbers
with (P/'REPORT_CL197.md').open('x',encoding='utf-8',newline='\n') as f:f.write(report)

with (P/'WOMD_TRUTH_ACCESS_LOG.md').open('ab') as f:
    f.write(('\n\n## 补充04完成后的累计评分记录\n\n评分取用共11,899次，其中1次属于停止前的失败读取。以下两文件为累计全量原始记录；前文保留的失败读取是同一记录的历史展示，不重复计数。输入反序列化5,955次不变，累计含未来字段反序列化17,854次。\n').encode('utf-8'))
    for seed in SEEDS:
        name='WOMD_TRUTH_ACCESS_%d.jsonl'%seed
        f.write(('\n### '+name+'（累计）\n\nSHA-256：`'+sha(A/name)+'`。\n\n```jsonl\n').encode('utf-8'))
        f.write((A/name).read_bytes());f.write(b'```\n')
with (P/'WRAPPER_BINDING.md').open('a',encoding='utf-8') as f:
    f.write('\n补充04最终状态：09:38:54完成全部评分/统计；运行绑定RUNTIME_BINDINGS_SUPP04.json，评分源SHA6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589，其余9源不变。最终缓存/账本索引/DONE哈希未变，无新增前向；两颗各5949完整评分块。评分取用11899次，含原失败1次；总含未来字段反序列化17854次。全部进程已退出，详细数字及逐条判读见REPORT_CL197.md。\n')
print('Final validation and report complete; shared bootstrap SHA:',S[SEEDS[0]]['stats']['resampling']['indices_sha256'])
print('Report SHA-256:',sha(P/'REPORT_CL197.md'))
