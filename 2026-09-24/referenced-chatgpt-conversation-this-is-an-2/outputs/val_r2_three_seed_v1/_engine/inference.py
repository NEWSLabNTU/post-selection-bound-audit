"""Sequential model inference, legacy-cache validation and scene-level resume."""
import os
import time
import hashlib
import json
from pathlib import Path

import numpy as np

from .common import (align_matrix, digest_json, load_pool, read_json, sha256,
                     validate_panel, write_json)
from .core import action


def model_spec(config, model_id):
    models = read_json(config)['models']
    found = [m for m in models if m['id'] == model_id]
    if len(found) != 1 or not found[0].get('enabled', False):
        raise ValueError('Model missing, duplicate or disabled: ' + model_id)
    return found[0]


def code_hashes(root, include_diagnostics=False):
    root = Path(root)
    paths = sorted((root/'Wayformer').glob('*.py'))
    if include_diagnostics:
        paths += sorted((root/'diagnostics').glob('*.py'))
    if not paths:
        raise ValueError('No audited source modules in ' + str(root))
    return {str(p.relative_to(root)).replace('\\','/'): sha256(p) for p in paths}


def canonical_subset(k, row, column):
    return tuple(sorted(set(range(k)) - {row} | {k+column}))


def audit_repeats(score, D, baseline, k, epsilon):
    """Audit baseline and selected/extreme/near-threshold interventions."""
    repeats = [float(score(tuple(range(k)))['J']) for _ in range(3)]
    if not np.isfinite(repeats).all() or any(j < 0 for j in repeats):
        raise ValueError('Repeated baseline returned nonfinite/negative ADE')
    checked = []
    flat_indices = {int(D.argmax()), int(D.argmin()),
                    int(np.abs(D-epsilon).argmin())}
    for index in sorted(flat_indices):
        row, col = np.unravel_index(index, D.shape)
        subset = canonical_subset(k, int(row), int(col))
        js = [float(score(subset)['J']) for _ in range(2)]
        if not np.isfinite(js).all() or any(j < 0 for j in js):
            raise ValueError('Repeated intervention returned nonfinite/negative ADE')
        expected = baseline - float(D[row,col])
        checked.append(dict(out_index=int(row), in_column=int(col), J=js,
                            stored_J=expected, max_abs_delta=max(abs(j-expected) for j in js)))
    worst = max([abs(j-baseline) for j in repeats] + [x['max_abs_delta'] for x in checked])
    if worst > epsilon:
        raise ValueError(f'Repeated/replayed inference discrepancy {worst:.3g} exceeds {epsilon:.3g}')
    return dict(baseline_repeat_J=repeats, intervention_repeats=checked,
                max_abs_delta=worst, epsilon_m=epsilon)


def legacy_scene(root, entry, meta, spec, live_code):
    """Only reuse a fully proven checkpoint/pool/code-identical old result."""
    root = Path(root)
    manifest = read_json(root/'run_manifest.json')
    old_provenance={key:value for key,value in manifest.items() if key!='signature'}
    old_signature=hashlib.sha256(json.dumps(old_provenance,sort_keys=True).encode()).hexdigest()
    if old_signature != manifest.get('signature'):
        raise ValueError('Legacy manifest signature does not prove its provenance')
    if manifest['checkpoint_sha256'] != sha256(spec['checkpoint']):
        raise ValueError('Legacy cache belongs to a different checkpoint')
    for field, path_field in [('vae_sha256','vae_weights'), ('z_stats_sha256','z_stats')]:
        path = spec.get(path_field)
        live = sha256(path) if path else None
        if manifest.get(field) != live:
            raise ValueError('Legacy external-weight/statistics provenance mismatch: '+field)
    source_code={name.replace('\\','/'):value for name,value in manifest['code_sha256'].items()}
    if set(source_code) != set(live_code):
        raise ValueError('Legacy source-code inventory differs from the current complete inventory')
    for name, expected in source_code.items():
        # Canonical path keys work across Linux and Windows without weakening hashes.
        name = name.replace('\\','/')
        if name not in live_code or live_code[name] != expected:
            raise ValueError('Legacy runtime source changed: '+name)
    f = root/entry['scene_id']
    r = read_json(f/'result.json')
    if r.get('status') != 'complete' or r['run_signature'] != manifest['signature']:
        raise ValueError('Legacy scene incomplete or signature mismatch')
    if r['pool_sha256'] != entry['pool_sha256'] or sha256(f/'gains.npz') != r['gains_sha256']:
        raise ValueError('Legacy pool/gain checksum mismatch')
    with np.load(f/'gains.npz', allow_pickle=False) as z:
        D = align_matrix(z['D'],z['out_tokens'],z['in_tokens'],meta)
    if r['r1_subsets'] != D.size:
        raise ValueError('Legacy matrix is not a full r=1 enumeration')
    j=float(r['baseline']['J'])
    if not np.isfinite(j) or j < 0 or np.any(j-D < -1e-5):
        raise ValueError('Legacy matrix contains impossible trajectory errors')
    return D, j, dict(result_sha256=sha256(f/'result.json'),
            manifest_sha256=sha256(root/'run_manifest.json'), gains_sha256=r['gains_sha256'])


def infer(args):
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
    from .adapters import create_adapter
    import torch
    panel = validate_panel(args.panel, args.pools)
    spec = model_spec(args.config, args.model)
    if spec.get('kind') == 'direct_wayformer' and not spec.get('contract_verified'):
        raise ValueError('Direct model requires probe + explicit verified prediction contract first')
    live_code = code_hashes(spec['project_root'], include_diagnostics=spec['kind']=='skillformer')
    provenance = dict(protocol='oracle_transfer_r1_v1', model=spec,
        checkpoint_sha256=sha256(spec['checkpoint']), code_sha256=live_code,
        vae_sha256=sha256(spec['vae_weights']) if spec.get('vae_weights') else None,
        z_stats_sha256=sha256(spec['z_stats']) if spec.get('z_stats') else None,
        panel_signature=panel['signature'], device=args.device, seed=panel['seed'],
        torch_version=torch.__version__, numpy_version=np.__version__,
        runtime_gpu=torch.cuda.get_device_name(args.device) if str(args.device).startswith('cuda') else None,
        decision_epsilon_m=panel['decision_epsilon_m'],
        harness_sha256={p.name:sha256(p) for p in sorted(Path(__file__).parent.glob('*.py'))})
    signature = digest_json(provenance)
    destination = Path(args.output)/args.model
    destination.mkdir(parents=True, exist_ok=True)
    manifest_path = destination/'run_manifest.json'
    if manifest_path.exists() and read_json(manifest_path)['signature'] != signature:
        raise ValueError('Resume configuration/environment changed; use a new output directory')
    model = create_adapter(spec,args.device,panel['seed'])
    write_json(manifest_path,dict(signature=signature,**provenance,adapter=model.identity_info))
    eps = panel['decision_epsilon_m']
    for entry in panel['entries']:
        scene_id = entry['scene_id']
        a,m = load_pool(Path(args.pools)/(scene_id+'.npz'))
        folder = destination/scene_id
        completion = folder/'result.json'
        if completion.exists():
            old=read_json(completion)
            if old.get('status') != 'complete' or old['signature'] != signature or old['pool_sha256'] != entry['pool_sha256']:
                raise ValueError('Completed scene has different provenance')
            if old.get('metadata_sha256') != entry['metadata_sha256'] or old.get('panel_signature') != panel['signature']:
                raise ValueError('Completed scene has different metadata or panel')
            if old.get('scene_id') != scene_id or old.get('model') != args.model:
                raise ValueError('Completed scene/model identity differs')
            if sha256(folder/'gains.npz') != old['gains_sha256']:
                raise ValueError('Completed scene matrix damaged')
            with np.load(folder/'gains.npz',allow_pickle=False) as z:
                previous_D=align_matrix(z['D'],z['out_tokens'],z['in_tokens'],m)
            if old.get('r1_subsets') != previous_D.size or not np.isfinite(old.get('baseline_ADE',float('nan'))):
                raise ValueError('Completed scene has inconsistent statistics')
            if old['baseline_ADE']<0 or np.any(old['baseline_ADE']-previous_D < -eps):
                raise ValueError('Completed scene has impossible trajectory errors')
            print(args.model,scene_id,'resumed',flush=True)
            continue
        start=time.perf_counter()
        score=model.bind(a,m)
        baseline=float(score(tuple(range(m['K'])))['J'])
        if not np.isfinite(baseline) or baseline < 0:
            raise ValueError('Invalid baseline ADE')
        reuse=spec.get('reuse_results')
        if reuse:
            D,old_base,legacy=legacy_scene(reuse,entry,m,spec,live_code)
            if abs(old_base-baseline) > eps:
                raise ValueError('Legacy and current baseline differ beyond declared tolerance')
            # Store the actual cached baseline used to define D; log current one.
            audit=audit_repeats(score,D,old_base,m['K'],eps)
            baseline_used=old_base
            forwards=D.size
            source='validated_legacy_cache'
        else:
            D=np.empty((m['K'],m['N']-m['K']),dtype=float)
            for row in range(m['K']):
                for col in range(m['N']-m['K']):
                    j=float(score(canonical_subset(m['K'],row,col))['J'])
                    if not np.isfinite(j) or j < 0:
                        raise ValueError('Nonfinite/negative intervention ADE')
                    D[row,col]=baseline-j
                print(f'{args.model} {scene_id} swap rows {row+1}/{m["K"]}',flush=True)
            audit=audit_repeats(score,D,baseline,m['K'],eps)
            baseline_used=baseline;legacy=None;forwards=D.size;source='fresh_exact_r1'
        best,g=action(D,eps)
        folder.mkdir(parents=True,exist_ok=True)
        temporary=folder/'gains.tmp'
        with temporary.open('wb') as f:
            np.savez_compressed(f,D=D,out_tokens=np.asarray(m['agent_tokens'][:m['K']],dtype=str),
                                in_tokens=np.asarray(m['agent_tokens'][m['K']:],dtype=str))
        temporary.replace(folder/'gains.npz')
        result=dict(status='complete',scene_id=scene_id,model=args.model,signature=signature,
            panel_signature=panel['signature'],pool_sha256=entry['pool_sha256'],
            metadata_sha256=entry['metadata_sha256'],baseline_ADE=baseline_used,
            current_baseline_ADE=baseline,G1=g,chosen_action=best,r1_subsets=forwards,
            gains_sha256=sha256(folder/'gains.npz'),mode_rule='single_or_highest_model_score',
            result_source=source,legacy_provenance=legacy,numerical_audit=audit,
            elapsed_seconds=time.perf_counter()-start)
        write_json(completion,result)
        print(args.model,scene_id,'complete',source,f'{result["elapsed_seconds"]:.1f}s',flush=True)
