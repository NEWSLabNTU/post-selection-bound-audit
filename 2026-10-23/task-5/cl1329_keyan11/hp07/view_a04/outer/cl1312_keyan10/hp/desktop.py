"""PC coordinator only. Not a counter, signature source, or issuer.
Each call consumes an actual original administrative receipt. The desktop
operator holds the unique durable lock even across process death. A second
object must never be constructed to recover an uncertain run.
"""
from hashlib import sha256

def require(x):
    if not x:raise ValueError('HP07 LOCK')

class Desk:
    def __init__(self,pc,activation,reconciliation,projection,registry,plan):
        self.phase='LOCK'
        require(registry.check_live_original(pc.RUN,pc.GRANT,pc.MANIFEST,pc.PLAN) is True)
        self.pc,self.a,self.r,self.combo=pc,activation,reconciliation,projection
        self.registry,self.plan=registry,plan
        self.items=pc.obligations(plan)
        self.phase='ready'
    def enter(self,state):
        current,self.phase=self.phase,'LOCK'
        require(current==state)
    def accept(self,kind,raw):
        require(type(raw) is bytes and len(raw)>0)
        digest=sha256(raw).hexdigest()
        # Never trust a caller-provided authenticated flag. Bind to the exact
        # original bytes returned by the responsible operator's channel.
        x=self.registry.authenticate_original(kind,raw,digest)
        require(x.authenticated is True and x.run==self.pc.RUN and x.grant==self.pc.GRANT)
        return x
    def prefix(self,raw):
        self.enter('ready')
        self.counter=self.accept('P',raw)
        self.pre=self.a.pc_prefix(self.pc,self.plan,self.counter,raw)
        self.phase='prefix'
        return self.pre
    def continuation(self,p,a,raw):
        self.enter('prefix')
        require(p==self.pre.pc_prelog and self.pc.digest(a)!=p)
        x=self.accept('PA',raw)
        self.pa=self.a.pc_continue(self.pc,self.plan,self.counter,p,a,x)
        self.phase='linked'
        return self.pa
    def close(self,heldout,combination,outer,readback):
        self.enter('linked')
        items=[self.accept(k,b) for k,b in zip(('origin','CL253','outer','durable'),
                                               (heldout,combination,outer,readback))]
        require(self.registry.same_original_exchange(self.pre,self.pa,*items) is True)
        result=self.combo.close(self.a,self.pc,self.r,self.plan,self.counter,self.pa,*items)
        require(result['state']=='ACCOUNTED_ONLY' and result['retry'] is False)
        self.phase='accounted'
        return result
