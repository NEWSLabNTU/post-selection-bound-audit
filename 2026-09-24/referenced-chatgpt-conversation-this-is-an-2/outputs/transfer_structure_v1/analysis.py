"""One common source matrix; paired targets; no inference or fitted parameters."""
import json
from pathlib import Path
import sys
import time

import numpy as np

from .common import digest_json, sha256, write_csv, write_json
from .inputs import SOURCE, TARGETS, audit_inputs
from .statistics import (BOOTSTRAP_REPETITIONS, TOP_PERCENT, direction_summary,
                         paired_contrast, scene_metrics, top_actions)


def protocol():
    return dict(name='post_p2_transfer_structure_v1', version='1.1',
        status='exploratory, fixed after inspecting P2; not preregistered confirmation',
        panel_scenes=50, recording_groups=40, neighbor_K=18, ego_slots=1,
        full_r1_swaps_per_model=23094, cutoff=None, objective='single or native highest-score ego XY ADE',
        source=SOURCE, targets=list(TARGETS), common_source_result='P1 skillformer_v3',
        source_top_percent=TOP_PERCENT, source_top_count='max(1, ceil(0.05*M))',
        top_ties='exact ties; canonical outgoing rank, then incoming rank; target blind',
        top_domain='entire full eligible non-noop r1 shell, no positive-gain gate',
        spearman='per-scene complete action domain, exact-value midranks; constants null',
        uniform_control='exact target full-shell mean, no no-op and no random sampling',
        mean_weight='equal scenes; never pooled swaps or equal-recording mean',
        normalized_metric='per-scene target gain divided by target baseline ADE',
        baseline_floor_m=1e-5, near_zero_policy='normalized values null only; keep raw gain and correlation',
        bootstrap_repetitions=BOOTSTRAP_REPETITIONS,
        bootstrap='whole-recording percentile 95% intervals; identical draws for both targets',
        paired_contrast='target v2 minus direct, on identical valid scenes',
        top1_role='context from the existing epsilon-gated single source argmax/no-op; not a primary endpoint',
        new_model_inference=False, checkpoint_loading=False, model_training=False,
        fraction_sweep=False, outcome_based_scene_exclusion=False)


def output_guard(output, panel_path, pools, p1, p2):
    dest = Path(output).resolve()
    for path in (Path(panel_path).resolve().parent, Path(pools).resolve(),
                 Path(p1).resolve(), Path(p2).resolve(), Path(__file__).resolve().parent):
        if dest == path or path in dest.parents or dest in path.parents:
            raise ValueError('Output must be separate from all input/code directories: ' + str(dest))
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise ValueError('Refusing to overwrite existing output; use a new empty directory: ' + str(dest))
    return dest


def analyze_cache(panel, cache):
    rows, selected_actions = [], []
    eps = panel['decision_epsilon_m']
    for entry, meta, data in cache:
        A, ja, _ = data['v3_p1']
        selected, details = top_actions(A)
        for target, data_key in zip(TARGETS, ('v2', 'direct')):
            B, jb, _ = data[data_key]
            rows.append(dict(scene_id=entry['scene_id'], group=entry['group'],
                source=SOURCE, target=target, N=entry['N'], K=entry['K'], swaps=int(A.size),
                **details, **scene_metrics(A, B, ja, jb, selected, eps)))
        for position, index in enumerate(selected, 1):
            out, incoming = map(int, np.unravel_index(int(index), A.shape))
            selected_actions.append(dict(scene_id=entry['scene_id'], group=entry['group'],
                source_order_in_top_set=position, out_rank=out+1, in_rank=entry['K']+incoming+1,
                out_token=meta['agent_tokens'][out], in_token=meta['agent_tokens'][entry['K']+incoming],
                source_gain_m=float(A[out, incoming]),
                target_v2_gain_m=float(data['v2'][0][out, incoming]),
                target_direct_gain_m=float(data['direct'][0][out, incoming]),
                selected_by_source_only=True))
    groups = sorted({e['group'] for e in panel['entries']})
    draws = np.random.default_rng(panel['seed']).integers(0, len(groups),
        size=(BOOTSTRAP_REPETITIONS, len(groups)))
    by_target = {target: [r for r in rows if r['target'] == target] for target in TARGETS}
    directions = {SOURCE+'->'+target: direction_summary(by_target[target], groups, draws)
                  for target in TARGETS}
    contrasts = paired_contrast(by_target[TARGETS[0]], by_target[TARGETS[1]], groups, draws)
    return rows, selected_actions, directions, contrasts, groups, draws


def format_measure(measure):
    value = measure['mean']
    ci = measure['descriptive_recording_bootstrap_ci95']
    if value is None:
        return 'NA'
    interval = f'[{ci[0]:.6f}, {ci[1]:.6f}]' if ci is not None else 'NA'
    return f'{value:.6f} ({interval}); n={measure["valid_scenes"]}'


def report(summary):
    lines = ['# 组合改善结构迁移：探索性核验', '',
        '固定 50 场景、40 个 recording；源模型为 SkillFormer v3。所有动作来自完整 r=1 shell。',
        'Top-5% 仅由 P1 的 v3 矩阵选择，两个目标使用完全相同的替换集合。没有新增模型推理。', '',
        '表中为每场景等权均值及 recording bootstrap 95% 描述性区间。', '',
        '| 指标 | v3 → v2 | v3 → 直接 Wayformer |', '|---|---|---|']
    labels = {'spearman': '全部替换收益的 Spearman 相关性',
        'top5_gain_m': 'Top-5% 平均目标收益（m）',
        'top5_excess_over_uniform_m': 'Top-5% 相对均匀随机优势（m）',
        'top5_gain_over_J0': 'Top-5% 收益 / 目标 baseline ADE',
        'top5_excess_over_uniform_over_J0': '相对随机优势 / 目标 baseline ADE',
        'top1_gain_m': '已有单最佳动作迁移收益（m，背景比较）'}
    for key, label in labels.items():
        values = [format_measure(summary['directions'][SOURCE+'->'+t]['measures'][key]) for t in TARGETS]
        lines.append('| '+label+' | '+' | '.join(values)+' |')
    lines += ['', '## 同场景配对差：v2 − 直接 Wayformer', '',
        '| 指标 | 配对差及 95% 描述性区间 |', '|---|---|']
    for key, measure in summary['paired_target_contrast']['measures'].items():
        lines.append('| '+labels[key]+' | '+format_measure(measure)+' |')
    lines += ['', '## 解释范围', '',
        '- 正相关不等于可部署的 selector；这些收益依赖真实未来，仅用于离线诊断。',
        '- 优于均匀随机不等于优于 baseline；Top-5% 的绝对目标收益与随机优势分别报告。',
        '- 常量矩阵的相关性记 NA；baseline≤1e-5 m 只影响归一化指标，排除数量保留。',
        '- 小 action shell 的 Top-5% 可能只有一个动作，退化为原先 argmax；数量保留。',
        '- 区间跨零表示这组样本尚无清晰证据，不表示已证明零效应或不可迁移。',
        '- 这是看过 P2 后的探索性核验；面板不是全部 nuPlan 的随机样本。',
        '- 模型精度、训练及预测头不同；baseline 归一化不能消除这些混杂。',
        '- 直接 Wayformer 使用共同 19 行输入及评分 Top-1 XY ADE；原生 20 行/minADE@6 不在本比较中。',
        '- 本分析没有自动宣布论文方向、skill-latent 因果作用或普遍 agent value。', '']
    return '\n'.join(lines)


def run(args):
    dest = output_guard(args.output, args.panel, args.pools, args.p1_results, args.p2_results)
    start = time.perf_counter()
    panel, cache, audit = audit_inputs(args.panel, args.pools, args.p1_results, args.p2_results)
    print('Preflight passed: 50 shared scenes; 40 recording groups; 23094 swaps/model.', flush=True)
    print('P1/P2 v3 provenance and source Top-5% membership verified.', flush=True)
    print('Source config snapshot audit:', audit['source_config_snapshot_audit']['status'], flush=True)
    print('CPU only: fixed Top-5%; 2000 paired recording bootstrap draws; no model inference.', flush=True)
    rows, selected, directions, contrasts, groups, draws = analyze_cache(panel, cache)
    fixed_protocol = protocol()
    code_hashes = {p.name: sha256(p) for p in sorted(Path(__file__).parent.glob('*.py'))}
    summary = dict(status='complete', protocol=fixed_protocol,
        protocol_signature=digest_json(fixed_protocol), panel_signature=panel['signature'],
        scenes=50, recording_groups=40, directions=directions,
        paired_target_contrast=dict(left=TARGETS[0], right=TARGETS[1],
            sign='v2 minus direct', measures=contrasts),
        selected_actions=sum(r['top_count'] for r in rows if r['target'] == TARGETS[0]),
        source_audit=dict(all_exact_gain_equality=all(s['source_comparison']['exact_gain_equality']
                                                      for s in audit['input_scenes']),
            max_source_gain_difference_m=max(s['source_comparison']['max_abs_gain_delta_m']
                                            for s in audit['input_scenes']),
            all_top5_memberships_equal=True,
            config_snapshot_audit=audit['source_config_snapshot_audit']),
        input_audit_file='input_audit.json', bootstrap_groups=groups,
        bootstrap_draws_sha256=digest_json(draws.tolist()),
        analysis_code_sha256=code_hashes, runtime=dict(python=sys.version, numpy=np.__version__),
        elapsed_seconds=time.perf_counter()-start,
        interpretation='Exploratory structure transfer of fixed-budget r1 gains on these checkpoints and panel; '
            'does not establish causal agent importance, deployable selection or a latent-head mechanism.')
    table = []
    for direction, result in directions.items():
        for name, measure in result['measures'].items():
            ci = measure['descriptive_recording_bootstrap_ci95']
            table.append(dict(direction=direction, measure=name, mean=measure['mean'],
                ci95_low=ci[0] if ci else None, ci95_high=ci[1] if ci else None,
                valid_scenes=measure['valid_scenes'], excluded_scenes=measure['excluded_scenes'],
                valid_recording_groups=measure['valid_recording_groups']))
    dest.mkdir(parents=True, exist_ok=True)
    write_json(dest/'input_audit.json', audit)
    write_csv(dest/'structure_per_scene.csv', rows)
    write_csv(dest/'selected_top5_actions.csv', selected)
    write_csv(dest/'structure_summary.csv', table)
    write_json(dest/'bootstrap_plan.json', dict(seed=panel['seed'], groups=groups, group_indices=draws,
        repetitions=BOOTSTRAP_REPETITIONS, plan_sha256=summary['bootstrap_draws_sha256']))
    (dest/'analysis_report.md').write_text(report(summary), encoding='utf-8')
    # Completion is published last; failed input validation never publishes results.
    write_json(dest/'summary.json', summary)
    print(json.dumps(dict(scenes=50, recording_groups=40, directions=directions,
        paired_target_contrast=summary['paired_target_contrast']), ensure_ascii=False, indent=2, allow_nan=False))
    print('Complete. Summary:', dest/'summary.json')
    print('Elapsed seconds: %.3f' % summary['elapsed_seconds'])
