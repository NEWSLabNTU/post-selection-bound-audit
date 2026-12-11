"""Lock the existing SF scene tokens, anchors, group folds and iteration order."""
from pathlib import Path
import numpy as np
from .common import read, write, sha, digest, require, load_npz, identity


def lock(c):
    root = Path(c['run_root'])
    source = Path(c['sf_source'])
    v2 = Path(c['sf_v2_workspace'])
    p = read(source / 'protocol.json')
    entries = p['entries']
    require(len(entries) == 100 and len({e['scene_id'] for e in entries}) == 100,
            'Exactly the original SF100 required')
    require(len({(e['scenario_token'], e['timestamp_us']) for e in entries}) == 100, 'Duplicate scene anchors')
    require(len({e['group'] for e in entries}) == 100, 'Expected one scene per original parent log')
    require(c['models']['SF']['checkpoint_sha256'] == p['checkpoint_sha256'], 'SF model identity changed')
    require(set(p['folds']) == {e['scene_id'] for e in entries}, 'Incomplete folds')
    expected_source = p['code_sha256']
    packaged = Path(__file__).absolute().parents[1] / 'legacy/skill_future_selector_v1_1'
    require(all(sha(packaged / name) == h for name, h in expected_source.items()), 'Original feature dependency changed')
    v2p = read(v2 / 'protocol.json')
    require(v2p['source_signature'] == p['signature'] and v2p['folds'] == p['folds'], 'v2 is not the corrected SF source/folds')
    v2pack = Path(__file__).absolute().parents[1] / 'legacy/skill_context_selector_v2'
    require(all(sha(v2pack / name) == h for name, h in v2p['code_sha256'].items()), 'Frozen frontend code differs')
    for key in ('checkpoint_sha256', 'vae_sha256', 'z_stats_sha256'):
        require(v2p[key] == p[key], 'Frontend/backbone asset identity differs: ' + key)
    hashes, splits = {}, {}
    native_N = {'SF': {}, 'WF': {}}
    for fold in range(5):
        path = v2 / 'folds' / str(fold) / 'splits.json'
        s = read(path)
        train, test = s['outer_train'], s['outer_test']
        require(len(train) == len(set(train)) == 80 and len(test) == len(set(test)) == 20, 'Fold80/20 changed')
        train_set, test_set = set(train), set(test)
        require(train_set.isdisjoint(test_set) and train_set | test_set == set(p['folds']), 'Scene leakage')
        require(test_set == {sid for sid, f in p['folds'].items() if f == fold}, 'Fold identity changed')
        groups = {e['scene_id']: e['group'] for e in entries}
        require({groups[x] for x in train}.isdisjoint({groups[x] for x in test}), 'Parent log leakage')
        predicted = []
        for inner in s['inner']:
            a, b = set(inner['train_ids']), set(inner['predict_ids'])
            require(a.isdisjoint(b) and a | b == train_set and len(a) == 60 and len(b) == 20,
                    'Invalid motion cross-fit domain')
            predicted.extend(inner['predict_ids'])
        require(len(predicted) == len(set(predicted)) == 80 and set(predicted) == train_set,
                'Incomplete cross-fit coverage')
        splits[str(fold)] = s
        hashes[str(path)] = sha(path)
    for e in entries:
        sid = e['scene_id']
        npz = Path(c['pools_root']) / (sid + '.npz')
        meta = npz.with_suffix('.json')
        require(sha(npz) == e['pool_sha256'] and sha(meta) == e['metadata_sha256'], 'Original pool fingerprint changed: ' + sid)
        m, a = read(meta), load_npz(npz)
        require(m['scene_id'] == sid and m['scenario_token'] == e['scenario_token']
                and int(m['timestamp_us']) == e['timestamp_us'], 'Scene token/anchor mismatch')
        require(m['agent_tokens'] == list(dict.fromkeys(m['agent_tokens'])) and len(m['agent_tokens']) == e['N'], 'Bad tokens')
        require(e['N'] >= 18 and a['pool'].shape == (e['N'], 20, 9), 'Below native SF budget')
        require(np.array_equal(a['baseline_agents'], np.concatenate([a['ego'][None], a['pool'][:18]])), 'SF native baseline mismatch')
        hashes[str(npz)] = sha(npz)
        hashes[str(meta)] = sha(meta)
        native_N['SF'][sid] = e['N']
        wf_path = Path(c['wf_pools_root']) / (sid + '.npz')
        wf_meta = wf_path.with_suffix('.json')
        wm = read(wf_meta)
        require(wm['scene_id'] == sid and wm['scenario_token'] == e['scenario_token']
                and wm['timestamp_us'] == e['timestamp_us'] and wm['K'] == 19,
                'WF scene anchor or native budget differs')
        require(sha(wf_path) == wm['npz_sha256'], 'WF native pool changed')
        require(wm['N'] >= 19 and len(set(wm['agent_tokens'])) == wm['N'], 'Bad WF native token domain')
        native_N['WF'][sid] = wm['N']
        hashes[str(wf_path)] = sha(wf_path)
        hashes[str(wf_meta)] = sha(wf_meta)
        for name in ('inputs.npz', 'gains.npz'):
            f = source / 'prepared' / sid / name
            hashes[str(f)] = sha(f)
    result = dict(version=2, comparison_protocol='within_backbone_native_pools', native_N=native_N,
                  contract=identity(c), source_protocol_sha256=sha(source / 'protocol.json'),
                  v2_protocol_sha256=sha(v2 / 'protocol.json'), entries=entries, folds=p['folds'],
                  splits=splits, files=hashes, scene_order=[e['scene_id'] for e in entries],
                  K=c['K'], metric=c['metric'], no_replacement_scenes=True)
    result['signature'] = digest(result)
    path = root / 'panel.json'
    if path.exists():
        require(read(path) == result, 'Panel is already locked to different inputs/config')
    else:
        write(path, result)
    print('Locked original SF100, same five grouped folds, no scene replacement.', flush=True)
    return result


def panel(c, verify_files=True):
    p = read(Path(c['run_root']) / 'panel.json')
    require(p['contract'] == identity(c) and p['signature'] == digest({k: v for k, v in p.items() if k != 'signature'}),
            'Panel config/signature changed')
    require(p['source_protocol_sha256'] == sha(Path(c['sf_source']) / 'protocol.json'), 'SF source protocol changed')
    require(p['v2_protocol_sha256'] == sha(Path(c['sf_v2_workspace']) / 'protocol.json'), 'Frontend protocol changed')
    if verify_files:
        for path, h in p['files'].items():
            require(sha(path) == h, 'Locked file changed: ' + path)
    return p


def scene(c, entry, model):
    path = Path(c['pools_root']) / (entry['scene_id'] + '.npz')
    arrays, meta = load_npz(path), read(path.with_suffix('.json'))
    if model == 'WF':
        wf = Path(c['wf_pools_root']) / (entry['scene_id'] + '.npz')
        w, m = load_npz(wf), read(wf.with_suffix('.json'))
        require(sha(wf) == m['npz_sha256'], 'WF exported pool changed')
        require(m['scenario_token'] == meta['scenario_token'] and m['timestamp_us'] == meta['timestamp_us'], 'WF scene differs')
        arrays = w
        meta = m
    return dict(entry=entry, arrays=arrays, metadata=meta)


def alignment(c):
    p = panel(c)
    rows = []
    for entry in p['entries']:
        row = dict(scene_id=entry['scene_id'], scenario_token=entry['scenario_token'], status='failed',
                   differences=[], fatal_differences=[])
        try:
            s, w = scene(c, entry, 'SF'), scene(c, entry, 'WF')
            a, b = s['arrays'], w['arrays']
            x, y = s['metadata']['agent_tokens'], w['metadata']['agent_tokens']
            row.update(SF_N=len(x), WF_N=len(y), sf_only=sorted(set(x) - set(y)), wf_only=sorted(set(y) - set(x)))
            row['same_candidate_membership'] = set(x) == set(y)
            row['same_candidate_order'] = x == y
            if x != y:
                row['differences'].append('candidate membership or native distance ordering differs')
            if len(x) == len(y) and set(x) == set(y):
                ix = [y.index(t) for t in x]
                for key in ('pool',):
                    error = float(np.abs(a[key] - b[key][ix]).max())
                    row[key + '_max_error'] = error
                    if error > c['tolerances']['input']:
                        row['differences'].append(key + ' tensor differs')
            for key in ('ego', 'matrix', 'labels'):
                if a[key].shape != b[key].shape:
                    row['differences'].append(key + ' shape differs')
                    row['fatal_differences'].append(key + ' shape differs')
                else:
                    error = float(np.abs(a[key] - b[key]).max())
                    row[key + '_max_error'] = error
                    if error > c['tolerances']['input']:
                        row['differences'].append(key + ' differs')
                        row['fatal_differences'].append(key + ' differs')
            expected = np.concatenate([b['ego'][None], b['pool'][:19]])
            if not np.array_equal(expected, b['baseline_agents']):
                row['differences'].append('WF native Top19 baseline is not pool prefix')
                row['fatal_differences'].append('WF native Top19 baseline is not pool prefix')
            row['status'] = ('failed' if row['fatal_differences'] else
                             'passed_with_native_pool_differences' if row['differences'] else 'passed')
        except Exception as exc:
            row['differences'].append(type(exc).__name__ + ': ' + str(exc))
            row['fatal_differences'].append(type(exc).__name__ + ': ' + str(exc))
        rows.append(row)
    wf_files = {}
    for entry in p['entries']:
        for extension in ('.npz', '.json'):
            path = Path(c['wf_pools_root']) / (entry['scene_id'] + extension)
            if path.exists():
                wf_files[str(path)] = sha(path)
    report = dict(contract=p['contract'], scenes=rows, passed=all(not r['fatal_differences'] for r in rows), files=wf_files,
                  strict_pool_equal=all(not r['differences'] for r in rows),
                  main_experiment_pool_policy='each_backbone_native_pool',
                  relevance_same_membership_scenes=[r['scene_id'] for r in rows if r.get('same_candidate_membership')],
                  requested_scenes=100, replacement_scenes=0)
    write(Path(c['run_root']) / 'audit/alignment.json', report)
    require(report['passed'], 'Scene/target/native baseline audit failed; candidate differences alone do not stop main experiments')
    return report


def require_alignment(c):
    r = read(Path(c['run_root']) / 'audit/alignment.json')
    require(r['contract'] == identity(c) and r['passed'] and len(r['scenes']) == 100, 'Run full alignment audit first')
    for file, h in r['files'].items():
        require(sha(file) == h, 'Aligned WF pool changed: ' + file)
    return r
