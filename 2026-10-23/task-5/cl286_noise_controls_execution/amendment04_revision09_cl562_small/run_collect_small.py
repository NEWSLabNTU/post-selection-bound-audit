"""Collect completed/failed small-case evidence once; preserve raw response before parsing."""
from pathlib import Path
import base64,hashlib,json,shlex,subprocess,datetime
C=Path(__file__).resolve().parent;R=C/'records';P=C/'p14_small_payload_cl562'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
cfg=json.loads((P/'production_config.json').read_bytes());before={str(p):sha(p) for p in (Path(__file__),C/'collect_small_readonly.py')};save(R/'collection.before.json',dict(at=datetime.datetime.now().isoformat(),scripts=before))
ssh=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',cfg['desktop']['target']]
command=shlex.join(['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1',cfg['launch']['python'],'-B','-']);rc=None
try:
    with (R/'collection.stdout.txt').open('xb') as out,(R/'collection.stderr.txt').open('xb') as err:
        p=subprocess.run(ssh+[command],input=(C/'collect_small_readonly.py').read_bytes(),stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW);rc=p.returncode
    save(R/'collection.exit.json',dict(rc=rc,argv=ssh+[command]));assert rc==0
    lines=[x for x in (R/'collection.stdout.txt').read_text(encoding='utf-8').splitlines() if x.startswith('CL562_COLLECTION ')];assert len(lines)==1
    data=json.loads(lines[0][len('CL562_COLLECTION '):]);index=[]
    for case,items in data['cases'].items():
        for rel,item in items.items():
            if item['exists']:
                raw=base64.b64decode(item['base64']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
                dest=R/'remote_cases'/case/rel;assert dest.resolve().is_relative_to((R/'remote_cases').resolve());dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('xb') as f:f.write(raw)
                index.append(dict(case=case,relative_path=rel,path=str(dest),bytes=len(raw),sha256=sha(dest)))
    save(R/'COLLECTION_INDEX.json',dict(at=data['at'],root=data['root'],files=index,missing=[dict(case=c,path=p) for c,items in data['cases'].items() for p,i in items.items() if not i['exists']]))
    print(json.dumps(dict(collected=len(index),cases=list(data['cases']),raw_response_sha256=sha(R/'collection.stdout.txt'))))
finally:
    after={p:sha(p) for p in before};save(R/'collection.after.json',dict(rc=rc,scripts=after,unchanged=before==after));assert before==after
