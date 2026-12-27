"""Small generated records only. Check the new disk/ordering seam, not an admission test."""
import sys,os,hashlib,json,tempfile
from pathlib import Path
from types import SimpleNamespace as NS
for t in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'): os.environ[t]='1'
P=Path(__file__).resolve().parent
T=P.parents[2]
B=T/'cl1329_keyan11/da29/r2'
sys.path[:0]=[str(P),str(B/'collect_01'),str(B)]+[str(T/x) for x in (
    'cl1321_keyan10/candidate/t1','cl1320_keyan10/supplement','cl1323_keyan10','cl1324_keyan10','cl1324_keyan10/dense')]
import numpy as np
import staged as s
from fit29 import independent
import mtr_sink29_r2 as sink
H=lambda b:hashlib.sha256(b).hexdigest()
assert __debug__
for m in (s,s.main,s.three,s.native,s.dual,sink):
    print(m.__name__,H(Path(m.__file__).read_bytes()),flush=True)
assert H(Path(s.main.__file__).read_bytes())=='a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609'
assert H(Path(s.three.__file__).read_bytes())=='2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38'
seeds=s.three.SEEDS
ids=tuple(sorted(k for fold in range(5) for k in [x for x in ('s%04d'%j for j in range(150)) if independent.fold(x)==fold][:5]))
n=len(ids)
draws=np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(20000,n))
slots=['id%02d'%i for i in range(32)];outs=['x']
menu=s.native.menu(slots,outs)
na=len(menu)
index=H(s.wire(ids))
def fixture(seed,i):
    rng=np.random.default_rng([seed,i])
    h=np.zeros((32,21,39));h[0,:,35]=1.
    m=NS(sid=ids[i],ego=slots[0],superset_index=i,lexical=i,slots=slots,outs=outs,physical=menu,
        stage=dict(context=[{'current_valid':False}]*31,outside=[{'current_valid':False}]),objects={},selected_ids=set(),
        history=dict(s0_obj_trajs=h,s0_obj_trajs_mask=np.ones((32,21),bool)))
    q=rng.normal(size=(na,64,30,2))
    p=rng.uniform(.001,.1,(na,64));p[:,0]=.2+rng.random(na);p/=p.sum(1)[:,None]
    raw=dict(probs=p,traj=q,kept_ids=np.tile(np.arange(6),(na,1)),kept_traj=q[:,:6],top1=np.zeros(na,np.int16),
             a_type=[t[0] for t in menu],o_slot=[t[1] for t in menu],i_index=[t[2] for t in menu])
    return m,raw,rng.normal(size=(30,2)),np.full((30,2),20.),q[1:32,0]
class Disk:
    def __init__(self,base,mode):
        self.base,self.mode=base,mode
        self.log=[]
    def begin_exclusive(self,seed,arm):
        if arm=='C': assert self.log==['F.open','F.bound']
        self.log.append(arm+'.open')
        target=self.base/arm
        f=target.open('xb')
        self.active=f
        def finish(token):
            f.flush();os.fsync(f.fileno());f.close()
            fd=os.open(self.base,os.O_DIRECTORY)
            os.fsync(fd);os.close(fd)
            assert H(target.read_bytes())==token
            if self.mode==arm+'.refuse':return None
            self.log.append(arm+'.bound')
            return token
        return NS(write=f.write,seal_and_verify=finish)
    def failed(self,seed,arm,kind):
        self.active.close()
        self.log.append(arm+'.failed')
def parse(data,arm,F):
    with data.open('rb') as f:
        header=json.loads(f.readline())
        assert header['formal']==F and header['arm']==arm
        for k in ids:
            r=json.loads(f.readline())
            assert (r['sid'],r['rows'],r['order_rows'])==(k,na,31)
            v=np.frombuffer(f.read(na*64),dtype='<f8').reshape(na,8)
            o=np.frombuffer(f.read(31*16),dtype='<f8').reshape(31,2)
            assert np.array_equal(v[:,4:],v[0,:4]-v[:,:4]) and np.array_equal(o[:,1],v[0,0]-o[:,0])
            assert (r['fixed'] is None)==(arm=='F')
        assert not f.read(1)
def perform(seed,mode):
    counts={'F':0,'I':0,'C':0,'O_CERT':0}
    hold=[]
    def source():
        for i in range(n):
            row=fixture(seed,i)
            counts['F']+=1
            hold.append(row)
            yield row
    def side():
        for m,a,y,cv,o in hold:
            counts['I']+=1
            yield m,a,[0.]*14+[1.,2.,0.,0.],1.,y
    def cert():
        for i,(m,a,y,cv,o) in enumerate(hold):
            assert 'F.bound' in disk.log
            counts['C']+=1
            q=a['traj'].copy()
            if seed==seeds[-1]:q[0,0,:,0]+=.008
            yield m,dict(a,traj=q,kept_traj=q[:,:6])
    def order():
        for i,(m,a,y,cv,o) in enumerate(hold):
            counts['O_CERT']+=1
            yield ('bad' if mode=='O.bad' and i==1 else m.sid),slots[1:],o
    v=NS(seed=seed,model='MTR',table=(np.arange(1,10)*.5,np.full((10,30,2),.007)),
         tolerance=(1e-8,1e-9),cuts=(.5,2.),stream=source(),independent=side())
    c=NS(seed=seed,ordered=ids,stream=cert())
    b=NS(seed=seed,counts=(n,n*na,n*31),index=index,
         **{k:H(s.wire([seed,k])) for k in ('F','C','O','O_CERT')})
    with tempfile.TemporaryDirectory() as t:
        disk=Disk(Path(t),mode)
        try:z=s.seed_stage(seed,ids,range(n),v,draws,c,order(),disk,b)
        except ValueError:
            if mode!='F.refuse':raise
            assert disk.log==['F.open','F.failed'] and counts['C']==counts['O_CERT']==counts['I']==0
            print(mode,disk.log,counts,flush=True)
            return
        assert z.product.gate['pass'] and H((disk.base/'F').read_bytes())==z.receipts['F']
        parse(disk.base/'F','F',None)
        if mode=='ok':
            assert disk.log==['F.open','F.bound','C.open','C.bound'] and set(counts.values())=={n}
            parse(disk.base/'C','C',z.receipts['F'])
        else:
            assert z.failure and not z.C and disk.log==['F.open','F.bound','C.open','C.failed']
        print(seed,mode,disk.log,counts,flush=True)
        return z
perform(seeds[0],'F.refuse')
parts={seed:perform(seed,'ok') for seed in seeds}
r=s.combined(parts,ids,draws,index)
p=s.paired(r,parts,draws)
assert set(p)==set(seeds)|{'joint'} and not r.certificate_failed
assert all(abs(p[seeds[0]][k]['C_minus_F'][0])<1e-8 for k in p['joint'])
assert abs(p[seeds[2]]['W3']['C_minus_F'][0])>1e-8
for k,v in p['joint'].items():
    assert np.allclose(v['F'],r.internal['endpoint'][k]['joint'],atol=1e-9,rtol=0)
    assert v['grades'][0]==r.internal['endpoint'][k]['state']
assert set(sink.certificate_state(r,seeds)['seeds'])==set(map(str,seeds))
print('C after F and joint dispositions, 4 endpoints, paired draws, pinned F status and independent W3 response OK',flush=True)
parts[seeds[1]]=perform(seeds[1],'O.bad')
q=s.combined(parts,ids,draws,index)
tables=s.paired(q,parts,draws)
assert 'joint' not in tables and set(tables)=={seeds[0],seeds[2]}
assert q.internal['endpoint']==r.internal['endpoint'] and q.threshold==r.threshold
assert sink.certificate_state(q,seeds)['seeds'][str(seeds[1])]['state']=='failed'
print('C order mismatch preserves F and suppresses incomplete joint sensitivity. Synthetic only.')
