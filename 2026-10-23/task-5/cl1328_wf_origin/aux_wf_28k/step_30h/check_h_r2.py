"""Only artificial new seams. No invocation of the site entry or source readers."""
import io,hashlib,sys,types,zipfile,copy
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
def verify(x):
    if not x:raise AssertionError('check')
pins={'w06.pyz':'54935c9969ca7df3c066509288d2b1fbdff3c3372e91438497cc8d1899b7024f','pool.pyz':'6c3d372a228f8123e6ca39055d1d0d3625f2bd8560ffa8a6b3ac8ec307a7ceeb'}
def pin():
    for f,h in pins.items():verify(hashlib.sha256((D/f).read_bytes()).hexdigest()==h)
pin()
with zipfile.ZipFile(D/'w06.pyz') as seed,zipfile.ZipFile(D/'pool.pyz') as pool:
    verify(all(seed.read(k)==pool.read(k) for k in seed.namelist()))
    verify(set(pool.namelist())-set(seed.namelist())=={'check7_h.py','reduce_h.py'})
sys.path.insert(0,str(D/'pool.pyz'))
for x in ('pwd','resource'):
    sys.modules[x]=types.ModuleType(x)
import access_h as a
import seed_h as s
import reduce_h as p
verify(all(str(D/'pool.pyz') in m.__file__ for m in [a,s,p,s.j,s.b,s.w,p.seven]))
def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('guard')
print('same members and pinned imports OK')
hx=a.sha(b'dummy')
auth=dict(owner=a.OWNER,role='06',build=s.native.BUILD,axis=hx,locators=hx,inputs='dummy',
    mode='LEDGER',first=None,seals=dict.fromkeys(('input_gates','zero_gates',*s.LABELS),hx),
    checks=dict.fromkeys('ordered eligibility construction independent freeze custody resources'.split(),hx),
    gates={t:{'pass':True,'receipt':hx} for t in a.STEPS[:3]})
s.admission(auth,20261006)
bad=copy.deepcopy(auth)
bad['gates']['06']['pass']=False
reject(lambda:s.admission(bad,20261006))
verify(s.mode(dict(mode='FIRST',first=hx))=='FIRST')
reject(lambda:s.mode(dict(auth,first=hx)))
reject(lambda:s.mode(dict(auth,mode='FIRST')))
print('selected gate and exclusive native routes OK')
def data(top=0):
    stream=io.BytesIO()
    side=s.w.wire(dict(identity={'tag':'artificial'},window={'q':1}))
    t=np.zeros((1,6,30,2),dtype=np.float32)
    t[0,0,:,0]=3
    np.savez(stream,trajectory=t,probability=np.array([[.5,.5,0,0,0,0]],dtype=np.float32),
        top1=np.array([top],dtype=np.int16),side_json=np.frombuffer(side,dtype=np.uint8))
    return stream.getvalue()
def decoder(t=0,q=1):return s.top(data(t),1,False,{'tag':'artificial'},{'q':q})
take=decoder()
verify(take.flags.owndata and take.shape==(1,30,2) and np.all(take[0,:,0]==3))
reject(lambda:decoder(1))
reject(lambda:decoder(q=2))
print('new buffer decode, first tie and side identity OK')
def make(sid,big):
    key=dict(recording_id=sid,center_id='art-ego',anchor_us=1)
    wid=a.sha(a.wire(key))
    slots=tuple(['art-ego']+(['art-%02d'%i for i in range(1,32)] if big else [None]*31))
    c=s.j.Cell(s.w.Frame(1 if big else 0,sid,wid),slots,('art-new',) if big else (),31 if big else 0,0 if big else None)
    y=np.zeros((30,2),dtype=np.float64)
    def traj(n,x):return np.repeat(np.asarray([[[x,0.]]],dtype=np.float32),n*30,axis=0).reshape(n,30,2)
    native=traj(63 if big else 1,3)
    if big:native[32,:,0]=1
    q=traj(31,2) if big else None
    v=traj(len(native),3)
    if big:v[32,:,0]=4
    row=s.one(c,'LEDGER',(native,q,q,v,v),y)
    verify(row[3][0]==3000. and row[4]==([2000.]*31 if big else []))
    verify(row==s.one(c,'FIRST',(np.asarray(row[3]),q,q,v,v),y))
    reject(lambda:s.one(c,'LEDGER',(native,q,q,v,v),y[:29]))
    return [key,*row[2:]]
big=make('art-z',True)
small=make('art-a',False)
print('one target for four outputs, original J identity, shape and empty menu OK')
ws=a.sha(a.wire([a.sha(a.wire(row[0])) for row in (small,big)]))
def unit(seed,rows):
    return p.rebuild([a.wire(r) for r in rows],seed,hx,ws)
units=[unit(seed,(big,small))[0] for seed in s.w.SEEDS]
u=units[0]
verify(u.layout.selected==(1,0))
verify(u.search[s.w.FIRST[0]].values[0]['P']==1000.)
for i in [0,1]:
    col=s.b.incoming(u,i,tuple(x.source for x in units))
    verify(all(col.values[0]['dp',seed]==-1000. and col.values[1]['dp',seed]==0. for seed in s.w.SEEDS))
wrong=a.parse(a.wire(big))
wrong[1][32][4]='art-wrong'
reject(lambda:unit(s.w.SEEDS[0],(wrong,small)))
reject(lambda:unit(s.w.SEEDS[0],(big,big)))
wrong=copy.deepcopy(big)
wrong[-1].pop()
reject(lambda:unit(s.w.SEEDS[0],(wrong,small)))
print('physical key, axes, both signed incoming routes and incomplete-grid stops OK')
missing={'missing':'INPUT','receipt':hx}
verify(p.status('06',missing,auth['gates']).seed==20261006)
reject(lambda:p.status('06',dict(missing,missing='GATE'),auth['gates']))
e=s.j.Estimate((20261006,*s.w.FIRST[0]),dict(aligned=1.),dict(aligned=(1.,1.)),dict(aligned=0),dict(aligned=4))
verify(p.publish(e)['fields']==[{'metric':'aligned','n':4}])
verify('point' in p.publish(e._replace(support={'aligned':5}))['fields'][0])
print('missing-vs-gate and support threshold OK')
pin()
print('END synthetic-only')
