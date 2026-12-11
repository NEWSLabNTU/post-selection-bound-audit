"""Generate the complete, non-interactive research result table after evaluation."""
import json
from pathlib import Path
import argparse

a=argparse.ArgumentParser();a.add_argument('--plan',default='plan.json');args=a.parse_args()
root=Path(json.loads(Path(args.plan).read_text())['run_root'])
r=json.loads((root/'tables/summary.json').read_text());rows=r['models']
text='''# Fixed-architecture cross-backbone objective ablation

Completed100 scenes, native SF K18/WF K19, five folds, three seeds. Same frozen184D, SiLU MLP, AdamW,100 updates,512 pairs,LayerNorm and zero-score selection rule. Only the predeclared gain-based loss weights change. No GPU or native predictor forward was used.

Baseline OOF decisions and utilities reproduced the original30 models; initialization matched across losses. Windows CPU parameter arithmetic differs slightly from Linux. All four groups in the local comparison use the same CPU runtime. The separate fold0/single-seed1000-step train-only probe is not part of the100-step main comparison.

| Model | Loss | Mean U (mm) | Relative ADE improvement (%) | Worst5% U (mm) | Worst10% U (mm) | Catastrophic D<−0.1 (%) | Catastrophic D<−0.5 (%) | Beneficial (%) | Oracle percentile (lower better) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
'''
for x in rows:
    text+='| %s | %s | %+.3f | %+.3f | %+.3f | %+.3f | %.2f | %.2f | %.2f | %.2f |\n'%(x['model'],x['loss'],x['mean_U']*1000,x['relative_improvement_pct'],x['worst5pct_seed_averaged_scene_U']*1000,x['worst10pct_seed_averaged_scene_U']*1000,x['catastrophic_selection_rate_0p1']*100,x['catastrophic_selection_rate_0p5']*100,x['beneficial_ratio']*100,x['oracle_percentile_rank_mean'])
text+='\nWorst tails rank100 scene utilities after seed averaging. All no-op/zero-swap scenes remain in the denominator. Beneficial/selection proportions count300 scene×seed decisions descriptively, not300 independent scenes. Oracle rank excludes scenes without positive oracle gains.\n\n'
text+='| Model | Loss | Mean U95% CI (mm) | Delta vs baseline (mm) | Paired delta95% CI (mm) | Positive seeds/folds |\n|---|---|---|---:|---|---|\n'
for x in rows:
    text+='| %s | %s | [%.3f, %.3f] | %+.3f | [%.3f, %.3f] | %d/3; %d/5 |\n'%(x['model'],x['loss'],x['conditional_U_CI95'][0]*1000,x['conditional_U_CI95'][1]*1000,x['delta_U_vs_baseline']*1000,x['paired_delta_U_CI95'][0]*1000,x['paired_delta_U_CI95'][1]*1000,x['positive_seeds'],x['positive_folds'])
text+='\nBootstrap:5000 scene draws after seed averaging, paired deltas on matching scenes, conditional on the fitted OOF models. Multiple predeclared losses and previously developedVal100 make this exploratory rather than independent external validation.\n\n'
text+='## Cross-backbone screen\n\n'
for x in r['comparison']:
    text+='%s: WF delta=%+.3fmm; SF delta=%+.3fmm; descriptive dual-backbone screen=%s; conditional paired-CI screen=%s.\n\n'%(x['loss'],x['WF_delta_U']*1000,x['SF_delta_U']*1000,x['descriptive_screen'],x['conditional_paired_CI_screen'])
text+='The predeclared SF−1mm noninferiority margin is an exploratory practical tolerance, not a proven scientific standard. A favorable result supports the importance of objective matching in this fixed representation/architecture/training setup; it does not uniquely identify representation sufficiency or universal relevance.\n\n'
text+='## Separate train-only optimization probe\n\n'
for name,curves in r['probe'].items():
    text+='| '+name+' update | Train mean selected U (mm) | Recall D<−0.1 | Recall D<−0.5 |\n|---|---:|---:|---:|\n'
    for x in curves:
        a=x['tail']['0.1']['recall'];b=x['tail']['0.5']['recall']
        text+='| %d | %+.3f | %s | %s |\n'%(x['update'],x['mean_selected_U']*1000,'undefined' if a is None else '%.4f'%a,'undefined' if b is None else '%.4f'%b)
    text+='\n'
text+='Train catastrophic-action recall means the fraction of D<−t actions with score<=0, distinct from the catastrophic selected-scene rate. BCE already includes all train actions; probe pair sampling remains512 and is not exhaustive over all action pairs. Longer training with the original objective is an optimization probe, not a mathematical capacity upper bound.\n\n'
text+='All fold/seed/scene metrics, train/OOF oracle/ranking diagnostics, catastrophic-action recall and single-scene influence checks are preserved in tables/. All120 main rankers,2 probe weights and action scores remain in the experiment directory.\n'
(root/'experiment_report.md').write_text(text,encoding='utf-8')
print('RESEARCH_RESULT_REPORT_COMPLETE',flush=True)
