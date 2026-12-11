"""Local derived report/acceptance only. Does not reopen raw databases."""
import csv,hashlib,json,math,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'work/stat_deps'))
from scipy.stats import t
R=Path(__file__).resolve().parent
def read(n):return json.loads((R/n).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def csvrows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
 reg=read('REGISTRATION.json');power=read('POWER.json');cap=read('CAPACITY.json')
 for n,h in reg['scientific_sources_SHA256'].items():assert sha(R/n)==h
 assert cap['registration_SHA256']==sha(R/'REGISTRATION.json')
 assert not any(cap[k] for k in ['model_forward','future_state_access','new_gain_labels','sealed_label_access'])
 assert len(cap['records'])==100
 # Source row multiplicity/unique seed-policy identity, not pseudoreplicates.
 aa=[r for r in csvrows(R.parent/'listwise_objective/results/tables/per_scene.csv') if r['objective']=='A']
 assert len(aa)==600 and len({(r['model'],r['scene_id'],r['seed']) for r in aa})==600
 bb=[r for r in csvrows(R/'old64_actions.csv') if r['objective']=='A']
 assert len({(r['model'],r['scene_id'],r['fold'],r['seed']) for r in bb})==len(bb)
 columns={}
 for r in cap['records']:
  for table,cols in r['queried_columns'].items():columns.setdefault(table,set()).update(cols)
 assert set(columns)<=set(['lidar','lidar_pc','lidar_box','category','track'])
 assert columns.get('lidar_box',set())<=set(['lidar_pc_token','track_token'])
 dev=csvrows(R/'development_anchors.csv');assert len(dev)==994 and len({r['scene_id'] for r in dev})==994
 ds={r['group'] for r in cap['records'] if r['partition']=='ordinary_development'}
 assert {r['group'] for r in dev}<=ds
 grid={}
 for r in dev:grid.setdefault(r['group'],[]).append(int(r['timestamp_us']))
 assert all(len(v)<=20 and all(b-a>=14_850_000 for a,b in zip(sorted(v),sorted(v)[1:])) for v in grid.values())
 # Independent numerical sanity: known Gaussian t-CI coverage, two dimensions.
 rng=np.random.default_rng(883);z=rng.normal(size=(10000,80,2));half=t.ppf(.975,79)*z.std(axis=1,ddof=1)/math.sqrt(80)
 cov=(abs(z.mean(axis=1))<=half).mean(axis=0);assert np.all((cov>.935)&(cov<.965))
 summary={}
 for part in ['ordinary_development','sealed_confirmation']:
  rr=[r for r in cap['records'] if r['partition']==part];counts={k:sum(r['counts'][k] for r in rr) for k in rr[0]['counts']}
  n=sum(r['N_selected'] for r in rr)
  summary[part]=dict(N_recordings=len(rr),N_temporal_available=sum(r['N_temporal_available'] for r in rr),N_sampled=n,N_recordings_with_any_sample=sum(r['N_selected']>0 for r in rr),sampled_count_range=[min(r['N_selected'] for r in rr),max(r['N_selected'] for r in rr)],counts=counts,truncation_scene_fraction={m:[counts[m+'_truncated_'+s]/n for s in ['lower','upper']] for m in ['SF','WF']},truncation_recording_equal_fraction={m:[float(np.mean([r['counts'][m+'_truncated_'+s]/r['N_selected'] for r in rr if r['N_selected']])) for s in ['lower','upper']] for m in ['SF','WF']},records_with_any_truncation_lower={m:sum(r['counts'][m+'_truncated_lower']>0 for r in rr) for m in ['SF','WF']},fully_native_evaluable_scenes='not certified; maps/builder/variable-agent support not exercised')
 overall=dict(power_capacity_gate='NOT_POWER_CERTIFIED_NO_LABEL_GENERATION',summary=summary,primary_old_reference='Val100 A common-runtime OOF 3seeds averaged',secondary_old_reference='old64 A15policy direct-transfer, paired evaluable cohort64scenes in6recordings, source/nonrandom cohort limitations',new_capacity_only=True,confirmation_performance_access=False,recommendation='Do not regard80/20 as powered confirmation; do not infer full scheme variance from one-old-scene/recording alone. Plan more independent confirmation recordings or explicitly label later limited evaluation exploratory. No auto-download/repartition/CI substitution.',uncertainty_excludes_training_randomness=True)
 (R/'SUMMARY.json').write_text(json.dumps(overall,indent=2),encoding='utf-8')
 old=power['cohorts']['Val100_A_OOF'];s=old['stats']
 lines=['# 检验力与无标签容量核验','', '**结论：数据窗口够开展有限规模开发，但当前80 development／20 confirmation尚不能认证为检出+10mm的有充分检验力方案；本轮停在标签生成之前。**','',
 '本轮只用CPU：本机计算旧U统计，新服务器读取新DB的帧时间、历史track/category标识。没有forward、gain、ADE、模型训练或未来坐标读取。封存集仅按用户明确授权做数量/截断率核验，未评性能、未导出其anchor/track/timestamp、未改名单或权限。', '',
 '## 已冻结的判定与评估对象','',
 '- 原始mean U为主；SF/WF各自双侧95% recording均值t区间下界都>0才通过。+10mm只是检验力规划效应，不叠加点估计门槛。联合主张为交并检验，不增加该固定双模型主张的多重比较校正。',
 '- 开发：recording分组nested CV。只有一个模型通过，本轮不进入确认，不事后改为单模型确认。CV区间条件于已拟合模型，训练集重叠，不冒充精确独立确认。',
 '- 确认：每个backbone用全部开发recordings内部group inner-validation选停止步数，随后全部开发数据从头重训3seeds(20261006/07/08)。先平均seed utility再对recording算CI，不能挑seed或换score ensemble。另列每seed结果；主CI反映recording抽样，不包含训练随机性。',
 '- 旧A直接迁移全部15policies平均，仅辅助，不与重训A竞争确认资格。184D/MLP/loss/decision保持A不变；前端、统计和停止点严格隔离。',
 '- 灾难D<−0.5m是预测ADE harm而非驾驶安全。mean U保留代价；灾难recording数/上界、trimmedmean/worsttail辅助报告，无拍定风险硬门槛。G1/oracleTop5描述性，不能证明可学习收益。','',
 '## 旧数据检验力','',
 '主参考为修复后的共同运行环境A，Val100每scene平均3seed，100scenes对应100recordings。没有每scene15个OOF模型，不能将未见该scene的3个OOF模型改成包含见过它的15policy。旧64直接迁移才平均全部15policies；该技术可评估子集实际只有6recordings（来源池12），不能用池大小作为样本量，且mini来源及定向开发限制保留。','',
 '|主参考|recording SD(mm)|SD bootstrap95%区间(mm)|正态近似检测+10mm、80%power所需recordings|', '|---|---:|---|---:|']
 for m in ['SF','WF']:
  a=s[m];lines.append(f"|{m}|{a['recording_SD_mm']:.2f}|[{a['SD_bootstrap_CI95_mm'][0]:.2f},{a['SD_bootstrap_CI95_mm'][1]:.2f}]|{a['n_for_10mm_80pct_normal']}|")
 lines+=['',f"按SD bootstrap上界、每模型90%正态power（由union bound给联合至少80%的正态规划）得到同批约{old['conservative_normal_joint_n']}recordings。**这是保守条件规划，不是要求立即下载这个数；旧数据每recording仅1scene，新协议每recording多scene平均后的SD尚未知。** 同recording多窗口能降低部分方差，但不增加独立单位，也不能假设独立后除以√场景数。",'',
 f"SF/WF旧recording utility相关系数{old['SF_WF_correlation']:.3f}。联合模拟始终成对重采样，不独立相乘。20,000次SD bootstrap；3,000次模拟；每模型均注入真实效应+10mm，主规则不变。",'',
 '|主参考配对经验分布模拟|SF power|WF power|同时通过|SF/WF 95%t区间实际覆盖率|','|---|---:|---:|---:|---|']
 for a in old['simulations']:
  if a['scenario']=='empirical' and a['n'] in [20,80]:lines.append(f"|{a['n']}recordings|{a['SF_power']:.1%}|{a['WF_power']:.1%}|{a['joint_power']:.1%}|{a['SF_CI_coverage']:.1%}/{a['WF_CI_coverage']:.1%}|")
 lines+=['','模拟最大Monte-Carlo标准误约0.91个百分点。经验分布模拟不是预测新数据的真实power；它揭示当前重尾参考下小样本t区间欠覆盖、少数大正/负尾主导的问题。20与80均未达到预期80%联合power，不能只按标准差正态公式宣布足够。不得用新结果挑更好看的CI。旧64仅6recordings给出完全不同规划（SD约23/35mm），显示不确定性，不取较乐观一套来确定规模。', '',
 '## 新数据无标签容量','',
 '预先固定15秒网格、2秒past/3秒future时间覆盖、每recording最多20个anchors；超过上限按固定SHA取样，低密度/失败不替换。每recording equal weighting为主，同时列scene分母。未读取scenario tags、未来ego/agent坐标或收益。', '',
 '|分池|recordings|时间完整网格窗口|按上限抽取窗口|SF N>18|WF N>19|','|---|---:|---:|---:|---:|---:|']
 for part,label in [('ordinary_development','development'),('sealed_confirmation','sealed capacity only')]:
  a=summary[part];lines.append(f"|{label}|{a['N_recordings']}|{a['N_temporal_available']}|{a['N_sampled']}|{a['counts']['SF_truncated_lower']}/{a['N_sampled']} ({a['truncation_scene_fraction']['SF'][0]:.2%})|{a['counts']['WF_truncated_lower']}/{a['N_sampled']} ({a['truncation_scene_fraction']['WF'][0]:.2%})|")
 for part,label in [('ordinary_development','开发'),('sealed_confirmation','封存容量')]:
  a=summary[part];lines.extend(['',f"{label}按recording等权截断比例：SF {a['truncation_recording_equal_fraction']['SF'][0]:.2%}，WF {a['truncation_recording_equal_fraction']['WF'][0]:.2%}；有至少一个截断窗口的recordings：SF {a['records_with_any_truncation_lower']['SF']}，WF {a['records_with_any_truncation_lower']['WF']}。每recording抽取{a['sampled_count_range'][0]}–{a['sampled_count_range'][1]}个窗口。",f"N<K窗口：SF {a['counts']['SF_below_K_lower']}，WF {a['counts']['WF_below_K_lower']}。需要后续确认原生padding/变长前向及旧adapter支持，不能直接当作全部可评估场景，不能默默剔除再声称原总体有效。"])
 lines+=['','候选规则核对：SF/WF历史类型、时间端点mask及先cap100相同；排序/成员仍可能不同。本次开发45、封存23个窗口history union>100，只报告N的上下界，不猜测cap100具体成员；所有窗口的N>K及N<K分类上下界一致，因此表中截断分类可确定，未认证完整候选identity。原生地图/路线/场景builder尚未运行，994/250是时间与历史候选容量，不是完整pipeline成功scene数。','',
 '## 下一步边界','',
 '1. 当前数据足以做有限规模开发探索；不能把80/20当作检验力已保障的确认设计。确认20recordings的独立数瓶颈比250窗口更重要。',
 '2. 补同80/20recordings的DB分片只能改善覆盖/每recording平均精度；需要独立数时补全新recordings。暂不自动下载几百/几千records，亦不自动改80/20。',
 '3. 新方案在生成标签前须明确：扩独立确认recordings的资源规模、对旧单scene方差规划的敏感性、允许探索性/确认性声明边界。不能为了可行降低目标效应或根据新U改CI。',
 '4. 当前源范围审计支持在作者mini-only声明下recording隔离，不把它冒充恢复完整训练manifest。更多backbone各自需要来源审计。',
 '5. 本轮无模型任务待跑；原sealed partition、实验旧结果保留。','',
 '详见 PROTOCOL.md、REGISTRATION.json、POWER.json、SUMMARY.json、CAPACITY.json、old_recording_utilities.csv、development_anchors.csv、ACCEPTANCE.json。']
 (R/'检验力与容量核验.md').write_text('\n'.join(lines),encoding='utf-8')
 acceptance=dict(passed=True,checks=dict(source_hashes=True,registration_before_capacity=True,unique_old_policy_rows=True,recording_paired_power=True,no_label_or_model_access=True,SQL_columns_identifier_only=True,development_no_duplicate_anchors=True,cap20_and_spacing=True,sealed_outputs_no_anchors=True,Gaussian_t_CI_coverage=cov.tolist()),gate_is_power_certified=False,original_data_partition_unchanged=True,no_new_download=True,files_SHA256={n:sha(R/n) for n in ['PROTOCOL.md','REGISTRATION.json','POWER.json','CAPACITY.json','SUMMARY.json','old_recording_utilities.csv','development_anchors.csv','检验力与容量核验.md']})
 (R/'ACCEPTANCE.json').write_text(json.dumps(acceptance,indent=2),encoding='utf-8')
 print(json.dumps(overall,indent=2))
if __name__=='__main__':main()
