"""Report-only script: no fit, no checkpoint/threshold selection."""
from pathlib import Path
import json,numpy as np,csv,hashlib
ROOT=Path(__file__).resolve().parent;R=ROOT/'results'
def read(n):return json.loads((R/n).read_text())
def write(n,v):(R/n).write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf-8')
A=read('A.json');B=read('B.json');C=read('C.json');E=read('E.json');audit=read('final_audit.json');integrity=read('integrity.json')
assert audit['passed'] and integrity['passed']
summ=[]
for arm in ['R0','R-sham','R1']:
 for step in [50,100,250,500,1000]:
  rows=[r for r in B['per_event'] if r['arm']==arm and r['step']==step];by={}
  for r in rows:by.setdefault(r['scene_id'],[]).append(r)
  metrics={}
  for key in ['weighted_positive_BCE','recall_logit0','risk_rank_percentile_in_train_BTop1','margin_vs_safe_median','margin_vs_safe_max']:
   values=[np.mean([v[key] for v in rr if v[key] is not None]) for rr in by.values()];metrics[key]=float(np.mean(values)) if values else None
  summ.append(dict(arm=arm,step=step,independent_selected_cat_scenes=len(by),action_model_observations=len(rows),pooled_recall=float(np.mean([r['recall_logit0'] for r in rows])) if rows else None,**metrics))
case=[]
for sid in sorted({r['scene_id'] for r in C['cases']}):
 for kind in sorted({r['query_kind'] for r in C['cases'] if r['scene_id']==sid}):
  for arm in ['R0','R-sham','R1']:
   for layer in ['pre_LN184','learned_LN184','hidden32_SiLU','risk_logit']:
    for library in ['all_legal_actions','crossfit_BTop1']:
     rr=[r for r in C['cases'] if (r['scene_id'],r['query_kind'],r['arm'],r['layer'],r['library'])==(sid,kind,arm,layer,library)]
     if not rr:continue
     v=[r['distance_percentile_vs_safe_Top1'] for r in rr if r['distance_percentile_vs_safe_Top1'] is not None]
     rank=[r['scene_equal_risk_rank_percentile'] for r in rr if r['scene_equal_risk_rank_percentile'] is not None]
     case.append(dict(scene_id=sid,query_kind=kind,arm=arm,layer=layer,library=library,model_checkpoint_cases=len(rr),distance_percentile_median=float(np.median(v)) if v else None,distance_percentile_range=[float(min(v)),float(max(v))] if v else None,risk_percentile_median=float(np.median(rank)) if rank else None,neighbor_cat_fraction_mean=float(np.mean([r['neighbor_cat_fraction'] for r in rr if r['neighbor_cat_fraction'] is not None])),D_range=[min(r['query_D'] for r in rr),max(r['query_D'] for r in rr)]))
write('interpretation.json',dict(training_scene_equal_curves=summ,case_summaries=case,interpretation_scope='known_cases_only',no_protocol_changes=True))
nonconst=[r for r in A['matched'] if not r['constant']];directions=[r['unclipped']['cosine'] for r in A['controlled_gradients']]
text='# WF Risk Failure Attribution：A–C 缓存诊断\n\n'
text+='本轮只拆解实现、拟合/停止与覆盖/表示证据。冻结 B、184D、MLP、loss、D和原决策；未重训模型、未改阈值、未增加 feature。A/B在新服务器无卡 CPU 单线程审计（A另含同初始化的单步梯度/AdamW探针）；C在本机单线程对冻结模型做缓存推理，约276秒，无训练。D 新场景筛选等待 GPU，confirmation 保持封存。风险含义为 trajectory prediction ADE harm。\n\n'
text+='主要发现：R-sham并非实现退化；三组都能在1000 steps拟合既有训练危险Top1，但原risk停止准则较早停止，不能据此认定延长训练能改善OOF。两个B80实际危险案例表现不同：旧极端scene的pre-LN距离percentile约20.86%，既有新开发案例约93.33%（Top1参考库）；前者不支持简单的输入空间远距OOD解释，后者提示覆盖不足。危险邻域多数为非cat，且参考库独立危险支持稀少，尚不能证明184D不可分。\n\n'
text+='## A：R-sham 是否实现退化\n\n'
text+=f"比较 {len(A['matched'])} 个相同步数 R0/R-sham checkpoint 对，其中非constant {len(nonconst)} 对。非constant参数完全相同 {sum(r['parameters_bitwise_equal'] for r in nonconst)} 对，logits完全相同 {sum(r['logits_bitwise_equal'] for r in nonconst)} 对；最大logit差 {max(r['max_logit_difference'] for r in A['matched']):.6g}。\n\n"
text+=f"同初始化、同完整outer-train batch，只更换权重的 {len(A['controlled_gradients'])} 次对照：{A['different_gradients']} 次梯度不同；梯度方向余弦范围 [{min(directions):.6f},{max(directions):.6f}]；全部一次AdamW更新的参数差为正={all(r['one_AdamW_update_parameter_difference']>0 for r in A['controlled_gradients'])}。uniform-q和原R0 BCE reduction一致到float32误差。\n\n"
text+='WF 最终300个R0/R-sham decisions仍相同，原因是原五折主 operating point 均回退 B（risk rule=all），不是风险模型参数/分数没有变化。最大权重差 action 的 weight→BCE contribution→gradient→matched logit→locked threshold 路径在A.json中完整保留；它是训练动作的诊断，不冒充outer-test决策。\n\n'
text+='## B：拟合与停止是否错配\n\n'
text+='历史risk停止规则实际是 uniform scene-equal positive-weighted BCE；inner-val mean U用于B selector的checkpoint选择。本轮准确重放risk的BCE规则，同时额外计算固定logit0 veto下的validation U。这个U没有选模型或阈值；不能写成原来按U停止。\n\n'
text+='|arm|step|train危险Top1场景数|观测数|pooled logit0 recall|scene-equal BCE|scene-equal风险percentile|\n|---|---:|---:|---:|---:|---:|---:|\n'
for r in summ:
 text+=f"|{r['arm']}|{r['step']}|{r['independent_selected_cat_scenes']}|{r['action_model_observations']}|{r['pooled_recall']*100:.1f}%|{r['weighted_positive_BCE']:.5g}|{r['risk_rank_percentile_in_train_BTop1']:.2f}|\n"
text+='\n风险percentile越高=风险排序越危险，100最好；logit0 recall是训练诊断，不是部署recall。重复model/seed不增加独立scene数。\n\n'
for arm in ['R0','R-sham','R1']:
 rr=[r for r in B['nested'] if r['arm']==arm];has=[r for r in rr if any(p['train_cat_BCE'] is not None for p in r['curve'])]
 text+=f"- {arm}：20个原nested步骤全部重放；{len(has)}个选择域有selected-dangerous训练监督，其中{sum(r['cat_fit_continues_after_stop'] for r in has)}个在原停止后到1000仍改善危险子群train BCE。\n"
text+='\n若原停止后训练危险子群继续拟合，说明停止与子群拟合存在张力；不意味着1000 steps会改善OOF，也不意味着应替换已锁定checkpoint。不能仅因诊断U曲线局部最好就改变规则。每个危险scene、seed、domain、step的loss/rank/margins见B_events.csv。\n\n'
text+='## C：已知危险案例的覆盖与表示\n\n'
text+=f"已知query共{len(C['independent_query_scenes'])}个不同scene、{len(C['independent_query_recordings'])}个recording；{C['contexts']}个训练/策略域，{len(C['cases'])}行checkpoint×空间×参考库诊断。训练内、deep-heldout、原outer和既有定向development分开报告，不合并成新独立正例。\n\n"
text+='Euclidean grouped kNN取10个不同scene，每scene只有一个最近代表action；all-action库保留各scene全部legal swaps供搜索，Top1库只用独立cross-fitted B实际执行动作。排除query所有recordings和完全重复输入；safe anchor同样leave-scene-out，query库按预注册SHA移除一scene匹配大小。保留完整邻居D列表、scene/action/token映射、距离percentile和risk rank。\n\n'
text+='|scene / 域|arm|空间|参考库|distance percentile中位数|risk percentile中位数|邻居cat比例|\n|---|---|---|---|---:|---:|---:|\n'
for r in case:
 if r['query_kind'] not in ['outer_test_known_case','previous_development_case']:continue
 dp='NA' if r['distance_percentile_median'] is None else f"{r['distance_percentile_median']:.2f}"
 rp='NA' if r['risk_percentile_median'] is None else f"{r['risk_percentile_median']:.2f}"
 text+=f"|{r['scene_id']} / {r['query_kind']}|{r['arm']}|{r['layer']}|{r['library']}|{dp}|{rp}|{r['neighbor_cat_fraction_mean']:.3f}|\n"
text+='\n风险percentile这里越低=被判为越安全。各层只比较层内percentile，不比较跨层原始距离。输入邻居重叠只提示缺乏局部判别信号，不能证明184D不可分；高percentile提示低覆盖，不能单凭距离证明OOD。training query表示已经看过该scene，只用于拟合机制；outer/development用原实际selected checkpoint，未保存的连续outer checkpoints没有补训或伪造。constant fallback的hidden空间不能解释成学到的representation。\n\n'
text+='4个query scene中包含B20/B40代理策略的训练/heldout案例；原B80真正outer灾难案例只有1个，既有新development B80案例1个，不能把4个都当作部署危险正例。每个reference库的独立cat与selected-cat支持数在C.json内另列；缺少正例时不能强作可分性结论。\n\n'
text+='保守参考规则统一排除当前context所有query recordings，因此deep-train中的selected-cat参考支持可被规则主动移除；这不等于原训练集没有这些正例。训练案例的“远离safe”可以体现训练分离，不能当成训练分布外推失败证据。实际outer/development案例不在risk训练中，其距训练库的percentile才用于覆盖诊断。\n\n'
text+='跨CPU平台重放：原模型与输入逐字节一致。8个空间/参考库对照的邻居身份和风险排序相同，logit/距离最大误差低于2e−5；1个logit-distance percentile因浮点近似tie改变1.282个百分点，原始差异完整记录在PLATFORM_REPLAY.json。C主结果统一采用本机环境，不混用server计算的percentile。\n\n'
text+='## E：固定原100-scene指标\n\n|arm|mean U(mm)|双侧10% trimmed(mm)|worst5(mm)|cat/all|cat/executed|cat独立scene比例|mean D/J0|\n|---|---:|---:|---:|---:|---:|---:|---:|\n'
for r in E['metrics']:text+=f"|{r['arm']}|{r['mean_U']*1000:+.3f}|{r['bilateral10pct_trimmed_mean_U']*1000:+.3f}|{r['worst5_U']*1000:+.3f}|{r['cat_per_all_scene_policy_observations']*100:.2f}%|{r['cat_per_executed']*100:.2f}%|{r['unique_cat_scene_rate']*100:.2f}%|{r['mean_D_over_J0']:+.5f}|\n"
text+='\nmean/trimmed/worst-tail使用seed平均后scene等权。cat/all与cat/executed是scene-policy观测分母；另报去重危险scene比例。D/J0不作为新危险定义，J0<=0时NA。定向development案例不混入此表，也不用于估计自然分布风险。\n\n'
text+='## 审计与未完成阶段\n\n'
text+=f"冻结完整性通过：{integrity['read_files']}个读取来源hash保持不变，{integrity['fit_files_original_hash_verified']}个fit文件匹配原manifest，{integrity['model_snapshots_verified']}个模型snapshot原hash验证。原60个risk nested选择、fold/seed、query/reference recording隔离、confirmation零访问通过。\n\n"
text+='D未启动：保持原3个confirmation recordings封存；既有开发6scene中1个selected-dangerous仅用于案例诊断，没有变成训练监督。待GPU可用后需先冻结新有限development pool、顺序、事件去重与B15策略OR规则，再按5个独立危险scene/池耗尽/2026-11-15停止。5个仍只是资源节点，不能强迫给出总体规律或进入confirmation。\n\n'
text+='数据覆盖、拟合/停止、表示问题允许共存。A可验证实现，B可定位训练目标/停止张力，C只能给案例层面的覆盖与可分证据；本轮不提供因果独占结论，不调整方法。\n'
(ROOT/'实验结果.md').write_text(text,encoding='utf-8');print('REPORT_READY',flush=True)
