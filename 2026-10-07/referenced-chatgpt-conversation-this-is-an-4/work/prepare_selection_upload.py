from pathlib import Path
import json,hashlib,zipfile,datetime
r=Path(__file__).absolute().parents[1]/'outputs/selection_conditioned';p=json.loads((r/'plan.json').read_text())
files={n:hashlib.sha256((r/n).read_bytes()).hexdigest() for n in p['contract_files']}
contract=hashlib.sha256(''.join(files.values()).encode()).hexdigest()
(r/'REGISTRATION_MANIFEST.json').write_text(json.dumps(dict(files=files,contract=contract,registered_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_new_training=True,protocol_decided_before_new_outer_predictions=True),indent=2),encoding='utf-8')
with zipfile.ZipFile(r/'code.zip','w',zipfile.ZIP_DEFLATED) as z:
 for q in r.iterdir():
  if q.is_file() and q.suffix in ['.py','.md','.json']:z.write(q,q.name)
dest='/root/autodl-tmp/selector_selection_conditioned_v1'
jobs=[dict(action='exec',command='mkdir -p '+dest),dict(action='put',local=str(r/'code.zip'),remote=dest+'/code.zip'),dict(action='exec',command="/root/autodl-tmp/selector_listwise_v1/env/bin/python -c \"import zipfile;zipfile.ZipFile('"+dest+"/code.zip').extractall('"+dest+"')\""),dict(action='exec',command='nohup /root/autodl-tmp/selector_listwise_v1/env/bin/python -u '+dest+'/orchestrate.py > '+dest+'/run.log 2>&1 < /dev/null & echo SELECTION_PID:$!')]
q=r.parents[1]/'work/selection_upload_start.jsonl';q.write_text('\n'.join(json.dumps(x) for x in jobs),encoding='utf-8')
print('REGISTERED',contract,'CODE_BYTES',(r/'code.zip').stat().st_size)
