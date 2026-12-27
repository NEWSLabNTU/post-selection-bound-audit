"""PC artificial ID/shape checks only. No files, model, real sample, control or score."""
from same_pass import *
from hashlib import sha256
n=5858
ids=tuple(f'art-{i}' for i in range(n))
index=tuple(reversed(range(n)))
r=NS(ids=ids,store=index)
def members(i):return min(31,max(0,148468-i*31))
def digest(i):return sha256(('KEY-'+str(i)).encode()).hexdigest()
def row(i):
    m=members(i)
    return dict(key=dict(recording_id=ids[n-1-i]),window_id=digest(i),
                input_sha256=['s0'],slot_ids=list(range(m+1))+[None]*(31-m),
                actions=[dict(kind='S0')]+[dict(kind='D',slot=j) for j in range(1,m+1)])
f=[row(i) for i in range(n)]
nz=sum(members(i)>0 for i in range(n))
class Archive:
    def __init__(self):
        self.i=0
        self.tally=dict(windows=n,actions=148468,references=nz,nonempty=nz,empty=n-nz)
    def read_exact(self,i,key):
        need(key==digest(i) and i==self.i)
        self.i+=1
        m=members(i)
        if m==0:return NS(keys=[],reference=None)
        keys=[]
        for j in range(1,m+1):
            s=list(range(m+1));s.append(s.pop(j))
            keys.append(dict(slot=j,ordinal=i*31+j-1,outgoing=j,restored=j,
                             slot_ids=s+[None]*(31-m),input_sha256='s0' if j==m else 'other'))
        return NS(keys=keys,reference={},trajectory=np.full((m,1,30,2),i),
                  probability=np.ones((m,1)),top=np.zeros(m,dtype=int))
    def exact_eof(self):return self.i==n
def run():return wf_orders(r,Archive(),f,lambda t,p,k,m:need(t.shape==(m,1,30,2)))
for k,bad in [('key',dict(recording_id='wrong')),('window_id',ids[-1]),('input_sha256',['bad'])]:
    old=f[0][k];f[0][k]=bad
    try:run()
    except ValueError:pass
    else:raise AssertionError()
    f[0][k]=old
out=run()
for i,a in zip(index,out):
    assert a.shape==(members(i),30,2) and (a==i).all()
print('PASS artificial F metadata and mock O, reverse order, 5858 windows / 148468 rows incl last slot,',n-nz,'empty windows. Rejected wrong recording, window ID and last-slot anchor.')
print('Interface only. No real census, prediction, probability validation, receipt or score.')
