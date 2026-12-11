from pathlib import Path
import zipfile,json,hashlib
r=Path(__file__).absolute().parents[1];root=r/'outputs/selection_conditioned'
manifest={}
with zipfile.ZipFile(root/'development_runtime.zip','w',zipfile.ZIP_DEFLATED) as z:
 for q in (r/'outputs/cross_backbone_validation/cross_backbone').glob('*.py'):
  n='dev_vendor/cross_backbone/'+q.name;z.write(q,n);manifest[n]=hashlib.sha256(q.read_bytes()).hexdigest()
 for f in [3,4]:
  for suffix in ['.pt','.json']:
   q=r/'outputs/nested_early_stopping/results/motion'/('parent80_'+str(f)+'_all')/('model'+suffix);n='motion80/'+str(f)+suffix;z.write(q,n);manifest[n]=hashlib.sha256(q.read_bytes()).hexdigest()
 for n in ['dev_frontend.py','dev_gpu.py','ACQUISITION_PROTOCOL.md','DIAGNOSTIC_PLAN.md','PROTOCOL_CODE_MAP.md','diagnostics.py']:
  q=root/n;z.write(q,n);manifest[n]=hashlib.sha256(q.read_bytes()).hexdigest()
 z.writestr('DEVELOPMENT_RUNTIME_MANIFEST.json',json.dumps(manifest,indent=2))
dest='/root/autodl-tmp/selector_selection_conditioned_v1'
jobs=[dict(action='put',local=str(root/'development_runtime.zip'),remote=dest+'/development_runtime.zip'),dict(action='exec',command="/root/autodl-tmp/selector_listwise_v1/env/bin/python -c \"import zipfile;zipfile.ZipFile('"+dest+"/development_runtime.zip').extractall('"+dest+"')\"")]
(r/'work/selection_dev_runtime_upload.jsonl').write_text('\n'.join(json.dumps(v) for v in jobs),encoding='utf-8')
print('DEVELOPMENT_CODE_PRELABEL_REGISTERED',len(manifest))
