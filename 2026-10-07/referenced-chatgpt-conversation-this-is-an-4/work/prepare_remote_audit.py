import json
from pathlib import Path

root = Path.cwd() / 'work/remote_audit'
root.mkdir(parents=True, exist_ok=True)
files = {
    'sf_model.py': '/root/autodl-tmp/confirmation_assets_v1/projects/skillformer/diagnostics/model.py',
    'wf_dataset.py': '/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer/Wayformer/wf_dataset.py',
    'wf_utils.py': '/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer/Wayformer/utils.py',
    'wf_wayformer.py': '/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer/Wayformer/wayformer.py',
    'wf_config.py': '/root/autodl-tmp/confirmation_assets_v1/projects/direct_wayformer/Wayformer/wayformer_config.py',
    'sf_v2_protocol.json': '/root/autodl-tmp/skill_context_selector_workspace_v2/protocol.json',
    'sf_v2_split0.json': '/root/autodl-tmp/skill_context_selector_workspace_v2/folds/0/splits.json',
    'sf_protocol.json': '/root/autodl-tmp/skill_future_selector_workspace_v1_1/protocol.json',
    'rank_final5.py': '/root/autodl-tmp/run_rank_final5_v1.py',
}
jobs = [dict(action='get', remote=remote, local=str(root / name)) for name, remote in files.items()]
jobs.append(dict(action='exec', command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport json,importlib.util\nfrom pathlib import Path\np=json.loads(Path('/root/autodl-tmp/val_r2_three_seed_workspace_v1/protocol.json').read_text()) if Path('/root/autodl-tmp/val_r2_three_seed_workspace_v1/protocol.json').exists() else None\nprint('reference protocol',p)\nfor path in Path('/root/autodl-tmp/skill_context_selector_workspace_v2/folds').glob('*/features/*'):\n print(path,len(list(path.glob('*.npz'))))\nprint('torch spec',bool(importlib.util.find_spec('torch')))\nPY"))
jobs.append(dict(action='exec', command='nvidia-smi'))
jobs.append(dict(action='close'))
(Path.cwd() / 'work/remote_audit_jobs.jsonl').write_text(''.join(json.dumps(j) + '\n' for j in jobs), encoding='utf-8')
