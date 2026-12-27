from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
pins={"first27.py":"120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996","records/fixture27.py":"1ff77d096cf6cbf8844a19021aaf36b74965e55b4cb38d189dd6cdc585f4e484","inventory27.py":"eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3","inventory27.request":"1414b4b7abf965135f898662f93c107cb64c22371485dd6d60a3727b2af20da7","receive27.py":"fbbadd11f7cd22340f45d01b0cacb187df8bfceb5f7af2fa93ad24ff942d0dd3"}
def audit(phase):
    for f0,h0 in pins.items():ck(phase+' '+f0,sha((home/f0).read_bytes()),h0)
def finish():
    audit('post')
    ck('after',sha(src.read_bytes()),sys.argv[1])
    say('RESULT: PASS')
import traceback
def caught(t,e,b):traceback.print_exception(t,e,b,file=out)
sys.excepthook=caught
audit('pre')
sys.path[:0]=[str(home),str(rec)]
import numpy as np
import first27 as f
from fixture27 import trial
def negative(label,func,want):
    try:func()
    except (ValueError,f.P.Stop) as err:code=str(err)
    else:code='not rejected'
    ck(label,code,want)

# Separate mock of the four projected headers, excluding the real reader and any ticket.
import inventory27 as inv
from receive27 import receive
def projection_trial():
    req=(home/'inventory27.request').read_bytes()
    body=(home/'inventory27.py').read_bytes().rstrip()
    ck('first command and embedded body',req.split(b'\n',2)[2].split(b'\ntry:\n',1)[0].rstrip()==body
       and req.startswith(b"nvidia-smi --help >/dev/null 2>&1 || exit 70\n/usr/bin/python3 -IB - <<'SCHEMA_ONLY'\n")
       and req.rstrip().endswith(b'\nSCHEMA_ONLY'),True)
    order=inv.FILES
    identity=sha(b'mock release')
    primary=sha(b'mock primary')
    names=inv.REGISTERED
    ck('registered names',len(names),79)
    data=dict(line=inv.LINE,seeds=inv.SEEDS,small_cells='n <= 4: n only',gates={},
              beside_the_tables=dict(passers=inv.SEEDS,certificate_pairs={'joint':dict.fromkeys(f.GRADED)}))
    for i,s in enumerate(inv.SEEDS):
        t=dict.fromkeys(names)
        t.update(H=dict(n=16,mean=2.+i,ci95=[0.,8.]),
                 resampling=dict(scenarios=16,replicates=2000,indices_sha256=sha(b'draw')))
        data['gates'][str(s)]=t
    raw=inv.wire(data)
    e=inv.wire(dict(line=inv.LINE,status=0,second_read_requested=False,passers=inv.SEEDS,
                    statistics_note='recorded',statistics=sha(raw),primary=primary))
    joint=dict(release=identity,folder=inv.ROOT+'/joint/a01',status=0,acceptance=2,err='',
               out='COMPLETE, some values held back\n',disclosures=['synthetic'],order_control=['mock-only'],
               pins=dict(primary=primary,statistics=sha(raw),exit=sha(e)))
    ended=inv.wire(dict(rc=0,at='toy',seconds=1,out=sha(b'out'),err=sha(b'')))
    files=dict(zip(order,[ended,inv.wire(joint),e,raw]))
    seen=[]
    def fetch(name):
        seen.append(name)
        return files[name]
    x=inv.projection(fetch,identity,primary,16)
    ctr={k:sha(inv.wire(joint[k])) for k in ('disclosures','order_control')}
    ck('single fetch',seen,list(order))
    ck('projection pins',x['seals'],[sha(files[k]) for k in order])
    ck('schema flags',tuple(x[k] for k in ('H_full_means','H_ci_pairs','resampling_prefix_metadata','certificate_four_only')),(True,)*4)
    stream=inv.wire(x)+b'\n'
    tm='2000-01-01T00:00:00+08:00'
    m=inv.wire(dict(n=1,host='10.4.42.241',start=tm,end=tm,rc=0,request_sha256=sha(req),
                    stdout_sha256=sha(stream),stderr_sha256=sha(b'')))
    ck('in-memory projection only',receive(req,m,stream,b'',true_rc=0,allocated=1,controls=ctr)==x,True)
    joint['pins']['primary']=sha(b'other')
    files[order[1]]=inv.wire(joint)
    seen.clear()
    negative('only primary pin changed',lambda:inv.projection(fetch,identity,primary,16),'main')
    ck('stopped before private members',seen,list(order[:2]))
projection_trial()

auth,buffers,primary,reference=trial()
n=auth['n']
M=f.C.registered(n)
ck('matrix complete paired stream',(M.shape,str(M.dtype),bool(np.array_equal(M,reference))),((20000,n),'int16',True))
q=f._prepare(auth,buffers,primary,M)
want=f.read_w2(primary)
for s,a,b in zip((*f.SEEDS,'joint'),q.bits,want):
    for k,x,y in zip(('point','lower','upper'),a,b):ck(str(s)+' W2 '+k,x,y)
i=np.arange(n)
d=np.where((i>0)&(i<15),9.*(i-6),0.)
ref=np.quantile(d[reference].mean(axis=1),[.025,.975])
ck('S-CG all point and direct ordinary 95',q.first,
   dict(support='all',contrast='S|F0-CG|F0',unit='mm',n=n,point=float(d.mean()),ordinary95=ref.tolist()))
ck('pair bootstrap replicates',int(np.count_nonzero(q.cells['all',f.G][2]!=d[reference].mean(axis=1))),0)

# Only the column map changes in an otherwise valid synthetic header.
s=f.SEEDS[0]
k=f.ST+'_2'
h,x=buffers[s][k].split(b'\n',1)
header=json.loads(h)
labels={f.S:f.N,f.N:f.S}
header['arrays']=[[labels.get(y,y),z] for y,z in header['arrays']]
alt=json.dumps(header,sort_keys=True).encode()+b'\n'+x
import copy
auth2=copy.deepcopy(auth)
buf2=copy.deepcopy(buffers)
auth2['handed'][s]['receipts'][k]=sha(alt)
buf2[s][k]=alt
negative('P1 only S/N column map exchanged, mock digest derived',lambda:f._prepare(auth2,buf2,primary,M),'W2-columns')
m=M.copy()
m[-1,-1]=(int(m[-1,-1])+1)%n
negative('P1 one draw outside prefix',lambda:f._prepare(auth,buffers,primary,m),'matrix-order')
a=primary.decode().splitlines()
j=a[0].split('\t').index('W2_upper_mm')
last=a[-1].split('\t')
last[j]=repr(float(np.nextafter(float(last[j]),np.inf)))
a[-1]='\t'.join(last)
negative('P1 one ULP of joint upper endpoint',lambda:f.anchor(q.rows,M,('\n'.join(a)+'\n').encode()),'W2-bits')
finish()
