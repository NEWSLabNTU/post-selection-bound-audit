"""PC draft for the pre-bound WF first-read supervisor only. No issuer."""
from .parent import run_seed,combine
from .item7 import need,SEEDS

class Prelabel:
    def __init__(self,site,src):
        self.site,self.src=site,src
        self.bound=[]
        self.started=False
    def admit_nonlabel_only(self,src,stores):
        need(not self.started and self.src is src and set(stores)==set(SEEDS))
        self.started=True
        return self.site.auth.allow_prelabel_only(src,stores)
    def seal_order_binding(self,s,r,pre,orders):
        need(self.started and s==SEEDS[len(self.bound)] and r is self.src.roster)
        need(pre['actions']==3150786 and pre['outside']==0)
        binding=self.site.m.adapter.private_binding(self.src,s,orders)
        self.bound.append(s)
        return self.site.auth.bind_after_verified_order(s,r,pre,binding,orders,self.src.stages)
    def close_nonlabel_once(self,r,result):
        need(tuple(self.bound)==SEEDS and self.src.phase=='done' and r is self.src.roster)
        return self.site.auth.seal_prelabel_once(r,result)
def nonlabel(m,auth,modules,receipts,F_bytes,files_bytes):
    site=m.physical.bind(auth,m,modules,receipts,F_bytes,files_bytes)
    source,stores=m.adapter.prepare(site)
    return m.ingress.prelabel(m,Prelabel(site,source),source,stores)
def one(site,s,roster,orders,model_identity,idx,cuts,tolerance):
    need(s in SEEDS)
    a=site.m.adapter.Unopened(site,s,roster,orders,model_identity,cuts)
    run_seed(site.m,site.auth,s,roster,a,orders,model_identity,idx,cuts,tolerance)
    need(a.state=='exhausted')
def pool(m,auth,roster,idx,eps):
    combine(m,auth,roster,idx,eps)
