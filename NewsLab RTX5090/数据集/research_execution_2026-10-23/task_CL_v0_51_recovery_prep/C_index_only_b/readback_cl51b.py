"""Read-only bounded readback of cl51b evidence (no writes, no signals). Saves into C_index_only/readback_<ts>/."""
import base64,json,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote
BODY=r'''
import base64
ROOT=P/'isolation/cl51b_idx_a1'
launch=json.loads((ROOT/'LAUNCH.json').read_text())
pick=[ROOT/'LAUNCH.json',ROOT/'run.stdout',ROOT/'run.stderr']
for sub in ('reports','config','revalidation'):
    d=ROOT/sub
    if d.is_dir():pick+=sorted(p for p in d.rglob('*') if p.is_file())
for svc in ('idx','short','extra'):
    for n in ('config.json','scheduler.launch.json','scheduler.exit.json','final_status.json','scheduler.stderr'):
        pick.append(ROOT/svc/n)
pick+=[ROOT/'idx/evidence/VALIDATED_INDEX.json',ROOT/'idx/new_index/production_manifest.json',ROOT/'idx/new_index/scene_manifest.json']
files={}
for p in pick:
    if not p.is_file():continue
    st=p.stat()
    if st.st_size>16*1024**2:files[str(p.relative_to(ROOT))]={'skipped_size':st.st_size,'sha256':sha(p)};continue
    b=p.read_bytes();files[str(p.relative_to(ROOT))]={'base64':base64.b64encode(b).decode(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
listing=[{'path':str(p.relative_to(ROOT)),'dir':p.is_dir(),'size':p.stat().st_size} for p in sorted(ROOT.rglob('*')) if 'package' not in p.relative_to(ROOT).parts[:1]]
procs={}
for k,pid in (('harness',launch['pid']),):
    procs[k]={'pid':pid,'expected_start_ticks':launch['start_ticks'],'current_start_ticks':ticks(pid)}
svc={}
for s in ('idx','short','extra'):
    f=ROOT/s/'scheduler.launch.json'
    if f.is_file():
        j=json.loads(f.read_text());svc[s]={'pid':j['pid'],'start_ticks':j['start_ticks'],'current_start_ticks':ticks(j['pid'])}
RESULT={'files':files,'listing':listing,'harness':procs,'services':svc,'allocated_bytes':sum(p.stat().st_blocks*512 for p in ROOT.rglob('*'))}
'''
def main():
    out=HERE/('readback_'+time.strftime('%Y%m%d_%H%M%S'))
    d=run_remote(BODY,out,timeout=600)
    r=d['result']
    for name,row in r['files'].items():
        if 'base64' in row:
            p=out/'files'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(base64.b64decode(row.pop('base64')))
    (out/'SNAPSHOT.json').write_text(json.dumps({k:v for k,v in r.items()},indent=2),encoding='utf-8')
    fin=out/'files/reports/FINAL.json'
    print(json.dumps({'dir':out.name,'harness':r['harness'],'services':r['services'],'final':json.loads(fin.read_text()) if fin.exists() else None,
       'reports':sorted(n for n in r['files'] if n.startswith('reports/'))},indent=1)[:6000])
if __name__=='__main__':main()
