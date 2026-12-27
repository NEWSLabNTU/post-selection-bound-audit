"""Restricted receipt verification in the approved reader. No launcher, grant, or data opening."""
import json, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS

SEEDS=(20261006,20261007,20261008)
RUN='WF-O-CL1307-a01'
APP='/home/thsxw/'+RUN+'.entry'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
MH='b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b'
RULE='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
F_PIN='02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e'
def need(x):
    if not x:raise ValueError('WF operator hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def digest(h):return isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h) and len(set(h))>1
def exact(raw):
    x=json.loads(raw)
    need(wire(x)==raw)
    return x

def accepted(auth,receipts,F_bytes,files_bytes):
    """All bytes supplied by the authenticated administrative collector. No trust from a manifest alone."""
    need(auth.original_o_receipts(RUN,receipts,MH,RULE) is True)
    need(sha(F_bytes)==F_PIN and sha(files_bytes)==MH)
    files=json.loads(files_bytes)
    need(files['F.json']==F_PIN)
    F=json.loads(F_bytes)
    g=exact(receipts['grant'])
    gh=sha(receipts['grant'])
    need(g['run']==RUN and g['manifest']==MH and g['gpu']==GPU and g['rule']==RULE)
    need(g['state']=='ACTIVE_ONCE' and g['sequence']['shared']==g['shared'])
    need(g['priority']==g['sequence']['priority']=='SHARED_O')
    need(g['sequence']['amendment']=='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8')
    need(auth.verify_original_release_and_priority(g) is True)
    intent=exact(receipts['intent'])
    need(intent['grant']==gh and intent['manifest']==MH and intent['run']==RUN and intent['interpreter']==EXE)
    need(intent['gpu'][0:3]==['0',GPU,'NVIDIA GeForce RTX 5090'])
    argv=[PY,'-B','-s',APP+'/run.py',MH,gh]
    need(intent['argv_sha']==sha(wire(argv)))
    need(auth.waited_shell_and_outer(RUN,intent['pid'],gh,0,0) is True)
    complete=exact(receipts['complete'])
    need(complete['run']==RUN and len(complete['commits'])==6)
    expected={'grant','intent','complete'}
    by_seed={}
    previous=intent['started']
    pids={intent['pid']}
    for i in range(6):
        s=SEEDS[i//2]
        job=('ORDER','REREAD')[i%2]
        def item(name):
            k='%02d_%s'%(i,name)
            expected.add(k)
            return exact(receipts[k])
        a,p,q,c,b,e=map(item,('start','pid','claim','commit','raw','exit'))
        pid=p['pid']
        need(type(pid) is int and pid>0 and pid not in pids)
        pids.add(pid)
        need(a['argv']==argv+[str(i)] and a['argv_sha']==sha(wire(a['argv']))==c['argv_sha'])
        need(a['outer']==intent['pid'] and previous<=a['started']<=q['utc']<=c['utc']<=b['finished'])
        need(a['started']<=p['at']<=b['finished'])
        previous=b['finished']
        need(b==dict(step=i,seed=s,job=job,pid=pid,rc=0,finished=b['finished']))
        need(e==dict(b,commit=sha(wire(c)))==complete['commits'][i])
        need((q['step'],q['pid'])==(i,pid) and (a['step'],a['seed'],a['job'])==(i,s,job))
        need((c['seed'],c['job'],c['pid'])==(s,job,pid))
        need(c['visible']==a['visible']==('' if i%2 else GPU) and c['interpreter']==EXE and c['exe']==PY)
        need(digest(c['index']) and c['modules'])
        for mod,(path,h) in c['modules'].items():
            if mod.split('.')[0]=='unitraj':
                need(i%2==0)
            else:
                need(path.startswith(APP+'/') and files[path[len(APP)+1:]]==h)
        t=c['tally']
        need(t['windows']==5858 and t['actions']==148468 and t['references']==t['nonempty'])
        need(t['empty']>=0 and t['empty']+t['nonempty']==5858)
        f=F[str(s)]
        need(f['batch']==128 and f['seed']==s)
        key=dict(pid=f['pid'],start=f['time'],seed=s,start_sha=f['header']['START.json'],
                 header_sha=f['header']['HEADER.json'],params=f['params'],device=f['device'])
        need(c['reference']==key)
        if i%2==0:
            need(c['model']==f['model'] and a['gpu'][:3]==intent['gpu'][:3])
            need(c['producer']==dict(run=RUN,seed=s,pid=pid,gpu=GPU,started=a['started'],argv_sha=a['argv_sha']))
            need('unitraj.models.wayformer.wayformer' in c['modules'])
            proof=c['gpu_proof']
            need(proof['own_pid']==pid and proof['uuid']==GPU and proof['others']>=0)
            need(c['reserved']>=c['peak']>0)
            by_seed[s]=NS(f=f,order=c,ref=key)
        else:
            z=by_seed[s]
            need(a['gpu'] is None and all(c[k]==z.order[k] for k in ('index','producer','tally','reference','packages')))
            need(c['same_input']['references']==t['references'])
            z.reread=c
    need(set(receipts)==expected and previous<=complete['finished'])
    need(sum(z.order['tally']['actions'] for z in by_seed.values())==445404)
    return by_seed
