import json
from pathlib import Path

root = Path(__file__).absolute().parents[1]
package = '/root/autodl-tmp/cross_backbone_validation_v2'
command = """/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import os, subprocess
root='/root/autodl-tmp/cross_backbone_validation_v2'
env=dict(os.environ, PYTHONPATH=root+'/legacy:'+root, CUBLAS_WORKSPACE_CONFIG=':4096:8', OMP_NUM_THREADS='4', MKL_NUM_THREADS='4')
raise SystemExit(subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-u','wf_tail_mode_probe.py'],cwd=root,env=env).returncode)
PY"""
jobs = [
    dict(action='put', local=str(root/'work/wf_tail_mode_probe.py'), remote=package+'/wf_tail_mode_probe.py'),
    dict(action='exec', command=command),
    dict(action='get', remote='/root/autodl-tmp/cross_backbone_selector_workspace_v2/audit/WF_tail_mode_probe.json', local=str(root/'outputs/cross_backbone_validation/results/audit/WF_tail_mode_probe.json')),
    dict(action='close'),
]
(root/'work/wf_tail_mode_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
