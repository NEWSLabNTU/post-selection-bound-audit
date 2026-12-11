"""Frozen scene-level future lookup by token; native-only actors use existing CV fallback."""
from pathlib import Path
import numpy as np
from .common import read, write, sha, require, load_npz, save_npz, digest, commit, verify_commit
from .panel import panel, require_alignment
from .features import recover_future16, build184
from .legacy_core import cv_predictions, future_features
from . import native_inputs


def native_descriptors(sf_tokens, sf_descriptors, wf_tokens, wf_inputs):
    output = future_features(wf_inputs, cv_predictions(wf_inputs))
    lookup = {token: j for j, token in enumerate(sf_tokens)}
    extra = []
    for j, token in enumerate(wf_tokens):
        if token in lookup:
            output[j] = sf_descriptors[lookup[token]]
        else:
            require(not wf_inputs['skill_eligible'][j],
                    'Native-only eligible vehicle requires frozen cross-fit motion inference, never silently CV-fallback')
            extra.append(token)
    return output.astype(np.float32), extra


def feature_contract(c, p, model, f, part, sid, donor):
    values = [p['contract'], model, f, part, sid, sha(donor),
              sha(Path(c['sf_source']) / 'prepared' / sid / 'inputs.npz')]
    if model == 'WF':
        values.append(sha(Path(c['run_root']) / 'native_inputs/WF' / (sid + '.npz')))
    return digest(values)


def prepare_features(c):
    p = panel(c)
    require_alignment(c)
    native_inputs.prepare(c)
    source, v2 = Path(c['sf_source']), Path(c['sf_v2_workspace'])
    root = Path(c['run_root'])
    rows = []
    by_id = {e['scene_id']: e for e in p['entries']}
    for f in range(5):
        split = p['splits'][str(f)]
        for part, key in (('train', 'outer_train'), ('test', 'outer_test')):
            for sid in split[key]:
                inp = load_npz(source / 'prepared' / sid / 'inputs.npz')
                donor = v2 / 'folds' / str(f) / 'features' / part / (sid + '.npz')
                x = load_npz(donor)['X'].astype(np.float32)
                desc = recover_future16(x, by_id[sid]['N'])
                reconstructed = build184(inp, desc, 18)
                require(np.allclose(reconstructed, x, atol=1e-5, rtol=0), 'SF184 feature reproduction failed: ' + sid)
                wf_inp, metadata = native_inputs.load(c, sid)
                wf_desc, extra = native_descriptors(metadata['original_SF_tokens'], desc, metadata['native_tokens'], wf_inp)
                for model, inputs, descriptors in (('SF', inp, desc), ('WF', wf_inp, wf_desc)):
                    k = c['K'][model]
                    out = root / 'features' / model / str(f) / part / (sid + '.npz')
                    contract = feature_contract(c, p, model, f, part, sid, donor)
                    if out.with_suffix('.json').exists():
                        verify_commit(out.with_suffix('.json'), contract)
                    else:
                        save_npz(out, X=build184(inputs, descriptors, k))
                        commit(out.with_suffix('.json'), contract, [out], donor=str(donor), donor_sha256=sha(donor),
                               future_frontend='same_frozen_scene_future_lookup_by_token_plus_existing_nonvehicle_CV',
                               native_only_CV_tokens=extra if model == 'WF' else [], K=k, N=p['native_N'][model][sid])
                rows.append(dict(scene_id=sid, fold=f, part=part, donor_sha256=sha(donor),
                                 SF_reconstruction_max_error=float(np.abs(reconstructed - x).max()),
                                 WF_N=len(metadata['native_tokens']), WF_native_only_CV_tokens=extra))
    write(root / 'audit/feature_provenance.json', dict(contract=p['contract'], passed=True,
          rows=rows, shared_frozen_frontend=True, normalization='LayerNorm184_only',
          motion_crossfit_split_verified=True, raw_GT_access_during_feature_construction=False,
          common_actor_forecasts='Identical frozen original scene proxies, not recomputed when downstream pool changes',
          native_only_forecasts='Existing observable CV fallback, assert noneligible for skill'))
    print('Prepared native SF/WF184 features, token-aligned frozen futures, no extra feature.', flush=True)


def feature(c, model, f, part, sid):
    path = Path(c['run_root']) / 'features' / model / str(f) / part / (sid + '.npz')
    record = read(path.with_suffix('.json'))
    require(sha(record['donor']) == record['donor_sha256'], 'Frozen donor features changed')
    p = panel(c, False)
    contract = feature_contract(c, p, model, f, part, sid, record['donor'])
    verify_commit(path.with_suffix('.json'), contract)
    return load_npz(path)['X']
