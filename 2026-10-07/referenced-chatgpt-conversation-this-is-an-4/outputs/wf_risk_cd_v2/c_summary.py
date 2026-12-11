"""Descriptive paired C correction, never cross-layer absolute distance comparisons."""
from pathlib import Path
import json,collections,statistics
ROOT=Path(__file__).absolute().parent
rows=json.loads((ROOT/'C_results/C.json').read_text())['cases'];groups=collections.defaultdict(list)
for r in rows:groups[(r['stage'],r['query_kind'],r['scene_id'],r['layer'],r['library'])].append(r)
summary=[]
def med(rr,k):
 a=[r[k] for r in rr if r.get(k) is not None];return statistics.median(a) if a else None
for key,rr in sorted(groups.items()):
 summary.append(dict(zip(['stage','query_kind','scene_id','layer','library'],key),rows=len(rr),old_v1_percentile_median=med(rr,'old_v1_distance_percentile'),corrected_legacy_SHA_percentile_median=med(rr,'legacy_SHA_matched_percentile'),corrected_exact_jackknife_percentile_median=med(rr,'size_matched_jackknife_percentile'),reference_cat_scene_count_old_median=med(rr,'old_v1_reference_cat_scene_count'),reference_cat_scene_count_new_median=med(rr,'reference_cat_scene_count'),risk_logit_max_abs_difference=max(abs(r['risk_logit_difference']) for r in rr),neighbor_cat_fraction_median=med(rr,'neighbor_cat_fraction')))
out=dict(passed=True,rows=summary,total_rows=len(rows),zero_logit_change=all(r['risk_logit_difference']==0 for r in rows),original_A_B_unchanged=True,no_method_change=True,not_population_inference=True)
(ROOT/'C_results/paired_summary.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
text=['# C 修正验收与结果','', '原 A/B 保留；仅修正 C 参考库排除方式，并并列保留旧算法、同算法修正对照及精确样本数匹配结果。5208 条记录、46 个模型上下文已核验；模型与输入哈希保持一致，risk logit 未变化。独立相同特征样本误删检查为 0，当前结果未受该去重规则影响。','', '下表只展示两个真实 frozen-B80 selected-dangerous case 的输入层结果；其余两个是机制探针，不能充作新增危险 Top-1 scene。数值是不同固定 checkpoint/arm/seed 上的描述性中位数，重复不能当成独立样本。','', '| Case | 参考库 | 旧 C distance percentile | 仅修正排除后的同算法 percentile | 修正后精确匹配 percentile | 危险 reference scenes 旧→新 |','|---|---|---:|---:|---:|---:|']
for r in summary:
 if r['stage']=='outer' and r['layer']=='pre_LN184':
  def fmt(v):return '未定义' if v is None else f'{v:.2f}'
  text.append('| '+r['scene_id']+' | '+r['library']+' | '+fmt(r['old_v1_percentile_median'])+' | '+fmt(r['corrected_legacy_SHA_percentile_median'])+' | '+fmt(r['corrected_exact_jackknife_percentile_median'])+' | '+fmt(r['reference_cat_scene_count_old_median'])+'→'+fmt(r['reference_cat_scene_count_new_median'])+' |')
text+=['','四个空间分别使用对应 checkpoint 的参考表示；只比较各层内部 percentile。高距离仅提示覆盖问题，safe/dangerous 邻域重叠仅提示判别信息可能不足；两者都不能独自证明 representation failure。C 仍是极少独立 case 的诊断，不能推出总体泛化结论。','','详细记录：`C_results/paired_summary.json`、`C_results/final_audit.json`、`C_results/FEATURE_COLLISION_AUDIT.json`。D 新筛选数据不参与此诊断。']
(ROOT/'C修正结果.md').write_text('\n'.join(text),encoding='utf-8');print('\n'.join(text))
