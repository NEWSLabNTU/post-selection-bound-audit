"""Audit persisted records; never import torch, open native DBs or load weights."""
from pathlib import Path
import numpy as np

from ._legacy.common import read_json, digest_json, sha256, load_pool, validate_panel
from ._legacy.inputs_old import audit_inputs
from ._legacy.result_checks import load_manifest, load_result, require

MODEL_IDS = ('skillformer_v3','skillformer_v2','direct_wayformer')
EXPECTED_CONFIRMATION_PANEL = '3bc7303c5ca0d8333040a51972743e1dcf1d640c1e007495790930bee4bbb9a0'


def verify_signature(value):
    require(digest_json({k:v for k,v in value.items() if k!='signature'})==value.get('signature'),
            'Signed JSON fingerprint differs')
    return value


def confirmation_inputs(workspace):
    root=Path(workspace).resolve()
    panel_path=root/'panel/panel.json'
    panel=validate_panel(panel_path,root/'pools')
    require(panel.get('confirmation_protocol')=='independent_recording_transfer_confirmation_v1'
        and panel.get('seed')==20260930 and panel.get('decision_epsilon_m')==1e-5,
        'Unexpected original confirmation protocol/seed/epsilon')
    require(panel.get('signature')==EXPECTED_CONFIRMATION_PANEL,
            'Use the original locked confirmation100 panel; do not silently substitute scenes')
    entries=panel['entries']
    require(panel['size']==100 and len(entries)==100 and len({e['group'] for e in entries})==100,
            'Require 100 frozen scenes from 100 independent recordings')
    require(panel.get('model_inference_performed') is False and
        not set(panel['excluded_recordings']).intersection(e['group'] for e in entries),
        'Panel freeze/recording independence differs')
    require(panel['total_r1_swaps']==33624 and sum(e['K']*(e['N']-e['K']) for e in entries)==33624,
            'Full shell enumeration count differs')
    config=verify_signature(read_json(root/'models.json'))
    binding=verify_signature(read_json(root/'results/confirmation_binding.json'))
    require(binding['config_signature']==config['signature'] and
        binding['panel_signature']==panel['signature'] and
        binding['config_file_sha256']==sha256(root/'models.json') and
        binding['panel_file_sha256']==sha256(panel_path), 'Persisted inference binding differs')
    gate_path=root/'replay/replay_gate.json'
    gate=verify_signature(read_json(gate_path))
    require(binding['replay_gate_sha256']==sha256(gate_path) and
        gate['status']=='passed' and gate['config_signature']==config['signature'] and
        gate['device']==binding['device'], 'Replay gate differs')
    for m in MODEL_IDS:
        path=gate_path.parent/(m+'.json')
        require(sha256(path)==gate['records'][m], 'Replay record hash differs: '+m)
        row=verify_signature(read_json(path))
        require(row['status']=='passed' and row['model']==m and
            row['config_signature']==config['signature'] and row['device']==gate['device'] and
            row['runtime']==gate['runtime'] and row['hardware']==gate['hardware'],
            'Replay record identity differs: '+m)
    plan=verify_signature(read_json(root/'inventory/candidate_plan.json'))
    require(plan['signature']==panel['candidate_plan_signature'] and
        plan['excluded_recordings']==panel['excluded_recordings'] and
        sha256(root/'pools/extraction_audit.json')==panel['extraction_audit_sha256'],
        'Extraction/inventory provenance differs')
    manifests,records={},{}
    for m in MODEL_IDS:
        manifests[m],records[m]=load_manifest(root/'results',m,panel)
        spec=next(s for s in config['models'] if s['id']==m)
        expected=config['expected_models'][m]
        require(manifests[m]['model']==spec,'Model config differs: '+m)
        for k in ('checkpoint_sha256','vae_sha256','z_stats_sha256','code_sha256'):
            require(manifests[m].get(k)==expected.get(k),'Model identity differs: '+m+'/'+k)
    cache,scene_records=[],[]
    for n,entry in enumerate(entries,1):
        _,meta=load_pool(root/'pools'/(entry['scene_id']+'.npz'))
        data={m:load_result(root/'results',m,entry,meta,panel,manifests[m]) for m in MODEL_IDS}
        require(all(d[2]['result_source']=='fresh_exact_r1' for d in data.values()),
                'Confirmation100 must contain fresh exact r1 results')
        cache.append((entry,meta,data))
        scene_records.append(dict(scene_id=entry['scene_id'],group=entry['group'],
            result_files={m:d[2] for m,d in data.items()}))
        if n%25==0:
            print('Read-only input verification: %d/100 scenes'%n,flush=True)
    summary=read_json(root/'tables/summary.json')
    require(summary['status']=='complete' and summary['panel_signature']==panel['signature'] and
        summary['scenes']==100 and summary['recording_groups']==100,'Original summary differs')
    require(summary.get('protocol')=='independent_recording_transfer_confirmation_v1' and
        summary.get('source')==MODEL_IDS[0] and summary.get('targets')==list(MODEL_IDS[1:]) and
        summary.get('models')==list(MODEL_IDS) and summary.get('source_top_percent')==5 and
        summary.get('full_r1_swaps_per_model')==33624,'Original summary protocol/model schema differs')
    groups=sorted({e['group'] for e in entries})
    draws=np.random.default_rng(panel['selection_seed']).integers(0,len(groups),size=(2000,len(groups)))
    saved=read_json(root/'tables/bootstrap_plan.json')
    require(saved['groups']==groups and saved['seed']==panel['selection_seed'] and
        np.array_equal(np.asarray(saved['draws']),draws),'Original bootstrap plan differs')
    audit=dict(status='passed',panel_file_sha256=sha256(panel_path),panel_signature=panel['signature'],
        original_summary_file_sha256=sha256(root/'tables/summary.json'),
        original_summary=summary,input_manifests=records,input_scenes=scene_records,
        original_bootstrap_reused=True,physical_weight_bytes_checked=False,
        note='Verifies persisted result/provenance, pools, gain matrices and replay records; not a new weight reload or fresh inference.')
    return panel,cache,audit,groups,draws


def old_inputs(panel_path,pools,p1,p2):
    panel,old_cache,audit=audit_inputs(panel_path,pools,p1,p2)
    cache=[(e,m,{MODEL_IDS[0]:d['v3_p1'],MODEL_IDS[1]:d['v2'],MODEL_IDS[2]:d['direct']})
           for e,m,d in old_cache]
    groups=sorted({e['group'] for e in panel['entries']})
    draws=np.random.default_rng(panel['seed']).integers(0,len(groups),size=(2000,len(groups)))
    return panel,cache,audit,groups,draws
