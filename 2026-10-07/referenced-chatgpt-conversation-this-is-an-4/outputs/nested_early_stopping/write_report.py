from bootstrap import *
import csv
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);s=read(root/'tables/summary.json');assert read(root/'audit/final_protocol_audit.json')['passed']
    txt='''# SF/WF严格inner-validation early stopping：修复版结果

本轮CPU完成：5 outer folds×4 inner folds×3 seeds×2 backbones，共120条inner-selector连续轨迹，10个独立stopping times，以及30条80-scene scratch refits。原184D family、SiLU MLP、2BCE+RankNet、AdamW/固定lr/WD/clip/pair sampling/LayerNorm/no-op规则均保持。

旧front-end直接用于inner CV会让inner-val进入其它训练特征的donor域。本轮新增30个40-scene donors，使每个inner-train scene的预测同时排除自己所在组及inner-val组。inner-val使用只见inner-train60的donor。SF/WF共同actor按token共用forecast、原WF-only非vehicle CV fallback保留。Inner-train特征是3-fold subcrossfit，outer-train仍为原4-fold crossfit；这是nested隔离所需的训练规模差异，并非新增feature。

另发现原folds3/4缺motion donor与可重放的训练记录。用户授权按原声明V2架构/训练规则重建8个60-scene和2个80-scene donors，旧cache/报告保留。下面三个variant均使用同一修复版outer cache；**不能与旧表混称纯step改变**。原folds0/1/2的300份scene×fold donor来源记录已全量重放验证。

Step只按每outer fold×每backbone的inner-val mean U选择，先3seed平均再平均80唯一scenes；同分取早。Trimmed mean/worst-tail不参与选择，outer-test不参与；step锁定后scratch refit80，最后才读取outer-test gains。三个variant同scene、同初始化、同feature cache配对。

## 独立stopping times

| Backbone | Outer fold | Step | Inner-val mean U (mm) |
|---|---:|---:|---:|
'''
    for x in s['choices']['choices']:txt+='| %s | %d | %d | %+.3f |\n'%(x['model'],x['outer_fold'],x['step'],x['inner_val_mean_U']*1000)
    txt+='\n## Outer-test主结果\n\n| Backbone | Variant | U (mm) | U95% CI (mm) | ADE改善 | Worst5% U (mm) | D<−0.5选择率 | Oracle percentile↓ | Positive seeds/folds |\n|---|---|---:|---|---:|---:|---:|---:|---|\n'
    for x in s['models']:
        txt+='| %s | %s | %+.3f | [%+.3f,%+.3f] | %+.3f%% | %+.3f | %.2f%% | %.2f | %d/3 · %d/5 |\n'%(x['model'],x['variant'],x['mean_U']*1000,x['U_CI95'][0]*1000,x['U_CI95'][1]*1000,x['relative_improvement_pct'],x['worst5pct_U']*1000,x['catastrophic_rate_0p5']*100,x['oracle_percentile'],x['positive_seeds'],x['positive_folds'])
    txt+='\n## 同scene配对比较\n\n| Backbone | Control | Early-stop ΔU (mm) | Paired95% CI (mm) | Improved / neutral / worsened scenes |\n|---|---|---:|---|---|\n'
    for x in s['paired_comparisons']:
        txt+='| %s | %s | %+.3f | [%+.3f,%+.3f] | %d / %d / %d |\n'%(x['model'],x['control'],x['delta_U']*1000,x['paired_CI95'][0]*1000,x['paired_CI95'][1]*1000,x['improved_scenes'],x['unchanged_scenes'],x['worsened_scenes'])
    sf=next(x for x in s['models'] if x['model']=='SF' and x['variant']=='inner_stopped')
    wf=next(x for x in s['models'] if x['model']=='WF' and x['variant']=='inner_stopped')
    lead=('修复版 outer-test：inner stopping 的 SF U=%+.3f mm，WF U=%+.3f mm。SF 的 mean-U CI 为正，但与固定步数的 paired CI 仍覆盖0；WF 的 mean-U CI 覆盖0，尚未达到双模型稳定改善标准。\n\n'%(sf['mean_U']*1000,wf['mean_U']*1000))
    txt=txt.replace('# SF/WF严格inner-validation early stopping：修复版结果\n\n','# SF/WF严格inner-validation early stopping：修复版结果\n\n'+lead,1)
    sensitivity=root/'tables/WF_fixed_extreme_sensitivity.csv'
    if sensitivity.exists():
        with sensitivity.open(encoding='utf-8-sig') as f:ext=list(csv.DictReader(f))
        txt+='\n## WF预定义极端场景敏感性（不改变主表或选步）\n\n| Variant | 全100 mean U (mm) | 极端scene U (mm) | 其它99 mean U (mm) | 极端scene catastrophic seeds |\n|---|---:|---:|---:|---:|\n'
        for x in ext:txt+='| %s | %+.3f | %+.3f | %+.3f | %s/3 |\n'%(x['variant'],float(x['mean_U_all100'])*1000,float(x['extreme_scene_mean_U'])*1000,float(x['mean_U_other99'])*1000,x['extreme_catastrophic_seeds'])
        x=next(x for x in ext if x['variant']=='inner_stopped')
        txt+='\n相对 fixed100，总均值提高 %+.3f mm，其中该单 scene 对总均值差贡献 %+.3f mm；其它99 scenes自身的均值变化为 %+.3f mm。改善超过全部净提升来自避开极端负尾，不能表述为广泛 relevance 改善。该场景 `aefc75dc572356d4__0` 始终保留于主实验。\n'%(float(x['delta_U_vs_fixed100'])*1000,float(x['extreme_contribution_to_delta'])*1000,float(x['other99_delta_U'])*1000)
    txt+='\n## 本轮判定\n\nSF 有积极信号：三个 seed、五个 fold 均为正，trimmed5%% U=%+.3f mm。WF 的 oracle percentile=%.2f%%（约随机位置），oracle capture=%.2f%%，只有%d/3 seeds为正。WF 的 worst-tail 明显收敛、D<−0.5m 的选择消失，但 paired CI 均覆盖0，不能宣称 early stopping 已解决其泛化或榜首动作可靠性。\n\n本轮支持把严格 inner validation 作为后续共同训练协议；研究重点继续放在 generalization / top-action reliability。下一步优先比较同一184D/MLP上的 top-one/listwise objective，仍须 SF/WF 对称验证；不再依据当前 OOF 数值挑步数，也不新增 mode gate 或手工 feature。\n'%(sf['trimmed5pct_mean_U']*1000,wf['oracle_percentile'],wf['oracle_capture_pct'],wf['positive_seeds'])
    txt+='\nCI为3seed平均后对100唯一scenes做5000次paired bootstrap，条件于已拟合模型。当前Val100已反复用于开发；nested隔离正确不意味着重新获得独立未见过的确认集。不能把同一方法两模型有效等同于universal relevance。\n\n所有scenes保留，包括native pool成员不同的6个scene与WF极端scene。trimmed/worst-tail只作敏感性。完整指标含E/G1 capture、beneficial、seed/fold与逐scene数据，保存于results/tables；choice曲线与敏感性在selected_steps.json、inner_sensitivity.json。\n'
    (HERE/'实验结果.md').write_text(txt,encoding='utf-8');print('STRICT_NESTED_CHINESE_REPORT_COMPLETE')
if __name__=='__main__':main()
