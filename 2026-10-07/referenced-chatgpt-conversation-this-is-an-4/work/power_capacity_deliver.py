import hashlib,json,zipfile
from pathlib import Path
r=Path('outputs/power_capacity_audit_v1');remote='/root/autodl-tmp/power_capacity_audit_v1'
names=['POWER.json','SUMMARY.json','ACCEPTANCE.json','检验力与容量核验.md','old_recording_utilities.csv','finalize.py']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
delivery=dict(completed=True,old_power_completed=True,new_capacity_completed=True,model_work_started=False,labels_started=False,decision='80/20 power not certified; no automatic download or gain continuation',remote_new=remote,files_SHA256={n:sha(r/n) for n in names})
(r/'DELIVERY.json').write_text(json.dumps(delivery,indent=2),encoding='utf-8')
packet=r.with_suffix('.zip')
with zipfile.ZipFile(packet,'w',zipfile.ZIP_DEFLATED) as z:
 for p in r.iterdir():
  if p.is_file():z.write(p,p.name)
j=[dict(action='put',local=str((r/n).resolve()),remote=remote+'/'+n) for n in names+['DELIVERY.json']]
j.append(dict(action='put',local=str(packet.resolve()),remote=remote+'.zip'))
j.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport json,pathlib,hashlib\np=pathlib.Path('/root/autodl-tmp/power_capacity_audit_v1');d=json.loads((p/'DELIVERY.json').read_text());a=json.loads((p/'ACCEPTANCE.json').read_text())\nfor n,h in {**d['files_SHA256'],**a['files_SHA256']}.items():assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n\nassert not d['labels_started'] and not d['model_work_started'];print('DELIVERY_VERIFIED_NO_MODEL_NO_LABEL',d['decision'])\nPY"))
Path('work/power_capacity_deliver_jobs.json').write_text(json.dumps(j),encoding='utf-8')
print('PACKAGED',packet,packet.stat().st_size)
