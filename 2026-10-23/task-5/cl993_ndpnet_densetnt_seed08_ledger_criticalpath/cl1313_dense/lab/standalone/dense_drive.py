"""Detached A only. New private directory under the original home, fresh endpoint keys per pair."""
from contextlib import contextmanager
from pathlib import Path
import os,time
from profile13 import A,I,PROFILE,LIMITS,ROUTE,SEALED,VAULT,BASE,SEEDS,spec,valid
from bridge.transfer import need,sha,SIZE,pinned
from bridge.reader import ident

def bind(plan,release):
    import sealed,vault
    need(str(vault.R)==BASE and vault.domain()>=32*10**9)
    for mod,pin in ((sealed,SEALED),(vault,VAULT)):
        need(sha(Path(mod.__file__).read_bytes())==pin)
    need(plan['route']==ROUTE==release['route'] and plan['profile']==PROFILE and plan['limits']==list(LIMITS))
    need(plan['per_seed']==SIZE and plan['total']==3*SIZE)
    need(set(plan['pair'])==set(map(str,SEEDS)) and len(set(plan['pair'].values()))==3)
    need(type(release['drive_budget']) is int and release['drive_budget']>=3*9710000000)
    pinned(release['drive_capacity_proof'])
    need(release['no_other_route'] is True and release['timeout']==plan['io_timeout'])
    for key in plan['pair'].values():
        pinned(key)
        need(not os.path.lexists(vault.R/('sealed_'+key)))

class DenseRoutes:
    def __init__(self,plan,admin):
        self.plan,self.admin,self.count=plan,admin,0

    @contextmanager
    def open_once(self,pin,role,seed,pair):
        import vault
        p=self.plan
        need(ident(p)==pin and role==p['stage'] and role in (A,I))
        need(seed==SEEDS[self.count] and pair==p['pair'][str(seed)])
        self.count+=1
        session=self.admin.admin
        offer,peer=session.pop(str(seed))
        need(offer.public['spec']==spec(pair,seed,p['io_timeout']))
        need(offer.public['source'] is (role==A))
        valid(peer,I if role==A else A,offer.public['spec'])
        limit=min(self.admin.release['expiry'],time.time()+offer.expiry-time.monotonic())
        need(time.time()<limit)
        store=vault.Vault(role==A,pair,limit,False)
        ep=offer.open_once(peer,store)
        yield ep
        need(self.admin.confirm_closed(pin,role,seed,ep,store) is True)
