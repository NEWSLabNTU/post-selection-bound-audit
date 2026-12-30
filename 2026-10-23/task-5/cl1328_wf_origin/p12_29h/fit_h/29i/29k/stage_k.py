"""Pure software only. Produce a separate staging map for ONE Wayformer tree, never in place."""
from pathlib import Path
import ast,hashlib
D=Path(__file__).resolve().parent
T=D.parents[4]
N=D.relative_to(T).as_posix()+'/'
METER='cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py'
METER_H='6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b'
ORIGINAL='cl1328_wf_origin/p12_29h/fit_h/29i/next/records/wf_c4513.tsv'
ORIGINAL_H='2a5ce67003f9ac21505358ba1e4ad9094875a29be5316adfa79010d6b2bd84d2'
NEW={"sealed_k.py":"6a02f293a1793321ba5dc26b78db9e5f4e6032181ef6830681315fc0842004ee","worker_wf_k.py":"74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(label,e,a):
    print(label,'expected',e,'observed',a,'MATCH' if e==a else 'HOLD',file=o,flush=True)
    if e!=a:raise SystemExit(2)
def save(name,buf):
    with (D/name).open('xb') as f:f.write(buf)
    ck('readback '+name,sha(buf),sha((D/name).read_bytes()))
    return sha(buf)
def run():
    b=(T/ORIGINAL).read_bytes()
    ck('prior WF list',ORIGINAL_H,sha(b))
    lines=[x.split('\t') for x in b.decode().splitlines()[1:]]
    ck('prior 31',31,len(lines))
    for name,pin in NEW.items():
        raw=(D/name).read_bytes()
        ck(name,pin,sha(raw))
        compile(raw,name,'exec')
    src=(T/METER).read_bytes()
    ck('original measured',METER_H,sha(src))
    rows=src.splitlines(keepends=True)
    ck('sole binding line',True,rows[73].startswith(b'CUSTODY='))
    pair=ast.literal_eval(rows[73].decode().split('=',1)[1])
    ck('original reader',lines[[r[1] for r in lines].index('58')][2:],pair)
    rows[73]=('CUSTODY=["'+N+'sealed_k.py","'+NEW['sealed_k.py']+'"]\n').encode()
    buf=b''.join(rows)
    ck('only line differs',[74],[j for j,(a,b) in enumerate(zip(src.splitlines(True),rows),1) if a!=b])
    compile(buf,'measured_next.py','exec')
    h=save('measured_wf_k.py',buf)
    keep=[]
    for _,i,p,d in lines:
        if i in ('59','104'):continue
        if i=='108':
            ck('same destination',(METER,METER_H),(p,d))
            keep.append((N+'measured_wf_k.py',p,h))
        else:keep.append((p,p,d))
    keep.extend((N+n,N+n,p) for n,p in NEW.items())
    ck('unchanged',28,sum(f==g and not f.startswith(N) for f,g,h in keep))
    ck('distinct source paths',31,len({f for f,g,h in keep}))
    ck('distinct target paths',31,len({g for f,g,h in keep}))
    ck('pure programs',True,all(f.endswith('.py') and g.endswith('.py') for f,g,h in keep))
    runtime='P12-29K-Wayformer-WOMD-simulation-only\tC4513\tno-F\tadmin-only\n'
    runtime+=''.join(g+'\t'+d+'\n' for f,g,d in keep)
    manifest=save('WF_29K_RUNTIME.tsv',runtime.encode())
    keep.append((N+'WF_29K_RUNTIME.tsv',N+'WF_29K_RUNTIME.tsv',manifest))
    stage='source\ttarget\tsha256\n'+''.join('\t'.join(row)+'\n' for row in keep)
    save('WF_29K_STAGE.tsv',stage.encode())
    print('Declaration uses already checked 29I runtime pins; compare the actual staged files before use.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/stage_k.txt').open('x',encoding='utf8',newline='\n') as o:run()
