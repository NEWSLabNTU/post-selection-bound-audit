from pathlib import Path
import json
root=Path(__file__).absolute().parents[1]
jobs=[dict(action='put',local=str(root/'work/archive_formal_run.py'),remote='/root/autodl-tmp/cross_backbone_validation_v2/archive_formal_run.py'),
dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python /root/autodl-tmp/cross_backbone_validation_v2/archive_formal_run.py'),
dict(action='get',remote='/root/autodl-tmp/cross_backbone_selector_workspace_v2/audit/artifact_inventory.json',local=str(root/'outputs/cross_backbone_validation/results/audit/artifact_inventory.json')),
dict(action='get',remote='/root/autodl-tmp/cross_backbone_selector_results_v2.zip',local=str(root/'outputs/cross_backbone_selector_results_v2.zip')),
dict(action='close')]
(root/'work/archive_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
