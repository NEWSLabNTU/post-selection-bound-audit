import json
import shutil
import hashlib
from pathlib import Path

root = Path.cwd()
out = root / 'outputs/cross_backbone_validation'
snapshot = root / 'outputs/selector_code_context/source_snapshot'
for package in ('skill_future_selector_v1_1', 'skill_context_selector_v2'):
    target = out / 'legacy' / package
    target.mkdir(parents=True, exist_ok=True)
    for src in (snapshot / package).glob('*.py'):
        shutil.copyfile(src, target / src.name)
shutil.copyfile(snapshot / 'skill_future_selector_v1_1/core.py', out / 'cross_backbone/legacy_core.py')
shutil.copyfile(snapshot / 'label_adapter/adapters.py', out / 'cross_backbone/legacy_adapter.py')
reference = out / 'reference'
reference.mkdir(exist_ok=True)
shutil.copyfile(root / 'work/remote_audit/rank_final5.py', reference / 'server_run_rank_final5_v1.py')
context = json.loads((root / 'outputs/selector_code_context/context.json').read_text(encoding='utf-8'))
models = dict(SF=context['assets']['model'], WF=dict(kind='direct_wayformer',
    project_root='/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer',
    checkpoint='/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer/output/wayformer.1/version_0/checkpoints/last.ckpt',
    checkpoint_sha256='8b3cabd563d821c6b4b32e20c3c74b6c3415e4ec2ac71e1cd02ffeb0b02a01b0'))
models['WF']['source_sha256'] = json.loads((root/'work/remote_audit/WF_model_source_hashes.json').read_text())
models['SF']['vae_sha256'] = context['assets']['vae_sha256']
models['SF']['z_stats_sha256'] = context['assets']['z_stats_sha256']
config = dict(run_root='/root/autodl-tmp/cross_backbone_selector_workspace_v1_2',
    sf_source='/root/autodl-tmp/skill_future_selector_workspace_v1_1',
    sf_v2_workspace='/root/autodl-tmp/skill_context_selector_workspace_v2',
    pools_root='/root/autodl-tmp/confirmation_workspace_v1/pools',
    wf_pools_root='/root/autodl-tmp/cross_backbone_selector_workspace_v1_2/wf_pools',
    data_root='/root/autodl-tmp/nuplan_confirmation_v1_1/databases',
    map_root='/root/autodl-tmp/confirmation_assets_v1/maps', map_version='nuplan-maps-v1.0',
    K=dict(SF=18, WF=19), models=models, device='cuda:0', selector_device='cpu', inference_seed=20261006,
    metric='top_score_single_ego_xy_ADE_3s_30frames',
    training=dict(loss='BCE2RankNet', normalization='LayerNorm184_only', updates=100, lr=.001,
                  weight_decay=.0001, pairs=512, epsilon_m=.00001, clip=5,
                  seeds=[20261006,20261007,20261008]),
    tolerances=dict(input=.00001, forward=.00001, gain_replay=.00001), gain_checkpoint_actions=100,
    sf_reproduction=dict(seed=20261006, fold_U=[.009859,-.005279,.010794,.019691,.005756], tolerance_m=.000002),
    bootstrap=dict(draws=5000,seed=20261020), relevance=dict(top_percent=[1,5,10],large_headroom_m=.02))
(out / 'config.server.json').write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding='utf-8')
protocol = json.loads((root / 'work/remote_audit/sf_protocol.json').read_text(encoding='utf-8'))
(reference / 'SF100_manifest.json').write_text(json.dumps(dict(entries=protocol['entries'],folds=protocol['folds'],
    source_signature=protocol['signature']),ensure_ascii=False,indent=2),encoding='utf-8')
print('Original dependencies and server config packaged.')
