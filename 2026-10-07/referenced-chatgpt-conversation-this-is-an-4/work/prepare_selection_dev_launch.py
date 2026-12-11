from pathlib import Path
import json,hashlib
r=Path(__file__).absolute().parents[1];root=r/'outputs/selection_conditioned';p=root/'development_inputs.zip';d=json.loads((root/'DEVELOPMENT_DELIVERY.json').read_text());assert hashlib.sha256(p.read_bytes()).hexdigest()==d['sha256'];print('DEV_INPUT_LOCAL_HASH_VERIFIED',p.stat().st_size)
dest='/root/autodl-tmp/selector_selection_conditioned_v1'
jobs=[dict(action='put',local=str(p),remote=dest+'/development_inputs.zip'),dict(action='put',local=str(root/'dev_launch.py'),remote=dest+'/dev_launch.py'),dict(action='exec',command='nohup /root/autodl-tmp/selector_listwise_v1/env/bin/python -u '+dest+'/dev_launch.py > '+dest+'/development_run.log 2>&1 < /dev/null & echo DEV_GPU_PID:$!')]
(r/'work/selection_dev_launch.jsonl').write_text('\n'.join(json.dumps(v) for v in jobs),encoding='utf-8')
