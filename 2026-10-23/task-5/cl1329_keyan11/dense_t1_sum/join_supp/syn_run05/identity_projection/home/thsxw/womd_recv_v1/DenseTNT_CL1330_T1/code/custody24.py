"""One T1 event per original endpoint. Only administrative receipts leave the restricted process."""
import os,time
from profile13 import ident,need,SEEDS
from registry_ab import prior,write_once,folder
from pair24 import S,T,R,HOST
from bridge.controller import KEYS
from bridge.transfer import WEIGHTS,B2
from activation24 import RESULT,OWNER24,CLOSE
def sequence(host):
    ops=[]
    if host=='241':
        ops=[(R,'open',0)]+[(R,'full-scan',s) for s in SEEDS]
    for s in SEEDS:
        if host=='118':
            ops.extend((S,n,s) for n in ('open','private-source-read','private-delivery','restricted-ack'))
        else:ops.extend((T,n,s) for n in ('open','private-consumption','table-validated'))
    ops.append((S,'private-close',0) if host=='118' else (T,'table-consumption-close',0))
    return ops
def proof(p,s):
    k=str(s)
    return dict(seed=s,refs=p['refs'],manifest=B2,checkpoint=WEIGHTS[s],close=p['closes'][k],
                table=p['tables'][k],build=p['builds'][k])
class Registry:
    def __init__(self,j,host,g,plans,observed,records,acks,verify):
        need(g['scope']=='T1' and g['ruling']==g['owner']!=OWNER24)
        need(plans[2]['ruling']==g['ruling'] and plans[2]['activation']==g['activation'])
        need(plans[0]['authority']==plans[1]['authority']==ident(g))
        self.fd,self.host,self.g,self.obs=j,host,g,observed
        self.guard=verify
        self.role=S if host=='118' else T
        self.p=dict(zip((S,T,R),plans));self.h={k:ident(v) for k,v in self.p.items()}
        self.seq=sequence(host);self.i=0;self.checked=False;self.s=None
        self.records,self.acks=records,acks
        self.start=folder(j)
        self.deadline=g['handoff_by']
        self.aborted=False;self.intakes=set()
        need(not os.listdir(j) and self.guard())
    def valid(self):
        return (not self.aborted and folder(self.fd)==self.start and time.time()<self.deadline
                and all(ident(self.p[k])==v for k,v in self.h.items()))
    def verify_original_release(self,h,role,attempt):
        return self.valid() and self.h[role]==h and self.p[role]['attempt']==attempt
    def confirm_unspent_and_no_prior_output(self,p,o):
        return self.valid() and p is self.p[self.role] and o is self.obs and self.i==0 and not os.listdir(self.fd)
    def reconcile_runtime_and_imports(self,p,o):
        return p is self.p[self.role] and o is self.obs and self.guard() is True
    def verify_restricted_domain_pair(self,p,o):
        need(not self.checked and self.valid() and p is self.p[self.role] and o is self.obs)
        need(p['pins']==self.p[S]['pins']==self.p[T]['pins'] and self.p[R]['table_plan']==self.h[T])
        self.checked=True
        return True
    def verify_bound_evidence(self,k,h,p):
        need(self.valid())
        if p is self.p[R]:
            return h=={'owner_source_ruling':self.g['ruling'],'active_release':self.g['activation'],'B5':RESULT}[k]
        need(p is self.p[self.role])
        if k=='restricted_refs':return h==self.g['refs']
        s=str(self.s)
        if k=='origin':return self.role==S and h==ident(p['origin'][s])
        if k=='independent_private_close':return self.role==T and h==p['closes'][s]
        return k=='matched_runtime' and self.role==T and h==p['builds'][s]==p['main_builds'][s]
    def private_record(self,h):
        need(self.valid() and self.host=='241' and h in self.records)
        if h==CLOSE:need(self.i==0)
        else:
            need(self.s in SEEDS and h==self.p[R]['intakes'][str(self.s)] and h not in self.intakes)
            self.intakes.add(h)
        need(ident(self.records[h])==h)
        return self.records[h]
    def accepted_pair(self,p,s):
        need(self.valid() and self.host=='241' and p is self.p[R] and self.s==s)
        return self.acks[s]
    def advance(self,role,name,s,h):
        need(self.valid() and self.checked and self.seq[self.i]==(role,name,s))
        n=str(self.i)+'-'+name
        row=dict(plan=self.h[role],attempt=self.p[role]['attempt'],step=name,seed=s,body=h,at=time.time_ns())
        write_once(self.fd,n,row);need(prior(self.fd,n)==row)
        self.i+=1;self.s=s
        return True
    def consume_once(self,pin,role,attempt,name,s):
        need(self.verify_original_release(pin,role,attempt) and HOST[role]==self.host)
        need(name in ('open','full-scan','private-source-read','private-delivery','private-consumption'))
        return self.advance(role,name,s,None)
    def append_private_once(self,pin,name,s,h,body):
        need(self.h[self.role]==pin and ident(body)==h)
        if name=='hold':
            self.aborted=True
            write_once(self.fd,'hold',dict(step=self.i,seed=s,hash=h))
            return True
        if s:
            need(s==self.s and name in ('restricted-ack','table-validated'))
            need(body==dict(seed=s,accepted=ident(proof(self.p[self.role],s))))
        else:
            need(name in ('private-close','table-consumption-close') and body==dict(plan=pin,seeds=list(SEEDS)))
        return self.advance(self.role,name,s,h)
    def received(self):
        need(self.valid() and self.i==len(self.seq)-int(self.role==T))
        need(self.role==S or len(self.intakes)==3)
        return ident([ident(proof(self.p[self.role],s)) for s in SEEDS])
    def continue_cpu(self):
        need(self.role==T and self.valid() and self.i==len(self.seq)-1)
        self.deadline=self.g['expires_ns']/10**9
    def complete(self):
        need(self.valid() and self.i==len(self.seq))
        return ident([prior(self.fd,str(i)+'-'+step) for i,(_,step,_) in enumerate(self.seq)])
