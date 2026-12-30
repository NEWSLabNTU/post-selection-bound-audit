"""Delta only. Isolated PC, no actual tickets, launch, administrative files or data."""
from pathlib import Path, PurePosixPath
from types import SimpleNamespace as NS
from hashlib import sha256
from copy import deepcopy
import sys, os, json, ast
D=Path(__file__).resolve().parent
T=D.parents[3]
def eq(k,x,y=True):
    print(k,'observed=',x,'expected=',y,flush=True)
    if x!=y: raise AssertionError(k)
def refuse(k,action,what):
    try: action()
    except ValueError as ex: eq(k,str(ex),what)
    else: raise AssertionError(k)
pins=json.loads((D/'evidence.json').read_bytes())
lines={}
for k,(p,h) in pins.items():
    buf=(T/p).read_bytes()
    eq('ordinary '+k,sha256(buf).hexdigest()==h)
    lines[k]=buf.decode('utf-8-sig').splitlines()
def needle(k,i,s):
    eq(k+' L'+str(i)+' '+s,s in lines[k][i-1])
needle('contract',25,'5,858')
needle('contract',25,'before final truth filtering')
needle('B2',243,'set(pos) == set(canon) and len(pos) == len(self.ids)')
needle('B2',293,"c.ids.append(d['id'])")
needle('B2',862,'t1_cell(root, s) for s in SEEDS')
needle('B2',866,'n == 5858')
needle('B2',873,'c.align(canon)')
for old,dt,s in ((74,55,'ordered=sorted(roster.values()'),(194,172,'for m in ordered:'),
    (200,178,'if not valid.all():continue'),(210,188,'scenes.append(s)'),(250,226,'if ok]'),
    (332,308,'for s in p.pop("scenes"):')):
    needle('original',old,s)
    needle('firstMain',dt,s)
needle('firstMain',82,'(5858,3299254)')
needle('reader',200,'axis = tuple(sorted(meta')
needle('reader',205,"native[w]['sdc_id'],20,native[w]['pose']")
needle('fit',227,'target.shape==(len(cell.keys),30,2)')
needle('fit',227,'np.isfinite(target).all()')
needle('fit',229,'for j,rows in enumerate(cell.records)')
needle('consumer',62,'cell.live==tuple(')
eq('versions',pins['C6172']==pins['contract'] and pins['C6173'][1] in (D/'launch_dense.py').read_text('utf8'))
eq('reviewed declaration',"primary" in pins['C6179'][0] and
   any('5858' in t and 'dense_m.py' in t and '30' in t for t in lines['C6179']))
eq('prior sample preserved','spare before growth observed 21238116352 expected 21238116352' in lines['C6195'])
sys.path.insert(0,str(D))
import render_n as wire
e=wire.e
req=json.loads((D/'REQUEST_DENSE_ENTRY_29N.json').read_bytes())
eq('entry digest',req['launch'][1],wire.ENTRY)
eq('unissued',(req['issued'],req['authority'],req['template']['grant']),(False,None,None))
eq('original preamble',wire.ENV.splitlines()==lines['C6139'][:6])
eq('interpreter',wire.PYTHON==lines['C6139'][6].split()[1])
for key in e.THREADS: os.environ[key]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
b,mt=e.load()
ctx,r,teacher=mt.load_worker(mt.engine())
eq('teacher',teacher.__module__,'fit_n_r3')
eq('keeper entry',mt.NAME,'DenseTNT')
synth=lambda n:e.sha(e.raw(['illustration',n]))
toy=dict(ledgers={s:dict(manifest_sha=synth(s+'m'),index_sha=synth(s+'i'),payload=synth(s+'p'),
                   readback_sha=synth(s+'b')) for s in e.SEEDS},
         intakes={s:synth(s+'c') for s in e.SEEDS},anchors={s:synth(s+'a') for s in e.SEEDS})
p,proofs=e.proposal(r,b,toy)
eq('members',tuple(t[0] for t in proofs)==e.ROLES and len(proofs)==12)
eq('proofs',all(p['members'][t[0]]['proof']==t[2] for t in proofs))
eq('method',p['view']==b.recipe(r,r.contract()))
broken=deepcopy(toy)
broken['anchors'][e.SEEDS[-1]]=None
refuse('proof omission',lambda:e.proposal(r,b,broken),'origin')
ts=12345
o=deepcopy(req['template'])
o.update(grant=synth('dummy'),generation=synth('cycle'),cpu=1,admitted_ns=ts,
         expires_ns=ts+e.WALL,interpreter=synth('not-a-python'))
o['resources'].update(available=72*e.U,commitments=[[synth('other'),32*e.U,0]],
    cores=1000000,tasks=3,threads=3,scratch=1<<20,quota=1<<20,free_bytes=1<<20,inodes=8,free_inodes=8)
def render(y,at=ts,auth=None):
    return wire.render('/invented/only',e.raw(y),auth or e.sha(e.raw(y)),o['interpreter'],at)
eq('no issued number',req['state'],'unissued')
s=render(o).decode('ascii').splitlines()
eq('one invocation',len([v for v in s if v.startswith('exec ')]),1)
eq('bound once',s[-1].endswith('/launch_dense.py --supervise '+e.sha(e.raw(o))))
eq('checks',sum('sha256sum -c --status' in row for row in s),2)
eq('single capacity',e.capacity(dict(o['resources'],commitments=[],available=40*e.U)),0)
eq('two capacity',e.capacity(o['resources']),32*e.U)
eq('charged once',e.capacity(dict(o['resources'],commitments=[[synth('other'),32*e.U,5*e.U]])),27*e.U)
eq('zero after charge',e.capacity(dict(o['resources'],commitments=[[synth('other'),2,3]])),0)
eq('sample room pair',98547527680-2*e.PENDING-e.HOST,21238116352)
eq('sample room single',98547527680-e.PENDING-e.HOST,55597854720)
for field,value,reason in [('available',72*e.U-1,'memory'),('cores',999999,'cpu-tasks'),('tasks',2,'cpu-tasks'),
    ('quota',None,'measurement'),('inodes',7,'disk'),('allocated_bytes',32*e.U-1,'budget'),
    ('commitments',o['resources']['commitments']*2,'growth')]:
    v=deepcopy(o)
    v['resources'][field]=value
    refuse('one '+field,lambda:render(v),reason)
for field,value,reason in [('method','other','task'),('entry',synth('wrong'),'binding')]:
    refuse(field,lambda:render(dict(o,**{field:value})),reason)
for i,m in ((0,3247),(2,29)):
    v=deepcopy(o)
    v['axis'][i]=m
    refuse('axis field '+str(i),lambda:render(v),'axis')
refuse('expired',lambda:render(o,ts+1),'time')
refuse('wrong caller pin',lambda:render(o,auth=synth('other')),'outer-pin')
def sizes(n):
    return tuple((k,9676711982 if k.endswith('.stream') else n-8 if k=='features' else 1) for k in e.ROLES)
h=synth('scope')
q=e.room(o,h,sizes(e.INPUT_LIMIT),(1,))
eq('fits original worker gate',r.budget_joint.usable(q,r.contract(),dict(sizes(e.INPUT_LIMIT)),ts,h))
eq('input max',e.INPUT_LIMIT,2224194978)
eq('floor',r.budget_joint.floor(r.contract(),dict(sizes(9)))-9,16029416030)
refuse('additional byte',lambda:e.room(o,h,sizes(e.INPUT_LIMIT+1),(1,)),'working-set')

# Fabricated events only, no member is opened and no real role locator is checked.
ins=NS(_fetch=r._fetch,a=NS(admin_bytes=r.a.admin_bytes,CLOSE=PurePosixPath('/imaginary/seal'),
                             FIXED={k:PurePosixPath('/imaginary')/k for k in e.ROLES}))
fl=NS(O_WRONLY=1,O_RDWR=2,O_CREAT=64,O_EXCL=128,O_TRUNC=512,O_APPEND=1024,
      O_DIRECTORY=65536,O_NOFOLLOW=131072)
def trace(case=''):
    t=e.Trace(ins)
    t.accept(ins.a.admin_bytes.__code__,{'role':'close'},str(ins.a.CLOSE),fl.O_NOFOLLOW,api=fl)
    for i,k in enumerate(e.ROLES):
        f=ins.a.FIXED[k]
        loc=dict(p=f,role=k)
        for parent in f.parts[:-1]:
            t.accept(ins._fetch.__code__,loc,parent,fl.O_DIRECTORY|fl.O_NOFOLLOW,api=fl)
        t.accept(ins._fetch.__code__,loc,'unlisted' if case=='role' and i==4 else f.name,fl.O_NOFOLLOW,api=fl)
    if case=='extra':
        t.accept(ins._fetch.__code__,loc,f.name,fl.O_NOFOLLOW,api=fl)
    if case=='provider':
        t.hook('open',('foreign',None,os.O_WRONLY))
    return t.closed()
eq('event policy',trace())
refuse('role mismatch',lambda:trace('role'),'role-file')
refuse('extra',lambda:trace('extra'),'unlisted')
refuse('unauthorized write',lambda:trace('provider'),'open-mode')
root=dict(lease=h,pid=17,generation=synth('g'))
child=dict(lease=h,ppid=17,pid=20,generation=synth('g'))
opened=dict(lease=h,roles=12,administrative=1,provider=0,extras=100)
returned=dict(lease=h,pid=20,private=True)
eq('independent wait',e.closing(root,child,opened,returned,h,17,0),None)
refuse('wrong pp',lambda:e.closing(root,dict(child,ppid=4),opened,returned,h,17,0),'parent-child')
refuse('missing return',lambda:e.closing(root,child,opened,{},h,17,0),'return')
refuse('nonzero',lambda:e.closing(root,child,opened,returned,h,17,1),'exit')
refuse('touched provider',lambda:e.closing(root,child,dict(opened,provider=1),returned,h,17,0),'audit')
eq('stage count',len(ctx.job.control.LABELS),19)
eq('sole entry',e.Parent(o,h).entry_for(mt.NAME,b.METER,mt.BASIS)==(e.PROGRAM,wire.ENTRY))
eq('control byte unit',e.strict(e.raw(o))==o)
eq('not exercising service',__name__=='__main__' and sys.flags.isolated==1)
print('NEW ENGINE DELTA PASS. No site operation, private input, original calculation or real allocation.')
