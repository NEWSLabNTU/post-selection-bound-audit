import json
from pathlib import Path
root=Path(__file__).absolute().parents[1]
jobs=[dict(action='put',local=str(root/'outputs/wf_diagnostics/plot_joint.py'),remote='/root/autodl-tmp/wf_diagnostics_code_v1/plot_joint.py'),
dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python /root/autodl-tmp/wf_diagnostics_code_v1/plot_joint.py --root /root/autodl-tmp/wf_selector_diagnostics_v1'),
dict(action='get',remote='/root/autodl-tmp/wf_selector_diagnostics_v1/score_margin_diagnostic.png',local=str(root/'outputs/wf_diagnostics/score_margin_diagnostic.png')),
dict(action='get',remote='/root/autodl-tmp/wf_selector_diagnostics_v1/score_margin_diagnostic.pdf',local=str(root/'outputs/wf_diagnostics/score_margin_diagnostic.pdf')),dict(action='close')]
(root/'work/diagnostic_plot_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
