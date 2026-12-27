"""Only PC edge differences. One synthetic queue, no study files, real issued slots or research."""
import sys,time,json,tempfile,threading
from pathlib import Path
from dataclasses import replace
from types import SimpleNamespace as NS
here=Path(__file__).resolve().parent
s=here.parent
sys.path[:0]=[str(here),str(s/'advance_pc'),str(s/'conditional_a02'/'code'),str(s),
              str(s.parents[2]/'cl1330_keyan10/ndp'),str(s/'parent_pc')]
import parent as P,lane
assert Path(P.__file__).parent==Path(lane.__file__).parent==here
from check_parent import Local,PC,sha,P0
from first_bucket import first,Limits
import s5_buckets_pc as buckets

def ticket():
    from retained107 import engine as e
    p=dict(e.SPEC,group=list(P0));h=sha(p)
    pin=sha(dict(model='NDPNet',scope='E9',plant=p,scientific_approval=h,positive_control=h))
    return P.Ticket('artificial','PC_ONLY',(0,1),2,1e-6,200,10**12,1300,
                    time.time_ns()+10**14,10**10,10**14,pin)

class InvalidIdentity(ValueError):pass
class Intermittent(PC):
    def __init__(self,root):
        self.root=root
        self.cold=self.before_use=self.gap=self.after_exit=self.waiting=0
    def snapshot(self,live):
        snap=super().snapshot(live)
        small=replace(snap,available=0)
        if (self.root/'b02.exit.json').exists():raise InvalidIdentity()
        if not live and not self.cold:
            self.cold+=1
            return small
        if 1 in live and not self.before_use:
            self.before_use+=1
            return small
        if (self.root/'decision.json').exists() and 1 in live and 2 not in live:
            self.gap+=1
            return small
        if (self.root/'b01.exit.json').exists() and not live:
            self.after_exit+=1
            if self.after_exit==1:return small
        if 2 in live and not self.waiting:
            self.waiting+=1
            return small
        if 2 in live and (self.root/'b02.used.json').exists():return small
        return snap

def queue():
    P.RECHECK_NS=100_000_000 # test clock only, stock schedule is 30 seconds
    with tempfile.TemporaryDirectory(prefix='queue-fixture-') as d:
        root=Path(d)
        site=Intermittent(root)
        try:P.run(ticket(),root,site,site)
        except InvalidIdentity:pass
        else:raise AssertionError('unknown identity continued')
        def read(k):return json.loads((root/(k+'.json')).read_text())
        assert read('decision')['proceed'] and read('p0')['stage']['pid']==read('used')['pid']
        assert read('b01.exit')['rc']==read('b02.exit')['rc']==0
        assert len(read('stopped')['unstarted'])==18 and not (root/'b03.used.json').exists()
        assert site.cold==site.before_use==site.waiting==1 and site.gap and site.after_exit>=2
        print('PC waits before first launch and use, after j1 return and before j2 use; 2 exits 0, unknown identity stopped 18 unissued')

def edge(mode):
    t=ticket()
    env=Local(t.context,0,1)
    event=threading.Event()
    gate=lane.Gate(env.engine,t,event,0)
    def decision(z):
        if mode=='stop':event.set()
        else:gate.step_ns=t.end_ns-time.time_ns()
        return t.context,z.pid,z.first_pin,1,True
    calls=[]
    raw=env.engine.one
    def trace(*args):
        calls.append(args[7])
        return raw(*args)
    env.engine.one=trace
    with env.bound() as b:
        try:first(gate,buckets,b,Limits(t.context,'integrated',time.monotonic_ns(),t.max_p0_ns,200),
                  env.peak_bytes,decision)
        except ValueError:pass
        else:raise AssertionError('j1 continuation leaked')
        assert calls==[P0] and tuple(b.series.results)==(P0,)
    print('j1',mode,'blocked next group before one')
if __name__=='__main__':
    queue()
    edge('stop')
    edge('budget')
    t=ticket()
    a=P.forecast(t,dict(group_ns=100,total_ns=125),1,0)
    assert a['remaining_wall']==106*130+19*25+t.reserve_ns and a['projected_cpu']==a['remaining_wall']+125
    print('one lane forecast 11+12+12+16x4+7, 19 new setups, one reserve')
