"""Format aggregate results only; no experimental data access or numerical recomputation."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
RESULT=HERE/'aggregate_results'
SEEDS=(20261007,20261008)
LABELS={
    'E':'原生 Top-1 ADE（mm）','H':'最优替换收益，含弃权（mm）',
    'Hdel':'登记的最优删除收益（mm）','Hdelall':'全部占用槽位的最优删除收益（mm，附录）',
    'Hcomb':'删除与替换合并的最优收益（mm，不进判读线）','W':'最坏替换损失（mm）',
    'CV':'常速度 Top-1 ADE（mm）','model_minus_CV':'模型减常速度的配对误差（mm）',
    'E_over_nuPlan':'WOMD / nuPlan 原生误差','H_over_E':'总体均值 H / E',
    'Hcomb_over_E':'总体均值 Hcomb / E（不进判读线）',
    'top_5pct_H_share':'收益最高 5% 场景所占 H 总量比例',
    'random_swap':'均匀随机替换收益（mm）','boundary':'边界替换收益（mm）',
    'boundary_absolute':'边界替换收益绝对值（mm）','swap_best':'最优替换收益（mm）',
    'order_mean':'顺序对照：每窗动作均值的场景均值（mm）',
    'order_absolute_mean':'顺序对照：每窗绝对收益均值的场景均值（mm）',
    'order_max':'顺序对照：每窗最大收益（mm）',
    'R2':'完整表可加拟合 R²','R2_above_09':'完整表 R² > 0.9 的窗口占比',
    'interaction_rms':'交互残差 RMS（mm）','row_only_rmse':'仅换出项模型 RMSE（mm）',
    'col_only_rmse':'仅换入项模型 RMSE（mm）','holdout_R2':'20% 单元格留出预测 R²',
    'holdout_unavailable':'留出约束不可做比例','holdout_undefined':'留出 R² 不可定义比例',
}

def label(key):
    if key in LABELS:return LABELS[key]+' (`'+key+'`)'
    if key.startswith('alignment_'):
        _,version,quantity=key.split('_',2)
        return '候选数对齐／'+('不含弃权' if version=='raw' else '含弃权')+'／'+quantity+'（mm）'
    if key.startswith('label_'):
        _,side,quantity=key.split('_',2)
        meanings={'main':'全部跨类对子主量','matched':'距离名次匹配主量',
            'distance':'负距离名次主量','distance_matched':'负距离名次匹配主量',
            'absolute':'绝对效应主量','absolute_matched':'绝对效应匹配主量',
            'selected_rate':'被标注者选中率','permutation':'200 次置换主量',
            'swap_endpoint_hit':'最优替换端点命中率','swap_hit_difference':'最优替换端点命中差',
            'distance_endpoint_hit':'距离端点基线命中率','distance_endpoint_difference':'距离端点基线命中差',
            'deletion_endpoint_hit':'最优删除端点命中率','deletion_hit_difference':'最优删除端点命中差'}
        return '标注／'+('换入' if side=='in' else '换出')+'／'+meanings.get(quantity,quantity)
    return key

def fmt(x):
    if x is None:return '不可定义'
    return ('%.9g'%x) if isinstance(x,(int,float)) else str(x)

def cell(metric,key='mean',label_stat=False):
    value=metric.get(key,metric.get('value'))
    ci=metric.get('ci95') if key=='mean' else metric.get('median_ci95')
    text=fmt(value)
    if ci is not None:text+=' ['+', '.join(fmt(v) for v in ci)+']'
    text+='；n='+str(metric.get('n','—'))
    if metric.get('support')=='无法判断' or (label_stat and metric.get('n',0)<150):text+='；无法判断（少于150窗口）'
    return text

def main():
    summaries={s:json.loads((RESULT/('summary_%d.json'%s)).read_text(encoding='utf-8')) for s in SEEDS}
    for s,d in summaries.items():assert d['seed']==s
    assert summaries[SEEDS[0]]['stats']['resampling']==summaries[SEEDS[1]]['stats']['resampling']
    rows=['# CL197 聚合数值表（自动排版，不作判读）','',
        '所有区间为场景等权、2,000 次重抽的 95% 百分位区间。完整精度保存在对应 summary JSON。','',
        '| 计数 | 20261007 | 20261008 |','|---|---:|---:|']
    for k in sorted(set().union(*(d['counts'] for d in summaries.values()))):
        rows.append('| '+k+' | '+' | '.join(fmt(summaries[s]['counts'].get(k)) for s in SEEDS)+' |')
    rows+=['','| 量 | 20261007：均值或比值 [95% CI]；n | 20261008：均值或比值 [95% CI]；n |','|---|---|---|']
    keys=sorted(set().union(*(d['stats'] for d in summaries.values()))-{'resampling'})
    for k in keys:
        rows.append('| '+label(k)+' | '+' | '.join(cell(summaries[s]['stats'].get(k,{}),label_stat=k.startswith('label_')) for s in SEEDS)+' |')
    rows+=['','| 量 | 20261007：中位数 [95% CI]；Q1 / Q3 | 20261008：中位数 [95% CI]；Q1 / Q3 |','|---|---|---|']
    for k in keys:
        if not any('median' in summaries[s]['stats'].get(k,{}) for s in SEEDS):continue
        cells=[]
        for s in SEEDS:
            m=summaries[s]['stats'].get(k,{})
            cells.append(cell(m,'median',label_stat=k.startswith('label_'))+'；'+fmt(m.get('q25'))+' / '+fmt(m.get('q75')))
        rows.append('| '+label(k)+' | '+' | '.join(cells)+' |')
    rows+=['','重抽索引 SHA-256：`'+summaries[SEEDS[0]]['stats']['resampling']['indices_sha256']+'`。','']
    with (HERE/'NUMERIC_TABLES_CL197.md').open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(rows))
    print('Formatted aggregate metrics:',len(keys))

if __name__=='__main__':main()
