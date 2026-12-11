"""Read-only completed-seed extraction; keep this OUTSIDE the frozen r2 package."""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'

import argparse
import shutil
import sys
import tarfile
from pathlib import Path
import numpy as np

from val_r2_three_seed_v1 import workflow as w
from val_r2_three_seed_v1.common import load, save, sha, signed, require, fresh_output
from val_r2_three_seed_v1._engine.common import write_csv
from val_r2_three_seed_v1.statistics import top_actions, cluster_mean

MODEL = 'skillformer_seed_20261003'
KEYS = ('baseline_ADE_m', 'G_le1_m', 'G_le2_m', 'additional_r2_m',
        'J_le1_m', 'J_le2_m', 'G_le1_over_J0', 'G_le2_over_J0',
        'additional_r2_over_J0', 'exact_r2_shell_max_gain_m',
        'r2_uniform_gain_m', 'r2_self_top5_gain_m',
        'r2_self_top5_excess_over_uniform_m', 'r2_self_top5_mean_ADE_m',
        'r2_beneficial_action_fraction', 'r2_harmful_action_fraction',
        'r2_self_top5_minus_r1_self_top5_m')


def describe(D1, D2, baseline, epsilon):
    result = w.self_values(D1, D2, baseline)
    extra = {k: None for k in KEYS if k.startswith('r2_')}
    if D2 is not None:
        chosen2, _ = top_actions(D2)
        chosen1, _ = top_actions(D1)
        gain = float(D2.ravel()[chosen2].mean())
        uniform = float(D2.mean())
        extra.update(r2_uniform_gain_m=uniform, r2_self_top5_gain_m=gain,
                     r2_self_top5_excess_over_uniform_m=gain-uniform,
                     r2_self_top5_mean_ADE_m=baseline-gain,
                     r2_beneficial_action_fraction=float((D2 > epsilon).mean()),
                     r2_harmful_action_fraction=float((D2 < -epsilon).mean()),
                     r2_self_top5_minus_r1_self_top5_m=
                     gain-float(D1.ravel()[chosen1].mean()))
    result.update(extra)
    return result


def summarize_rows(rows, groups, draws, model, contract_signature, calls):
    require(len(rows) == 100 and len({r['scene_id'] for r in rows}) == 100,
            'Expected 100 unique completed scenes')
    require(len({r['group'] for r in rows}) == 100, 'Expected 100 parent recordings')
    eligible = [r for r in rows if r['r2_eligible']]
    require(len(eligible) == 96 and calls == 4620141,
            'Expected 96 eligible scenes and 4620141 exact actions')
    return dict(status='single_seed_verified_complete', model=model,
        source_contract_signature=contract_signature, panel_scenes=100,
        independent_parents=100, r2_eligible_scenes=96,
        structurally_no_r2_scenes=4, exact_r2_calls=calls,
        bootstrap_repetitions=len(draws),
        all100={k: cluster_mean(rows, k, groups, draws) for k in KEYS},
        eligible96={k: cluster_mean(eligible, k, groups, draws) for k in KEYS},
        additional_gt_epsilon_scenes=sum(r['additional_r2_m'] > 1e-5 for r in eligible),
        median_additional_r2_m=float(np.median([r['additional_r2_m'] for r in eligible])),
        analysis_role='Early single-seed self diagnosis on already observed Val100; '
                      'does not change the ongoing protocol or decide which seeds to retain.',
        limitations=[
            'No cross-seed r2 transfer has been computed here.',
            'Cumulative r<=2 includes baseline and r1; nonnegative extra gain is constructed.',
            'Self Top-5% and best actions use future ground truth; these are oracle descriptions.',
            'r1/r2 self Top-5% contrasts use different action domains; not a matched search-budget experiment.',
            'Means are scene-equal; intervals reuse original parent bootstrap and are descriptive, unadjusted.',
            'Action counts are not independent sample counts; no causal-interaction conclusion.',
            'A single trained instance cannot establish across-seed stability.',
            'Original contract/reference manifests retain full experiment provenance; '
            'this archive contains only the selected completed seed, not the whole workspace.'])


def extract(workspace, output, model=MODEL):
    root = Path(workspace).resolve()
    require(model in w.IDS, 'Unknown frozen model')
    output = Path(output).resolve()
    archive = output.parent / (output.name + '.tar.gz')
    require(not output.exists() and not archive.exists(), 'Output/archive exists; use a new output name')
    print('Read-only source contract, assets and original references verification...', flush=True)
    c, panel, _ = w.verify(root)
    bootstrap = load(root / 'r1_reference/bootstrap_plan.json')
    groups = bootstrap['groups']
    draws = np.asarray(bootstrap['draws'], dtype=int)
    require(groups == sorted(e['group'] for e in panel['entries']) and
            draws.shape == (2000, 100) and (draws >= 0).all() and (draws < 100).all(),
            'Bootstrap groups/draws differ')
    sources = []

    def include(src, name):
        src = Path(src).resolve()
        require(src.is_file(), 'Missing source: ' + str(src))
        sources.append(dict(source=str(src), archive_path=name, sha256=sha(src)))

    include(root/'contract.json', 'provenance/contract_original.json')
    include(root/'models.json', 'provenance/models_original.json')
    include(root/'r1_reference/manifest.json', 'provenance/reference_manifest_original.json')
    include(root/'r1_reference/bootstrap_plan.json', 'tables/bootstrap_plan.json')
    include(c['panel'], 'panel/panel.json')
    include(root/'r1_reference/runs'/model/'run_manifest.json',
            'r1_reference/runs/'+model+'/run_manifest.json')
    include(root/'benchmark'/(model+'.json'), 'provenance/benchmark_'+model+'.json')
    include(Path(__file__), 'extractor.py')
    # Frozen original package only; never add this extractor within that package.
    for name in c['code_sha256']:
        include(Path(w.__file__).parent/name, 'frozen_r2_code/'+name)
    rows, inputs, calls = [], [], 0
    for index, e in enumerate(panel['entries'], 1):
        folder = root/'runs'/model/e['scene_id']
        require((folder/'result.json').is_file(), 'Selected seed incomplete: '+e['scene_id'])
        pool = Path(c['pools'])/(e['scene_id']+'.npz')
        _, meta = w.load_pool(pool)
        D1, baseline, r1 = w.r1(root, c, panel, model, e, meta)
        D2, r2 = w.load_r2(root, c, model, e, meta, baseline)
        require((D2 is not None) == (e['N'] >= 20), 'Eligibility differs')
        calls += r2['exact_r2_subsets']
        rows.append(dict(scene_id=e['scene_id'], group=e['group'], model=model,
                         N=e['N'], K=18, exact_r2_actions=r2['exact_r2_subsets'],
                         **describe(D1, D2, baseline, 1e-5)))
        for path in (pool, pool.with_suffix('.json')):
            include(path, 'pools/'+path.name)
        for name in ('result.json', 'gains.npz'):
            include(root/'r1_reference/runs'/model/e['scene_id']/name,
                    'r1_reference/runs/'+model+'/'+e['scene_id']+'/'+name)
        include(folder/'result.json', 'runs/'+model+'/'+e['scene_id']+'/result.json')
        if D2 is not None:
            include(folder/'gains.npz', 'runs/'+model+'/'+e['scene_id']+'/gains.npz')
        inputs.append(dict(scene_id=e['scene_id'], pool_sha256=e['pool_sha256'],
                           metadata_sha256=e['metadata_sha256'],
                           r1_gains_sha256=r1['gains_sha256'],
                           r2_gains_sha256=r2.get('gains_sha256'),
                           r2_result_sha256=sha(folder/'result.json')))
        if index == 1 or index % 10 == 0:
            print('Verified selected seed %s/100 | exact actions %s/4620141' % (index, calls), flush=True)
    summary = summarize_rows(rows, groups, draws, model, c['signature'], calls)
    # Publish only after every selected scene passes original native-result checks.
    protected = [root, Path(c['pools']), Path(c['panel']).parent, Path(c['new_logs']),
                 Path(w.__file__).parent]
    out = fresh_output(output, protected)
    for item in sources:
        src = Path(item['source'])
        require(sha(src) == item['sha256'], 'Source changed during extraction: '+str(src))
        dst = out/item['archive_path']
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        require(sha(dst) == item['sha256'] and sha(src) == item['sha256'],
                'Source/copy changed: '+str(src))
    save(out/'tables/summary.json', summary)
    save(out/'tables/input_audit.json', inputs)
    write_csv(out/'tables/self_headroom_per_scene.csv', rows)
    table = []
    for population in ('eligible96', 'all100'):
        for key, record in summary[population].items():
            ci = record['descriptive_recording_bootstrap_ci95']
            table.append(dict(population=population, measure=key, mean=record['mean'],
                              ci95_low=ci[0] if ci else None, ci95_high=ci[1] if ci else None,
                              valid_scenes=record['valid_scenes'],
                              valid_recording_groups=record['valid_recording_groups']))
    write_csv(out/'tables/self_summary.csv', table)
    save(out/'tables/source_files.json', sources)
    report = ['# Completed-seed self diagnosis: '+model,
              '100 scenes / 100 parents; 96 eligible r2; 4 structural exclusions.',
              'Full exact r2 actions: 4,620,141. No inference or training performed.',
              'Primary population: identical 96 eligible scenes; scene-equal means.',
              '', '| Metric | Mean [descriptive 95% interval] |', '|---|---|']
    for key in ('baseline_ADE_m', 'J_le1_m', 'J_le2_m', 'G_le1_m', 'G_le2_m',
                'additional_r2_m', 'additional_r2_over_J0', 'r2_uniform_gain_m',
                'r2_self_top5_gain_m'):
        x = summary['eligible96'][key]
        ci = x['descriptive_recording_bootstrap_ci95']
        value = 'NA' if x['mean'] is None else '%.9f [%.9f, %.9f]' % (x['mean'], ci[0], ci[1])
        report.append('| '+key+' | '+value+' |')
    report += ['', 'Additional gain >1e-5 m: %s/96.' % summary['additional_gt_epsilon_scenes'],
               'Median additional gain: %.9f m.' % summary['median_additional_r2_m'],
               '', '## Interpretation limits'] + ['- '+x for x in summary['limitations']]
    (out/'report.md').write_text('\n'.join(report)+'\n', encoding='utf-8')
    files = {p.relative_to(out).as_posix(): sha(p) for p in sorted(out.rglob('*')) if p.is_file()}
    save(out/'completion.json', signed(dict(model=model, status='single_seed_verified_complete',
                                          source_contract_signature=c['signature'], files=files)))
    partial = archive.with_suffix(archive.suffix+'.partial')
    require(not partial.exists(), 'Partial archive exists; use a new output name')
    with tarfile.open(partial, 'w:gz') as f:
        for path in sorted(out.rglob('*')):
            if path.is_file():
                f.add(path, arcname=out.name+'/'+path.relative_to(out).as_posix())
    partial.replace(archive)
    print('\n'.join(report), flush=True)
    print('Only the selected seed has been extracted; original three-seed pipeline continues.', flush=True)
    print('Archive:', archive, flush=True)
    print('Size: %.2f MiB' % (archive.stat().st_size/1024**2), flush=True)
    print('SHA256:', sha(archive), flush=True)
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', default='/root/autodl-tmp/val_r2_three_seed_workspace_v1')
    parser.add_argument('--model', default=MODEL, choices=w.IDS)
    parser.add_argument('--output', default='/root/autodl-tmp/val_r2_seed20261003_early_v1')
    args = parser.parse_args()
    try:
        extract(args.workspace, args.output, args.model)
    except Exception as exc:
        print('Stopped without altering source results: '+str(exc), file=sys.stderr, flush=True)
        raise
