import json
from pathlib import Path
root=Path(__file__).absolute().parents[1];remote='/root/autodl-tmp/wf_diagnostics_code_v1'
jobs=[dict(action='put',local=str(root/'outputs/wf_diagnostics/modes.py'),remote=remote+'/modes.py'),
dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport subprocess,os,json\nfrom pathlib import Path\nroot=Path('/root/autodl-tmp/wf_diagnostics_code_v1');out=Path('/root/autodl-tmp/wf_selector_diagnostics_v1')\nenv=dict(os.environ,OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',CUBLAS_WORKSPACE_CONFIG=':4096:8')\nwith (out/'modes.log').open('w') as log:\n p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','modes.py','--out',str(out)],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)\n(out/'modes_pid.json').write_text(json.dumps(dict(pid=p.pid)))\nprint('MODES_PID',p.pid)\nprint('LEARNABILITY_LOG_TAIL', (out/'learnability.log').read_text()[-1500:])\nPY"),dict(action='close')]
(root/'work/modes_start_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
