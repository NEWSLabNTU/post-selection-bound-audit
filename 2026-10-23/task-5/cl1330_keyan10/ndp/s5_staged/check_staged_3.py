"""Only synthetic resource states, pipes and fake payloads on PC. No deployment or issuer."""
import os,sys,json,time,tempfile
from pathlib import Path
from dataclasses import replace
from unittest.mock import patch
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import authority_pc as pc
import parent as p,site_resources as sr, admission, lane
from types import SimpleNamespace as NS
G=2**30
H=3600*10**9
def need_no(f):
    try:f()
    except ValueError:return
    raise AssertionError('should reject')

def worker(t,j,cpu,pipe,stop,case):
    pid=os.getpid()
    pipe.send(('ready',pid,t.context,j,cpu))
    op=pipe.recv()
    assert op[:4]==('open',t.context,j,pid)
    high=10*G
    ck=lane.Stages(t,j,cpu,pid,pipe,stop,lambda:high)
    for m,(group,name,seed) in enumerate(p.stage_plan()[j],1):
        if (j==1 and m==22) or (j==2 and m==2):time.sleep(1.25)
        ck(group,name,seed)
        if j==1 and m==17:
            pipe.send(('zero',dict(pid=pid,context=t.context,first_pin=t.first_pin,seeds=3,views=6,total_ns=2*H+1,
                                   group_ns=2*H,cpu_ns=2*H,peak_bytes=high)))
            ack=pipe.recv()
            assert ack[-1] is True and ack[-2]>=0
    if j:
        raw=('example-'+str(j)).encode()
        pipe.send(('packet',j,12 if j<=3 else 4,lane.digest(raw)))
        pipe.send_bytes(raw)
    else:
        pipe.send(('collect',0,7))
        for peer in range(1,20):
            assert pipe.recv()[0]==peer and pipe.recv_bytes()==('example-'+str(peer)).encode()
        pipe.send(('reduced',107,'f'*64))
    pipe.send(('done',pid,j,high,1,1))
    pipe.close()

class Fake:
    def __init__(self,root):
        self.resources=self; self.root=root
        self.only_first=True; self.hist=[]; self.zero_wait=0; self.admission=0; self.expanded=0
    def precheck(self,t,root,provider,pins):
        return root==self.root and not any(root.iterdir())
    def snapshot(self,live):
        # Transient shortage at first phase, and again at P0 after record but before decision.
        self.hist.append(tuple(live))
        if (self.root/'p0.json').exists() and not (self.root/'decision.json').exists():
            self.zero_wait+=1
            enough=self.zero_wait>1
        elif not (self.root/'used.json').exists():enough=True
        else:
            self.admission+=1
            enough=self.admission>1
        if (self.root/'decision.json').exists():
            self.expanded+=1
            if self.expanded<6:assert set(live)<={1}
            else:self.only_first=False
        return p.Snapshot(60*G if enough else 0,(),{},(1,2,3),True,True,True,True,time.time_ns())

def run():
    assert len(pc.pins())==98
    t=p.Ticket('fixture','example',(1,2,3),3,1e-6,20*G,4*H,1250,time.time_ns()+576*H,6*H,576*H,'f')
    assert pc.ready(dict(after_external_growth=14*G)) and not pc.ready(dict(after_external_growth=14*G-1))
    K,A=sr.ORIGIN['K6'],sr.ORIGIN['a02']
    rows=[dict(role='K6',status='running',envelope='dense',cap=94*G,pid=K[2],tick=K[3],banks=True),
          dict(role='T1',status='outstanding',envelope='dense',cap=70*G),
          dict(role='a02',status='running',envelope='a02',cap=20*G,pid=A[2],tick=A[3],on_exit='reserve'),
          dict(role='WF',status='released',envelope='WF',cap=0),
          dict(role='management',status='outstanding',envelope='management',cap=2*G)]
    def status(pid,high=None):
        if pid==K[2]:return K[3],1,15*G,True
        if high is not None:high.append(11*G)
        return A[3],1,8*G,True
    with patch.object(sr,'status',status),patch.object(sr,'banks',lambda pid:(('d1',9*G),('d2',9*G),('d3',9*G))):
        claims=admission.growth(sr.reserved(rows,admission.Reservation))
    x=p.Snapshot(69*G,claims,{},t.cpu_set,True,True,True,True,0)
    free,d,slots,ok=p.room(t,x,{},1,0)
    assert d=={'ext.dense':52*G,'ext.a02':3*G,'ext.management':2*G,'s5.1':12*G} and free==0 and ok
    assert not p.room(t,replace(x,available=x.available-1),{},1,0)[-1]
    assert p.room(t,replace(x,available=x.available-7*G,credits={1:('child',7*G)}),{1:dict(p=NS(pid=1),cpu=1)},None,0)[0]==0
    stages=p.stage_plan()
    assert sum(map(len,stages.values()))==1732
    ifn=lambda:dict(state='running',serial=0,p=NS(pid=1),cpu=1)
    for z in ((1,'plants',None,21*G),(2,'plants',None,9*G),(1,'joint',None,9*G)):
        seq,k,s,ph=z
        need_no(lambda:p.stage_in(ifn(),('stage',1,t.context,1,1,seq,None,k,s,ph),t,1,stages[1]))
    with tempfile.TemporaryDirectory() as d:
        r=Path(d)
        site=Fake(r)
        with patch.object(lane,'work',worker),patch.object(p,'RECHECK_NS',10**6):
            assert p.run(t,r,site,'no-input')=='f'*64
        print(site.zero_wait,site.admission,max(map(len,site.hist)))
        assert site.zero_wait==2 and site.admission>1 and max(map(len,site.hist))==3
        assert len(list(r.glob('*used.json')))==20 and len(list(r.glob('b*.exit.json')))==20
        assert json.loads((r/'decision.json').read_bytes())['forecast']['width']==1
        assert json.loads((r/'closed.json').read_bytes())['groups']==107
        print('PASS 98 files, HWM, one byte, no double count, 20 GiB guard, order, 1732 phase ACKs, transient phase and P0 wait, j1 only then width 3, 20 exits. No scientific inputs.')
if __name__=='__main__':run()
