"""In-domain only. Planning consumes the unique planning index read. Failure is final."""
from link22 import *
import site118 as site

def outer(root,t,th):
    args=['/bin/bash',str(root/'package/issue.sh'),'B1',t['id'],t['manifest'],th]
    return dict(id=t['id'],argv=args,cmdsha=cmd(args),ticket=th,manifest=t['manifest'],
                registry=t['registry'],review=t['review'],roots=t['roots'],deadline=t['deadline'],
                assignment=t['assignment'],route=t['route'],owner=OWNER,request=REQUEST,claims=CLAIMS)
def prior07(mh):
    p=VOL/ident(20261007);private(p)
    out=p/'all';issue=p/'issue'
    need(raw(issue/'rc')==b'0\n' and raw(issue/'end').strip())
    need(not any(os.path.lexists(out/x) for x in ('STOP','YIELD')))
    start=doc(out/'start');end=doc(out/'complete')
    th=pin(start['ticket']);t=doc(p/(th+'.json'),th)
    need(t['id']==ident(20261007) and t['manifest']==mh and t['seed']==20261007 and t['split'] is False)
    need(t['roots']==[private(B1[0]),private(p)] and t['owner']==OWNER and t['request']==REQUEST)
    need(doc(p/'binding')==outer(p,t,th) and doc(p/'reservation',t['registry'])['id']==t['id'])
    need(raw(issue/'cmd').split()[0].decode()==outer(p,t,th)['cmdsha'])
    for rec in [start,end]:
        need(rec['roots']==t['roots'] and rec['ticket']==th and rec['manifest']==mh and rec['seeds']==[20261007])
    need(len(end['receipts'])==3)
    for j in range(3):
        key='20261007.%d'%j;w=out/key
        ex=doc(w/'exit',end['receipts'][key])
        need(ex['rc']==0)
        obj=doc(w/'result',pin(ex['result']));sp=obj['meta']
        need(sp==doc(w/'spawn')==doc(w/'entered')['meta'] and sp['pid']==ex['pid'])
        need(sp['parent']==start['pid'] and sp['ticket']==th and sp['manifest']==mh)
        need(obj['seed']==20261007 and sp['card']==(CARDS[j] if j<2 else ''))
        if j<2:
            need(sha(encode(obj['build']))==B2BUILD[20261007])
            need(obj['events']==['before_load','after_load','actual','end'])
        else:
            v=obj['output']
            need(v['rows']==3299254 and v['bytes']==3299254*WIDTH and v['route']==t['route'])
            need(v['predecessor']==t['history'] and len(v['phases'])==4)
            for k in ('physical','full','provenance','receipts'):pin(v[k])
            raw(w/'provenance',v['provenance'])
    return dict(ticket=th,complete=sha(encode(end)),outer=sha(raw(issue/'rc')),start=sha(encode(start)),
                binding=sha(raw(p/'binding')),close=ex['result'],route=t['route'],provenance=v['provenance'])

def b2(s):
    p=VOL/'cl1148_ctrain/dense_B2_cl1306_a02'
    need(raw(p/'issue-initial/rc')==b'0\n')
    end=doc(p/'all/complete',B2END)
    need(len(end['receipts'])==6 and end['seeds']==list(WAVE))
    key=str(s)+'.0';w=p/'all'/key
    ex=doc(w/'exit',end['receipts'][key]);need(ex['rc']==0)
    a=doc(w/'actual')
    need(a['phase']=='actual' and a['pid']==ex['pid'] and sha(encode(a['build']))==B2BUILD[s])
    return dict(complete=B2END,actual=sha(encode(a)),build=B2BUILD[s])

def prepare(b,s,review):
    root=b.root
    need(set(p.name for p in root.iterdir())=={'package','admit'})
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and sys.executable==PY and b.mh==sha(raw(b.CODE/'MANIFEST.B1')))
    need(s==20261008)
    prior=prior07('67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50')
    old,start=predecessor()
    now=int(time.time())
    obj=dict(id=ident(s),seed=s,wave=[s],site=socket.gethostname(),uid=os.getuid(),attempts=1,
        status='reserved',at=now,owner=OWNER,request=REQUEST,claims=CLAIMS,review=pin(review),manifest=b.mh,
        previous=prior,predecessor=start['ticket'],b2=b2(s),released=True,training_done=True,deadline=now+3600)
    for k in ('python','numpy','torch','cuda','cudnn','torch_C','determinism','totals','joblog'):
        obj[k]=old[k]
    b.T=obj
    gpu=b.released()
    volumes=available()
    free=[q['available'] for q in volumes]
    # Future commitments above the retained B2 and current filesystem usage.
    # Additional 2 GB per writable disk, over and above 512 MB temporary and metadata.
    floor=[32000000000,17000000000]
    scratch=[384000000]*2;index=[128000000]*2
    import full60,batch08
    need(full60.eligible(free) and all(q['free_inodes']>15858 for q in volumes))
    need(not os.path.lexists(full60.R))
    # Operator must first reconcile other commitments and site account evidence
    # within these budgets. If they no longer fit the issuer must not invoke.
    limits=dict(local_other=2000000000,nas_reserve=1052420000000,temporary=1024000000,
                nas_aux=1000000000,nas_ceiling=min(full60.site(),full60.site()))
    # At most 77 consecutive groups: each adjacent pair exceeds 500 MB.
    need(limits['nas_ceiling']>=limits['nas_reserve']+limits['nas_aux']+77*batch08.SEALED)
    need(free[1]>=floor[1]+limits['temporary']+batch08.LOCAL+batch08.SEALED)
    need(not os.path.lexists(HOME/ident(s)))
    split=False
    roots=issued_roots(s,False)
    obj.update(storage='full60',limits=limits,weight08=m.WEIGHTS[s])
    key=os.urandom(32)
    with (root/'admit/full60.key').open('xb') as f:
        need(f.write(key)==32);f.flush();os.fsync(f.fileno())
    full60.fsyncdir(root/'admit')
    obj['key_sha']=sha(key)
    need(full60.key_open(obj)==key)
    del key
    need(len(set(p.stat().st_dev for p in roots))==2)
    info=dict(roots=list(map(private,roots)),volumes=volumes,gpu=gpu,split=split,review=review,
              previous=prior,manifest=b.mh,old_registry=RES,old_binding=BIND,old_start=FIRST)
    put(root/'site',info)
    put(root/'reservation',obj)
    site_sha=sha(encode(info))
    budgets=[dict(free=free[d],granule=4096,leave=(30000000000,15000000000)[d],
                  training=0,scratch=scratch[d]+2000000000,manifests=index[d]) for d in (0,1)]
    obj.update(registry=sha(raw(root/'reservation')),admission=site_sha,quota_evidence=sha(encode(volumes)),
               roots=info['roots'],available=free,quota=free,block=[4096,4096],inode_floor=[10000,10000],
               budgets=budgets,floor=floor,split=split,no_prior=sha(raw(root/'admit'/'start')))
    # Exactly one read in this planner. Each lane and the close own a separate single read.
    plan=m.layout(site.checked(site.NATIVE,site.NATIVE/'windows.jsonl').read_bytes())
    routes,spec=layout(obj,plan)
    boundaries,h=batch08.ranges(plan)
    need(len(boundaries)<=77)
    obj.update(spec)
    obj.update(entries=[list(e) for _,e,_ in routes],ranges=[list(v) for v in boundaries],ranges_sha=h)
    full60.validate_plan(obj)
    full60.capacity(obj,0,False)
    checkfree(obj,True)
    th=sha(encode(obj));put(root/(th+'.json'),obj)
    binding=outer(root,obj,th);put(root/'binding',binding)
    need(doc(root/'binding')==binding and doc(root/(th+'.json'),th)==obj)
    print('PLANNED',obj['id'],b.mh,th,obj['registry'],sha(encode(binding)),obj['deadline'])
    print('SITE',site_sha,'FREE',free,'SPLIT',split,'USED',obj['used'],'ASSIGNMENT',obj['assignment'],'ROUTE',obj['route'])
    print('CMD',binding['cmdsha'],'B2_BUILD',obj['b2']['build'])

def verify(b):
    t=b.T;s=t['seed'];p=b.root
    need(t['owner']==OWNER and t['request']==REQUEST and t['claims']==CLAIMS)
    need(t['site']==socket.gethostname() and t['uid']==os.getuid() and t['attempts']==1)
    need(t['manifest']==b.mh and t['wave']==[s] and t['id']==p.name==ident(s))
    need(t['training_done'] is True and t['released'] is True and t['block']==[4096,4096])
    need(t['floor']==[32000000000,17000000000] and t['inode_floor']==[10000,10000])
    need(t['roots']==list(map(private,b.roots)) and t['b2']==b2(s))
    need(doc(p/'binding')==outer(p,t,b.th))
    reservation=doc(p/'reservation',t['registry'])
    need(all(t[k]==v for k,v in reservation.items()) and t['status']=='reserved')
    need(raw(p/'admit/rc')==b'0\n' and raw(p/'admit/start',t['no_prior']))
    need(doc(p/'site',t['admission'])['roots']==t['roots'])
    need(s==20261008 and prior07('67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50')==t['previous'])
    import full60
    full60.validate_plan(t)
    need(t['weight08']==m.WEIGHTS[s] and full60.eligible(t['available']))
    return t
