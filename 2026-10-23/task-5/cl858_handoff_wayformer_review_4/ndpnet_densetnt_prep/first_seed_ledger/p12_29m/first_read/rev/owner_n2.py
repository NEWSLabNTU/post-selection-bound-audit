"""Install no permissions. Caller owns authenticated first-use references, read isolation
and real counters. One worker and one Fit per authorized attempt. Results remain local."""
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
if 'load_n2' in sys.modules or sha256((D/'load_n2.py').read_bytes()).hexdigest()!='100e539d4df97bf9e782492398fb9148e5f96f9efa248f71a7b22f37dd150a5a':
    raise ValueError('loader')
sys.path.insert(0,str(D))
import load_n2
load_n2.load()
import reader_n as q
import job29r2 as job
from pair_n2 import pair,KEYS,need
from landing_pin import PIN
from reference_n import REFERENCE as REF
from preflight_n import identity,BASE


@dataclass(frozen=True)
class Fit:
    # Supplied by the common fitting owner, verified upstream before the worker starts.
    cell: str
    view: str
    seeds: tuple
    train_sha: str
    teacher: object

def fit_check(fit,reference):
    need(type(fit) is Fit and fit.cell=='NDPNet' and fit.view=='F0-29' and
         fit.seeds==KEYS and fit.train_sha==reference['INPUTS']['train_sha'] and
         callable(fit.teacher),'fit-binding')

def bind(first,refs,entries,view,proof,reference=REF):
    """first is the independently proven original reference, not a current self-report."""
    need(first['model']=='NDPNet' and first['scope']=='T1' and first['view']=='F0-29','T1')
    need(first['refs_sha']==reference['REF_SHA'],'first-reference')
    source=reference['INPUTS']
    need(all(first[k]==source[k] for k in ('roster','cache_sha','features_sha','order_sha','folds')),'first-inputs')
    need(view.cell=='NDPNet' and view.name=='F0-29' and view.columns==q.old.COLUMNS and
         view.axis and len(set(view.axis))==len(view.axis)==len(set(view.pins))==len(view.pins)
         and proof['support_sha']==identity(list(zip(view.axis,view.pins))),'support')
    members={k:source[v] for k,v in BASE.items()}
    for k,e in zip(KEYS,entries):
        b=refs[k]
        need(e['seed']==int(k) and e['sha256']==b['payload'] and
             e['manifest_sha256']==b['manifest_sha'],'seed-pair')
        members['manifest/'+k]=b['manifest_sha']
        members['stream/'+k]=b['payload']
    need(len(entries)==3 and len(members)==9 and set(proof['members'])==set(members),'list')
    for k,h in members.items():
        m=proof['members'][k]
        need(m['isolated_no_label'] is True and m['sha256']==h,'member')
    return members


class Opens:
    def __init__(self,members,capability):
        self.members=dict(members)
        self.capability=capability
        self.started=set()
        self.closed=set()

    @contextmanager
    def open(self,role,pin):
        need(role in self.members and pin==self.members[role] and role not in self.started,'open-scope')
        self.started.add(role)
        with self.capability.open_member(role,pin) as fd:
            yield fd
        need(fd.closed,'unclosed')
        self.closed.add(role)

    def check(self):
        need(self.started==self.closed==set(self.members),'open-count')
        # Independent per-attempt audit, not inferred from this wrapper's requests.
        counts=self.capability.counts()
        need(counts['members']=={k:1 for k in self.members} and
             counts['unlisted']==counts['label_calls']==counts['reservations']==counts['usage_delta']==0,
             'external-counts')


def project(refs,entries,view,opened,support,reference=REF,*,acts=None,world=None):
    fetch=opened.open
    src,anchors,history=q._join(fetch,opened.members,reference,view,support)
    seeds=[]
    packets=[]
    try:
        for k,e in zip(KEYS,entries):
            b=refs[k]
            doc=q._table(fetch,'manifest/'+k,b['manifest_sha'],False)
            rows=q._manifest(doc,e,b,src,reference,view.axis)
            seeds.append(q.old.Seed(int(k),b['checkpoint'],b['payload'],rows))
            stream=q._blocks(fetch,'stream/'+k,b['payload'],rows,e['bytes'])
            packets.append(q.old.Packet(reference['REF_SHA'],e['seed'],b['checkpoint'],e['sha256'],stream))
        scope=q.old.Scope(reference['REF_SHA'],'F0-29',anchors,tuple(seeds))
        result=q.old.project(scope,history,tuple(packets),acts=acts,world=world)
    finally:
        for p in packets:p.rows.close()
    opened.check()
    return result,view


class Attempt:
    def __init__(self,first,ref_bytes,landing_bytes,view,proof,capability,fit):
        self.request=(first,ref_bytes,landing_bytes,view,proof,capability,fit)
        self.opened=None

    def run(self,report):
        need(self.request is not None,'consumed')
        first,a,b,v,proof,cap,fit=self.request
        self.request=None
        load_n2.origin()
        fit_check(fit,REF)
        refs,entries=pair(a,b,PIN,REF)
        members=bind(first,refs,entries,v,proof)
        audit=self.opened=Opens(members,cap)
        def read():
            need(not audit.started,'read-repeat')
            return project(refs,entries,v,audit,proof['support_sha'])
        result=job.workload('NDPNet',read,fit.teacher,report)
        audit.check()
        load_n2.origin()
        return result
