"""PC candidate. Translates verified authority and synchronized administrative readings.
No token generator, network, site probe, scheduler daemon or evaluation access."""
from dataclasses import asdict,dataclass
from pathlib import Path
from hashlib import sha256
import json
from first_bucket import Claim,need,headroom
from parent import Snapshot

def identity(v):
    return sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),
                             allow_nan=False).encode()).hexdigest()

@dataclass(frozen=True)
class Reservation:
    role:str
    status:str   # outstanding / running / released, verified by resource owner
    envelope:str # same nonempty name only for proven mutually exclusive commitments
    cap:int
    reflected:tuple=()

def growth(reservations):
    """Each active occupant contributes at most its unreflected future growth.
    Shared memory is named by verified device/inode, anonymous pages by unique task.
    A release revokes the future claim, never adds back memory to the sample.
    """
    roles=set();charges={};residents=set()
    for r in reservations:
        need(r.role not in roles and r.envelope and r.status in ('outstanding','running','released'))
        roles.add(r.role)
        if r.status=='released':continue
        need(type(r.cap) is int and r.cap>0 and (not r.reflected or r.status=='running'))
        env=charges.setdefault(r.envelope,[])
        if r.status=='running':need(not any(a.status=='running' for a in env))
        for key,size in r.reflected:
            need(key and key not in residents and type(size) is int and size>=0)
            residents.add(key)
        env.append(r)
    need({'K6','T1','WF','a02'}<=roles)
    # For an exclusive handoff the existing occupancy will be freed before its replacement.
    return tuple(Claim('ext.'+k,max(x.cap for x in rows),tuple(pair for r in rows for pair in r.reflected))
                 for k,rows in charges.items())

class Admission:
    def __init__(self,authority,resources,release):
        self.authority,self.resources,self.release=authority,resources,release
    def precheck(self,t,root,provider,pins):
        # Signed external grant binds the complete record including ticket and source set.
        # context identifies the fixed scope, independent of first_pin, avoiding self-hashing.
        r=self.release
        need(self.authority.verify(r) is True)
        need(r['ticket']==json.loads(json.dumps(asdict(t))) and identity(r['scope'])==t.context)
        need(root.resolve(strict=True)==root==Path(r['root']) and not any(root.iterdir()))
        a=r['scope']
        need((a['site'],a['scope'],a['host'],a['entropy'],a['groups'])==('S5','E9','241',125705,107))
        need(a['model']=='NDPNet' and a['training']=='pending_control' and a['mode']=='integrated')
        need(tuple(a['pins'])==pins and provider.binding.verify_package(a) is True)
        need(self.authority.unused(t.attempt,t.context,root) is True)
        return True
    def snapshot(self,live):
        # No reuse of an earlier sample's K6/A02 credit or CPU mask.
        r=self.resources.current(dict(live))
        need(self.resources.verified(r,dict(live)) is True)
        c=growth(r.reservations)
        need(set(r.workers)<=set(live.values()))
        return Snapshot(min(r.available,r.cgroup_headroom),c,dict(r.workers),tuple(r.cpus),
                        r.priority_clear,r.io_clear,r.no_swap,r.disk_clear,r.sampled_ns)
