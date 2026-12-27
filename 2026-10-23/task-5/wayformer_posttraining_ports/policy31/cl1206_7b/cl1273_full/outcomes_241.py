"""Assemble a PC summary from archived external events and prior preflight comparisons."""
from pathlib import Path
import csv,hashlib,json,sys,re,datetime
Z=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,what):
    if not ok:raise ValueError(what)
def read(n):return (Z/n).read_bytes()
def obj(n):return json.loads(read(n))
def save(n,b):
    with (Z/n).open('xb') as f:f.write(b)
    print(n,sha(b))
n=int(sys.argv[1])
events=[];log=[]
for k in range(1,n+1):
    name='status_%03d'%k
    data=read(name+'.txt')
    lines=[line for line in data.decode().splitlines() if line]
    route=re.fullmatch(r'\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=0',lines[-1])
    need(route and not read(name+'.err'),name)
    current=[json.loads(line) for line in lines if line.startswith('{')]
    need(current[:len(events)]==events,name)
    events=current
    log.append(dict(name=name,route=int(route[1]),sha256=sha(data),last_event=events[-1]['event'],count=len(events)))
need([e['event'] for e in events]==['active','start','exit','public','accepted','start','exit','loader','accepted','start','exit','loader','accepted','done'],'sequence')
cfg=obj('preflight_r2.json')
public=obj('PUBLIC_20261006.json')
need(sha(read('PUBLIC_20261006.json'))==events[3]['sha256'] and public==events[3]['receipt'],'receipt')
rows=[]
for offset in [1,5,9]:
    start,end,out,ok=events[offset:offset+4]
    key=start['system'];raw=read(key+'.json');b=json.loads(raw)
    need(ok['system']==end['system']==key==str(b['system']) and ok['full']==(offset==1) and end['rc']==0 and start['binding']==sha(raw),'binding')
    need(0<end['wall_s']<b['max_runtime_s'] and b['labels']==dict(kind='standin',family='A',label_seed=1273),'time and labels')
    inputs={role:h for seed,role,p,h in cfg['inputs'] if str(seed)==key}
    need(len(inputs)==13,'input roles')
    if offset==1:
        need(public['status']=='SUCCESS' and public['exit_status']==0 and public['launch_id']==start['id'] and public['system']==b['system'] and public['binding_sha256']==sha(raw),'supervisor')
        need(public['code_manifest_sha256']==cfg['manifest'] and public['input_sha256']=={k:v for k,v in inputs.items() if not k.startswith('feature/')} and public['h5_sha256'] is None and public['nonfinite_flag']==0,'public fields')
        counts=public['fold_counts_days_recordings_windows_replaceable']
    else:
        need(out['windows']==2915 and out['runtime']=='MATCH' and out['binding']==sha(raw) and out['system']==b['system'],'loader')
        counts=out['folds']
    need(counts==b['expected_fold_counts'] and sum(r[2] for r in counts)==2915,'folds')
    rows.append(dict(system=key,case=start['case'],launch_id=start['id'],case_started=start['at'],case_accepted=ok['at'],external_exit=end,code_manifest_sha256=cfg['manifest'],binding_sha256=sha(raw),input_roles=inputs,fold_counts=counts,public_receipt_sha256=out.get('sha256'),result='SUPERVISOR_SUCCESS' if offset==1 else 'LOADER_MATCH'))
delta=datetime.datetime.fromisoformat(events[-1]['at'])-datetime.datetime.fromisoformat(events[0]['at'])
summary=dict(CL='CL1273',host='newslab-server-241',active=events[0],done=events[-1],sequence_wall_s=delta.total_seconds(),cases=rows,captures=log,preflight_sha256=sha(read('PREFLIGHT_241.json')),production_authorized=False)
save('OUTCOMES_241.json',(json.dumps(summary,indent=2)+'\n').encode())
print(delta.total_seconds(),[r['external_exit']['wall_s'] for r in rows])
