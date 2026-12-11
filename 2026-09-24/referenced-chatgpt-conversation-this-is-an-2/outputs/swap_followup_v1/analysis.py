"""Run both follow-up analyses on the unchanged archived matrices."""
import csv
import json
from pathlib import Path
import platform
import time
import numpy as np

from ._legacy.common import digest_json, sha256, write_csv, write_json
from ._legacy.statistics import scene_metrics, direction_summary, MEASURES
from .inputs import MODEL_IDS, confirmation_inputs, old_inputs
from .statistics import (conditional_metrics, component_metrics, cross_component_metrics,
    paired_rows, summarize_rows, top_actions)

SOURCE=MODEL_IDS[0]
TARGETS=MODEL_IDS[1:]
CONDITIONAL_KEYS=('U_m','R_m','E_m','R_fixed_out_m','R_fixed_in_m',
    'E_fixed_out_m','E_fixed_in_m','outgoing_lift_m','incoming_lift_m','pairing_lift_m',
    'U_over_J0','E_over_J0','E_fixed_out_over_J0','E_fixed_in_over_J0',
    'outgoing_lift_over_J0','incoming_lift_over_J0','pairing_lift_over_J0')
MODEL_KEYS=('uniform_gain_m','baseline_ADE_m','total_centered_energy_m2','total_RMS_m',
    'outgoing_energy_m2','incoming_energy_m2','pairing_energy_m2',
    'outgoing_RMS_m','incoming_RMS_m','pairing_RMS_m',
    'outgoing_variance_fraction','incoming_variance_fraction','pairing_variance_fraction')
CROSS_KEYS=('full_spearman','full_pearson','outgoing_spearman','incoming_spearman','pairing_spearman',
    'outgoing_pearson','incoming_pearson','pairing_pearson',
    'outgoing_cross_covariance_m2','incoming_cross_covariance_m2','pairing_cross_covariance_m2',
    'outgoing_pearson_contribution','incoming_pearson_contribution','pairing_pearson_contribution')
PAIRED_CONDITIONAL=('U_over_J0','E_over_J0','E_fixed_out_over_J0','E_fixed_in_over_J0',
    'outgoing_lift_over_J0','incoming_lift_over_J0','pairing_lift_over_J0')
PAIRED_CROSS=('full_spearman','full_pearson','outgoing_spearman','incoming_spearman','pairing_spearman',
    'outgoing_pearson_contribution','incoming_pearson_contribution','pairing_pearson_contribution')


def protocol(mode):
    return dict(name='swap_followup_v1',version='1.0',created='2026-10-03',
        status='post-result supplementary exploratory diagnostics; not a fresh confirmation',
        panel=mode,source=SOURCE,targets=list(TARGETS),K=18,history=20,future=30,
        objective='single/native highest-score ego XY ADE',
        domain='full eligible non-noop r1 shell; no positive-source-gain gate',
        top_percent=5,top_count='max(1, ceil(0.05*M))',
        ties='exact values; canonical outgoing token rank then incoming token rank; source only',
        conditional_controls='exact uniform means; retain selected-side action frequencies; include original action',
        experiment1_endpoints=['E_fixed_out_m','E_fixed_in_m',
            'E_fixed_out_over_J0','E_fixed_in_over_J0'],
        experiment2='balanced orthogonal row/column/residual decomposition of centered gain matrix',
        decomposition_note='descriptive; not causal agent importance or physical interaction',
        contribution_note='E=sum of selected row/column/residual lifts; Pearson=sum of covariance contributions; Spearman is not additive',
        normalized='scene-specific TARGET baseline ADE; null if <=1e-5 m',
        decision_epsilon_m=1e-5,constant_component_RMS_floor_m=1e-12,
        one_outside='incoming and residual are structural zero; their correlations are NA; retain scene for absolute controls',
        aggregate='equal scene weight, never pool actions',bootstrap_repetitions=2000,
        bootstrap='original panel seed/draws, whole parent recordings, common draws for paired targets',
        multiplicity='all intervals descriptive and unadjusted; no post-hoc primary endpoint or subgroup selected',
        panel_comparison='separate old/new outputs; do not pool; no outcome-based exclusions',
        model_inference=False,training=False,weights_loaded=False,threshold_sweep=False,
        followup_scope='Frozen models and observed panels only; not a deployable selector or causal explanation of prior failure')


def guard_output(output,inputs):
    destination=Path(output).resolve()
    for value in list(inputs)+[Path(__file__).parent]:
        path=Path(value).resolve()
        if destination==path or path in destination.parents or destination in path.parents:
            raise ValueError('Output must be separate from code and input directories: '+str(destination))
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        raise ValueError('Refusing to overwrite an existing analysis: '+str(destination))
    return destination


def analyze_cache(panel,cache,groups,draws):
    controls,components,cross,actions,original=[] ,[],[],[],[]
    for entry,meta,data in cache:
        A,ja,_=data[SOURCE]
        selected,details=top_actions(A)
        common=dict(scene_id=entry['scene_id'],group=entry['group'],N=entry['N'],K=entry['K'],swaps=int(A.size))
        for m in MODEL_IDS:
            D,J,_=data[m]
            components.append(dict(**common,model=m,**component_metrics(D,J)))
        for target in TARGETS:
            B,jb,_=data[target]
            controls.append(dict(**common,source=SOURCE,target=target,**details,
                **conditional_metrics(A,B,jb,selected)))
            cross.append(dict(**common,source=SOURCE,target=target,**cross_component_metrics(A,B)))
            original.append(dict(**common,source=SOURCE,target=target,**details,
                **scene_metrics(A,B,ja,jb,selected,panel['decision_epsilon_m'])))
        for rank,index in enumerate(selected,1):
            o,i=map(int,np.unravel_index(index,A.shape))
            actions.append(dict(**common,source_order_in_top_set=rank,out_rank=o+1,
                in_rank=entry['K']+i+1,out_token=meta['agent_tokens'][o],
                in_token=meta['agent_tokens'][entry['K']+i],source_gain_m=float(A[o,i]),
                v2_gain_m=float(data[TARGETS[0]][0][o,i]),direct_gain_m=float(data[TARGETS[1]][0][o,i])))
    directions,model_summaries,original_summaries={},{},{}
    for target in TARGETS:
        rows=[r for r in controls if r['target']==target]
        rr=[r for r in cross if r['target']==target]
        direction=SOURCE+'->'+target
        directions[direction]=dict(scenes=len(rows),recording_groups=len(groups),
            beneficial=sum(r['category']=='beneficial' for r in rows),
            harmful=sum(r['category']=='harmful' for r in rows),
            numerical_tie=sum(r['category']=='numerical_tie' for r in rows),
            one_outside_scenes=sum(r['one_outside'] for r in rows),
            conditional_controls=summarize_rows(rows,CONDITIONAL_KEYS,groups,draws),
            cross_components=summarize_rows(rr,CROSS_KEYS,groups,draws))
        original_summaries[direction]=direction_summary([r for r in original if r['target']==target],groups,draws)
    for m in MODEL_IDS:
        rows=[r for r in components if r['model']==m]
        model_summaries[m]=dict(scenes=len(rows),one_outside_scenes=sum(r['one_outside'] for r in rows),
            effectively_constant_scenes=sum(r['effectively_constant'] for r in rows),
            span_le_epsilon_scenes=sum(r['gain_span_le_epsilon'] for r in rows),
            component_RMS_le_epsilon_scenes={name:sum(r[name+'_RMS_le_epsilon'] for r in rows)
                for name in ('outgoing','incoming','pairing')},
            measures=summarize_rows(rows,MODEL_KEYS,groups,draws))
    left=[r for r in controls if r['target']==TARGETS[0]]
    right=[r for r in controls if r['target']==TARGETS[1]]
    lc=[r for r in cross if r['target']==TARGETS[0]]
    rc=[r for r in cross if r['target']==TARGETS[1]]
    paired=dict(sign='v2 minus direct on identical valid scenes',
        conditional_controls=summarize_rows(paired_rows(left,right,PAIRED_CONDITIONAL),PAIRED_CONDITIONAL,groups,draws),
        cross_components=summarize_rows(paired_rows(lc,rc,PAIRED_CROSS),PAIRED_CROSS,groups,draws))
    return controls,components,cross,actions,directions,model_summaries,paired,original_summaries


def summary_table(directions,models,paired):
    rows=[]
    entries=[]
    for direction,value in directions.items():
        entries.extend((section,direction,data) for section,data in value.items() if section in ('conditional_controls','cross_components'))
    entries.extend(('within_model',m,value['measures']) for m,value in models.items())
    entries.extend(('paired_'+section,'v2_minus_direct',data) for section,data in paired.items() if section!='sign')
    for section,label,values in entries:
        for measure,estimate in values.items():
            ci=estimate['descriptive_recording_bootstrap_ci95']
            rows.append(dict(section=section,comparison=label,measure=measure,mean=estimate['mean'],
                ci95_low=ci[0] if ci else None,ci95_high=ci[1] if ci else None,
                valid_scenes=estimate['valid_scenes'],excluded_scenes=estimate['excluded_scenes'],
                valid_recording_groups=estimate['valid_recording_groups']))
    return rows


def formatted(value,percentage=False):
    if value['mean'] is None:
        return 'NA (n=0)'
    scale=100. if percentage else 1.
    mean=value['mean']*scale
    ci=value['descriptive_recording_bootstrap_ci95']
    text=f'{mean:+.6f}'
    if ci:
        text+=f' [{ci[0]*scale:+.6f}, {ci[1]*scale:+.6f}]'
    if percentage:
        text+=' %'
    return text+f'; n={value["valid_scenes"]}'


def report(summary):
    d=summary['directions']
    labels=[SOURCE+'->'+t for t in TARGETS]
    lines=['# 固定预算替换：两个补充诊断', '',
        f'面板：{summary["panel_label"]}；{summary["scenes"]}场景，{summary["recording_groups"]}父日志。',
        '此分析在观察原结果后设计，是补充探索，不重新称独立确认。没有训练或新增模型推理。',
        'Top-5% 的源矩阵、动作域、ties和原bootstrap计划保持不变。全部均值按场景等权。', '',
        '## 实验一：固定侧随机对照', '',
        '固定换出：保留Top-5%中的换出频次，对换入对象作精确均匀平均，检验换入选择。',
        '固定换入：保留Top-5%中的换入频次，对换出对象作精确均匀平均，检验换出选择。',
        '两个条件对照都包含合法域中的原动作，不能相加作为独立贡献。', '',
        '| 指标（m，均值 [95%描述区间]） | v3 → v2 | v3 → direct |','|---|---|---|']
    for key,label in [('U_m','实际收益 U'),('R_m','全部随机 R'),('E_m','整体额外收益 E'),
        ('E_fixed_out_m','固定换出优势：换入选择'),('E_fixed_in_m','固定换入优势：换出选择'),
        ('outgoing_lift_m','可加分解：换出侧'),('incoming_lift_m','可加分解：换入侧'),('pairing_lift_m','可加分解：配对残差')]:
        lines.append('| '+label+' | '+' | '.join(formatted(d[x]['conditional_controls'][key]) for x in labels)+' |')
    lines+=['','逐场景目标baseline归一化（不是“平均gain/平均baseline”）：','',
        '| 指标（%） | v3 → v2 | v3 → direct |','|---|---|---|']
    for key in ('U_over_J0','E_over_J0','E_fixed_out_over_J0','E_fixed_in_over_J0'):
        lines.append('| '+key+' | '+' | '.join(formatted(d[x]['conditional_controls'][key],True) for x in labels)+' |')
    lines+=['','## 实验二：矩阵结构与跨模型关联','',
        '均衡矩阵分解 D=mu+a(out)+b(in)+h(out,in)。以下为逐场景中心化变异份额的等权均值；不是合并所有动作的份额。', '',
        '| 模型 | 换出份额 | 换入份额 | 配对残差份额 |','|---|---|---|---|']
    for m in MODEL_IDS:
        mm=summary['within_model'][m]['measures']
        lines.append('| '+m+' | '+' | '.join(formatted(mm[x+'_variance_fraction'],True) for x in ('outgoing','incoming','pairing'))+' |')
    lines+=['','| 关联 | v3 → v2 | v3 → direct |','|---|---|---|']
    for key in ('full_spearman','outgoing_spearman','incoming_spearman','pairing_spearman',
        'full_pearson','outgoing_pearson_contribution','incoming_pearson_contribution','pairing_pearson_contribution'):
        lines.append('| '+key+' | '+' | '.join(formatted(d[x]['cross_components'][key]) for x in labels)+' |')
    lines+=['','## 同场景配对差：v2 − direct','',
        '| 归一化指标差（百分点） | 配对结果 |','|---|---|']
    for key,value in summary['paired_targets']['conditional_controls'].items():
        lines.append('| '+key+' | '+formatted(value,True)+' |')
    lines+=['','## 读数边界','',
        '- E=换出lift+换入lift+残差lift，已在每场景验证重构。固定换出优势=换入lift+残差lift；固定换入优势=换出lift+残差lift。',
        '- 配对残差是当前输入干预响应的统计残差，不是因果交互、真实agent价值或技能latent机制。',
        '- Pearson协方差贡献可以相加；Spearman及各分量相关性不能相加。Pearson贡献可为负，不是百分比。',
        '- N=19只有一个outside时，换入/残差分量结构性为零，对应相关记NA；其绝对对照保留，逐项分母已报告。',
        '- 所有区间是未校正多重比较的描述性区间；不从多项指标中挑显著项重写主结论。',
        '- 优于条件随机不等于实际U>0；CI跨零不等于效应为零。',
        '- 新旧面板分开，不将已观察的新100场景重新称未观察确认。',
        '- 小分量的排序可受数值扰动影响；输出保留RMS和gain-span标记，不按结果删除场景。', '',
        '完整逐场景数据、分母、双目标配对差、输入哈希及bootstrap计划均在本目录。', '']
    return '\n'.join(lines)


def check_original(summary,recomputed):
    # Anchor this supplementary calculation to the already-delivered primary results.
    expected_directions={SOURCE+'->'+t for t in TARGETS}
    if set(summary.get('directions',{}))!=expected_directions or set(recomputed)!=expected_directions:
        raise ValueError('Original summary is missing or has unexpected target directions')
    for direction,expected in summary['directions'].items():
        actual=recomputed[direction]
        if set(expected.get('measures',{}))!=set(MEASURES):
            raise ValueError('Original summary metric schema is incomplete: '+direction)
        for key in ('top5_beneficial_scenes','top5_harmful_scenes','top5_numerical_tie_scenes'):
            if expected[key]!=actual[key]:
                raise ValueError('Original category count not reproduced: '+direction+'/'+key)
        for key,value in expected['measures'].items():
            got=actual['measures'][key]
            if got['valid_scenes']!=value['valid_scenes']:
                raise ValueError('Original metric denominator differs: '+key)
            for field in ('mean','descriptive_recording_bootstrap_ci95'):
                x,y=value[field],got[field]
                if x is None or y is None:
                    if x!=y: raise ValueError('Original null statistic differs')
                elif not np.allclose(x,y,rtol=0,atol=1e-12):
                    raise ValueError('Original statistic not reproduced: '+direction+'/'+key+'/'+field)


def run(args):
    start=time.perf_counter()
    if args.command=='confirmation':
        destination=guard_output(args.output,[args.workspace])
        panel,cache,audit,groups,draws=confirmation_inputs(args.workspace)
        label='NuPlan-Val-v1.1 / observed confirmation100'
    else:
        destination=guard_output(args.output,[Path(args.panel).parent,args.pools,args.p1_results,args.p2_results])
        panel,cache,audit,groups,draws=old_inputs(args.panel,args.pools,args.p1_results,args.p2_results)
        label='NuPlan-mini-v1.1 / exploratory50'
    print('Preflight passed: %d scenes, %d recordings; CPU only.'%(len(cache),len(groups)),flush=True)
    destination.mkdir(parents=True,exist_ok=True)
    fixed=protocol(args.command)
    write_json(destination/'protocol.json',dict(**fixed,signature=digest_json(fixed)))
    print('Fixed 5% protocol; exact conditional controls and orthogonal decomposition.',flush=True)
    controls,components,cross,actions,directions,models,paired,original=analyze_cache(panel,cache,groups,draws)
    if args.command=='confirmation':
        check_original(audit['original_summary'],original)
        audit['original_main_means_intervals_counts_recomputed']=True
    audit['top5_selection_recomputed_source_only']=True
    audit['model_training']=False
    audit['model_inference']=False
    summary=dict(status='complete',protocol=fixed,protocol_signature=digest_json(fixed),
        panel_label=label,panel_signature=panel['signature'],scenes=len(cache),recording_groups=len(groups),
        swaps_per_model=sum(e['K']*(e['N']-e['K']) for e,_,_ in cache),
        selected_actions=len(actions),directions=directions,within_model=models,paired_targets=paired,
        reproduced_original=original,bootstrap_repetitions=2000,bootstrap_draws_sha256=digest_json(draws.tolist()),
        invariants=dict(max_gain_reconstruction_error_m=max(r['reconstruction_error_m'] for r in components),
            max_energy_reconstruction_error_m2=max(r['energy_reconstruction_error_m2'] for r in components),
            max_top5_E_reconstruction_error_m=max(r['E_identity_error_m'] for r in controls),
            max_Pearson_reconstruction_error=max((r['pearson_reconstruction_error'] for r in cross
                if r['pearson_reconstruction_error'] is not None),default=None)),
        runtime=dict(python=platform.python_version(),numpy=np.__version__),
        analysis_code_sha256={str(p.relative_to(Path(__file__).parent)).replace('\\','/'):sha256(p)
            for p in sorted(Path(__file__).parent.rglob('*.py'))},elapsed_seconds=time.perf_counter()-start)
    write_json(destination/'input_audit.json',audit)
    write_json(destination/'bootstrap_plan.json',dict(groups=groups,draws=draws))
    write_csv(destination/'conditional_per_scene.csv',controls)
    write_csv(destination/'components_per_scene.csv',components)
    write_csv(destination/'component_transfer_per_scene.csv',cross)
    write_csv(destination/'selected_top5_actions.csv',actions)
    write_csv(destination/'summary_table.csv',summary_table(directions,models,paired))
    (destination/'report.md').write_text(report(summary),encoding='utf-8')
    from .graphics import write_figures
    write_figures(destination,summary)
    # Publish complete only after every declared artifact has been written.
    write_json(destination/'summary.json',summary)
    message='Original confirmation endpoints reproduced.' if args.command=='confirmation' else 'Original matrices and source Top-5% protocol verified.'
    print('Complete. '+message+' No model inference or training.',flush=True)
    for direction,values in directions.items():
        print(direction,flush=True)
        for k in ('U_m','E_m','E_fixed_out_m','E_fixed_in_m'):
            print('  '+k+': '+formatted(values['conditional_controls'][k]),flush=True)
    print('Summary:',destination/'summary.json',flush=True)
    print('Elapsed seconds: %.3f'%(time.perf_counter()-start),flush=True)
