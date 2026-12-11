from pathlib import Path
import json
root=Path(__file__).absolute().parents[1]
package=root/'outputs/cross_backbone_validation'
remote='/root/autodl-tmp/cross_backbone_validation_v2'
jobs=[dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nfrom pathlib import Path\nPath('/root/autodl-tmp/cross_backbone_validation_v2/diagnostics').mkdir(exist_ok=True)\nPY")]
for name in ('README.md','VALIDATION.md','场景与候选对齐审计.md','正式实验结果.md','run_validation.sh','result_template.csv','diagnostics/selected_native_replay.py','diagnostics/wf_tail_mode_probe.py'):
    jobs.append(dict(action='put',local=str(package/name),remote=remote+'/'+name))
jobs.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport hashlib,json\nfrom pathlib import Path\nroot=Path('/root/autodl-tmp/cross_backbone_validation_v2')\nc=json.loads((root/'config.server.json').read_text())\ncode={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root/'cross_backbone').glob('*.py'))}\nh=hashlib.sha256(json.dumps(dict(config=c,code=code),sort_keys=True,ensure_ascii=True,allow_nan=False).encode()).hexdigest()\np=json.loads((Path(c['run_root'])/'panel.json').read_text())\nassert h==p['contract']\nprint('Formal code/config identity unchanged; refreshed docs and resume runner deployed.')\nPY"))
jobs.append(dict(action='close'))
(root/'work/final_sync_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
