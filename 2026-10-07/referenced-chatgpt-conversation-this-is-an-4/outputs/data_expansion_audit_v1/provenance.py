"""Audit existing model provenance only; never open newly downloaded databases."""
import csv, hashlib, json, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return h.hexdigest()

def write(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def assert_gate(path, operation):
    gate = read(path)
    if not gate['allowed_operations'].get(operation, False):
        raise RuntimeError('Provenance gate closed: ' + operation)

def main():
    partition = read(ROOT/'NEW_DATA_PARTITION.json')
    new = {x['group'] for x in partition['rows']}
    assert len(new) == 100
    teacher = read(ROOT/'prior_v4_teacher.json')
    usage = read(ROOT/'usage_sources.json')
    inventory = read(ROOT/'inventory_usage_audit.json')
    wf = read(ROOT/'WF_CACHE_TOKEN_AUDIT.json')
    sf_meta = read(ROOT/'SF_CHECKPOINT_METADATA.json')
    wf_meta = read(ROOT/'WF_CHECKPOINT_METADATA.json')
    old_ids = set().union(*(set(p['train_ids']) for p in teacher['policies']))
    assert len(old_ids) == 100
    old_groups = set(usage['old100']['groups'])
    assert len(old_groups) == 100 and not new.intersection(old_groups)
    known52 = set(inventory['known_mini52'])
    assert not new.intersection(known52)
    sources = {}
    for n in ['NEW_DATA_PARTITION.json','prior_v4_teacher.json','usage_sources.json','inventory_usage_audit.json','WF_CACHE_TOKEN_AUDIT.json','WSL_TRAINING_EVIDENCE.json','SF_CHECKPOINT_METADATA.json','WF_CHECKPOINT_METADATA.json']:
        sources[str(ROOT/n)] = sha(ROOT/n)
    def source(path):
        path = Path(path)
        sources[str(path)] = sha(path)
        return read(path)
    sf_root = BASE/'controlled_seed_workspace_v1_1'
    contract = source(sf_root/'training_contract.json')
    manifest = source(sf_root/'data_manifest.json')
    completed = source(sf_root/'runs/seed_20261003/complete.json')
    sf_spec = teacher['specs']['SF']
    actual_sf_sha = sha(sf_spec['checkpoint'])
    assert actual_sf_sha == completed['checkpoint_sha256'] == sf_spec['checkpoint_sha256']
    assert contract['signature'] == completed['contract_signature']
    assert contract['data_manifest_signature'] == manifest['signature']
    embedded = sf_meta['controlled_training']
    assert embedded, 'SF embedded controlled-training metadata missing'
    # Preserve exact embedded contract, and its link rather than assume serialization.
    assert contract['signature'] in json.dumps(embedded)
    sf_train = set(manifest['parent_roles']['train'])
    sf_dev = set(manifest['parent_roles']['dev'])
    assert not sf_train.intersection(sf_dev)
    assert not new.intersection(sf_train | sf_dev)
    wf_spec = teacher['specs']['WF']
    assert sha(wf_spec['checkpoint']) == wf_spec['checkpoint_sha256']
    wf_groups = set().union(*(set(v) for v in wf['group_scope'].values()))
    assert not new.intersection(wf_groups)
    assert wf['current_cache_not_historical_checkpoint_bound']
    donor_checks = []
    for d in teacher['donors']:
        meta = source(Path(d['path']).with_suffix('.json'))
        assert sha(d['path']) == d['sha256'] == meta['sha256']
        assert set(meta['contract']['train_ids']) == set(d['train_scene_ids'])
        assert set(d['train_scene_ids']) <= old_ids
        assert set(d['train_recordings']) <= old_groups
        donor_checks.append(dict(fold=d['fold'],sha256=d['sha256'],direct_fit_recordings=d['train_recordings']))
    policy_checks = []
    for p in teacher['policies']:
        assert sha(p['checkpoint']) == p['sha256']
        assert len(p['train_ids']) == 80 and set(p['train_ids']) <= old_ids
        policy_checks.append(dict(policy_id=p['policy_id'],sha256=p['sha256'],train_ids=p['train_ids']))
    risk_checks = []
    risk_roots = [BASE/'selector_risk_veto_v1/results/outer', BASE/'selector_selection_conditioned_v1/results/outer']
    for r in risk_roots:
        for path in sorted(r.glob('**/complete.json')):
            meta = source(path)
            assert set(meta['train_ids']) <= old_ids
            assert set(meta['validation_ids']) <= old_ids
            assert not set(meta['train_ids']).intersection(meta['validation_ids'])
            model_files = {k:v for k,v in meta['files'].items() if k.endswith('/model.pt')}
            assert model_files
            workspace = r.parent.parent
            for rel, expected_sha in model_files.items():
                assert sha(workspace/rel) == expected_sha
            risk_checks.append(dict(metadata=str(path),arm=meta.get('arm','R0'),model=meta['model'],fold=meta['fold'],seed=meta['seed'],contract=meta['contract'],train_ids=meta['train_ids'],validation_ids=meta['validation_ids'],model_SHA256_verified=True,saved_files=meta['files']))
    assert len(donor_checks) == 5 and len(policy_checks) == 60 and len(risk_checks) == 90
    vae = sf_spec['vae_weights']; z = sf_spec['z_stats']
    dependency_hashes = dict(VAE=sha(vae),z_statistics=sha(z))
    assert dependency_hashes['VAE'] == '2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30'
    assert dependency_hashes['z_statistics'] == '13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9'
    audit = dict(
        UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        all_new_recordings_disjoint_from_known_history=True,
        SF_direct_training_binding_verified=True,
        SF_train_recordings=sorted(sf_train), SF_dev_recordings=sorted(sf_dev),
        SF_checkpoint_sha256=actual_sf_sha, SF_embedded_controlled_training=embedded,
        WF_checkpoint_sha256=wf_spec['checkpoint_sha256'],
        WF_current_cache_recordings=sorted(wf_groups),
        WF_current_cache_train_count=len(wf['group_scope']['train']),
        WF_current_cache_val_count=len(wf['group_scope']['val']),
        WF_checkpoint_to_historical_cache_binding_verified=False,
        WF_DATA_PATH_not_serialized=wf_meta['config_fields'].get('DATA_PATH'),
        VAE_z_known_exclusion_scope=sorted(known52), dependency_SHA256=dependency_hashes,
        VAE_complete_historical_training_binding_verified=False,
        z_complete_historical_statistics_binding_verified=False,
        motion_donors=donor_checks, frozen_selectors=policy_checks, risk_training_metadata=risk_checks,
        direct_motion_selector_risk_fit_scope='old100 only; inherited dependency history unresolved',
        selection_calibration_scope='historical protocols confined to old100; no new100 accessed',
        source_file_SHA256=sources,
        unresolved=['WF checkpoint-bound historical training/development cache version', 'VAE checkpoint-bound full training/validation trajectory source manifest', 'z-statistics source trajectory manifest and preprocessing ancestry'],
        new_DB_SQL_queries=0, new_label_access=False, model_forward=False, GPU_used=False,
        unknown_is_not_clean=True, unknown_is_not_proven_overlap=True,
        strict_pipeline_unseen_certified=False)
    write(ROOT/'MODEL_PROVENANCE_AUDIT.json',audit)
    rows = []
    for p in partition['rows']:
        rows.append(dict(recording=p['group'],city=p['city'],vehicle_day=p['vehicle_day'],partition=p['partition'],
          SF_backbone_direct_fit='verified_disjoint',
          WF_current_train_dev_cache='snapshot_disjoint_historical_binding_unresolved',
          VAE_frontend='known52_scope_disjoint_full_history_unresolved',
          z_statistics='known52_scope_disjoint_full_history_unresolved',
          motion_donor_direct_fit='verified_disjoint_inherited_history_unresolved',
          selector_direct_fit='frozen_manifest_disjoint_inherited_history_unresolved',
          risk_direct_fit='metadata_disjoint_inherited_history_unresolved',
          stopping_normalization_calibration='old100_protocol_scope_disjoint_inherited_history_unresolved',
          used_for_known_train=False,used_for_known_development=False,
          sealed_confirmation=p['partition']=='sealed_confirmation',
          not_in_known_history=True,complete_upstream_unseen_certified=False,
          gain_headroom_or_performance_evaluation_allowed=False))
    with (ROOT/'100_recordings_historical_usage.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    gate=dict(schema=1,status='CLOSED_PENDING_UPSTREAM_PROVENANCE',
        data_integrity_passed=True,known_recording_overlap=0,
        upstream_unseen_certified=False,unresolved=audit['unresolved'],
        recording_table_sha256=sha(ROOT/'100_recordings_historical_usage.csv'),
        model_audit_sha256=sha(ROOT/'MODEL_PROVENANCE_AUDIT.json'),
        allowed_operations=dict(byte_integrity=True,source_metadata_audit=True,download=True,
          scene_eligibility=False,feature_extraction=False,model_forward=False,gain_generation=False,
          headroom_evaluation=False,selector_evaluation=False,risk_training=False,confirmation_label_access=False),
        unlock_conditions=['Recover complete checkpoint-bound historical sources proving disjointness',
          'OR explicit user acceptance of ordinary DEVELOPMENT-only scope with residual uncertainty; sealed confirmation remains closed'],
        automatic_unlock_on_train_split_name=False,unknown_treated_as_clean=False)
    write(ROOT/'PROVENANCE_GATE.json',gate)
    for op in ['gain_generation','model_forward','headroom_evaluation','confirmation_label_access']:
        try: assert_gate(ROOT/'PROVENANCE_GATE.json',op)
        except RuntimeError: pass
        else: raise AssertionError('Closed gate wrongly allowed '+op)
    print('PROVENANCE_TABLE_COMPLETE',len(rows),'SF_DIRECT_BOUND',len(sf_train),len(sf_dev),'WF_CACHE_SNAPSHOT',len(wf_groups),'DONORS',len(donor_checks),'SELECTORS',len(policy_checks),'RISK_META',len(risk_checks),'GATE_CLOSED')

if __name__ == '__main__':
    main()
