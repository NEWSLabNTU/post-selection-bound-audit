from pathlib import Path as P
import sys,tempfile
sys.path.insert(0,str(P(__file__).resolve().parent))
from desk import *
from frames import unpack
def synth(p,s):
    t=obj((p/'ticket').read_bytes())
    x,m=snapshot(s,enc(t))
    v=m.caller241.bind(x,m)
    b=obj(x.binding)
    a=name(s)
    start=t['issued_s']+2
    slot=start+900
    raw={}
    def add(k,**kw):
        raw[k]=enc(dict(attempt=a,seed=s,**kw))
    info=dict(schema='wf-outer-1',parent=7,**{k:v[k] for k in ('attempt','args','host','args_sha','script_sha','ticket_sha')})
    raw['intent']=enc(dict(info,state='BEFORE_SPAWN',utc_s=start))
    info.update(intent_sha=H(raw['intent']),pid=8)
    raw['child']=enc(dict(info,state='SPAWNED',utc_s=start))
    raw['terminal']=enc(dict(info,state='EXIT_ZERO',utc_s=slot+1,exit_code=0,wait_status=0,signal=None,
        child_record_sha=H(raw['child']),archive_declaration='DECLARED'))
    add('room',free_mib=7449,available=110*2**30,credit=0,required=16*2**30,net=16*2**30,measured_ns=start*NSX)
    add('consume',free_mib=7449,parent=7,ticket_sha=H(x.ticket),prelog_sha=t['prelog_sha'],intent_sha=H(raw['intent']),consumed_ns=start*NSX+10)
    tm=(start+7)*NSX
    add('admin',status='MATCHED',binding_sha256=v['binding'],event='DEV_READ_RESERVED',time_ns=tm,
        marker_sha256=H(('%s DEV_READ_RESERVED %d %d\n'%(v['binding'],s,tm)).encode()))
    raw['public']=m.receipt.build(a,s,'SUCCESS',v['manifest'],v['binding'],tuple(b['inputs'][k+'_sha256'] for k in m.caller241.INPUTS),
       b['labels']['h5_sha256'],tuple(map(tuple,b['expected_fold_counts'])),0,0,1,H(b'mock'),slot)
    add('first',public_sha=H(raw['public']),observed_ns=slot*NSX+10)
    add('done',status='PENDING',finished_ns=(slot+2)*NSX,**{k+'_sha':H(w) for k,w in raw.items() if k!='room'})
    return raw
def packet(raw,first):
    b=b''.join(('WF241 %s %d %s\n'%(k,len(r),H(r))).encode()+r for k,r in raw.items() if (k in ('first','public'))==first)
    return unpack(b+b'WF241 END\n',first)
def main():
    with tempfile.TemporaryDirectory() as td:
        p=P(td).resolve()
        j.LOG=p/'mock.md'
        j.ROOT=p
        j.signal=lambda:None
        init='## 17 测试\n'.encode()
        put(j.LOG,init)
        j.incumbent=lambda:dict(afterLen=len(init),afterSha256=H(init),afterLast=17)
        for s in SEEDS:
            ticket=prepare(p,s,H(b'fixture'),b'mock',j.append,1710000000*NSX)
            need(len(obj(ticket)['prior'])==SEEDS.index(s))
            d=Desk(p,s)
            raw=synth(d.p,s)
            d.observe(**packet(raw,True))
            need(Desk(p,s).first_for(name(s))[0]=='SUCCESS_LOCKED')
            Desk(p,s).finish(packet(raw,False),j.append)
            print(s,'synthetic prelog, journal-exclusive/readback, ticket, bind, first, exit, accounting OK')
        need(len(prior(p,20261008,H(b'fixture')))==2)
        need(j.maximum(j.LOG.read_bytes())==23)
        need(j.LOG.read_bytes().startswith(init))
        print('No real desk, site, readings, tickets or results')
if __name__=='__main__':main()
