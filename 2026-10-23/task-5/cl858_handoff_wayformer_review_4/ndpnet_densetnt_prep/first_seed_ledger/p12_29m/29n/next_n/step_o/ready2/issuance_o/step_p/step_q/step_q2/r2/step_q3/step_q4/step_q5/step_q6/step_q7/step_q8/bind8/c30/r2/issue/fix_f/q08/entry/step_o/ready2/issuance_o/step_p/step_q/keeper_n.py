"""P12 only. The released controller owns admission, immutable handles, observer
and sink. Only assemble.py may bind the reviewed software and citation locks."""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
import io,json,sys
from threading import Lock

_BIND=None
_once=Lock()
KEYS=('20261006','20261007','20261008')
TABLES={'native':'roster','cache':'cache_sha','features':'features_sha'}
ORDER=('AB','none','A','B')
REQUEST='3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494'

def need(t,k):
    if not t:raise ValueError(k)

def digest(raw):
    need(type(raw) is bytes,'bytes')
    return sha256(raw).hexdigest()

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicates')
    return d

def parse(raw):
    return json.loads(raw.decode('utf8'),object_pairs_hook=unique)

def check_manifest(raw,k,entry,ref,cp,locks):
    need(len(raw)==entry['manifest_bytes'],'length')
    m=parse(raw)
    need(m['model']=='ndpnet' and type(m['seed']) is int and m['seed']==int(k)
         and m['status']=='PASS' and m['rows']==ref['rows'] and m['row_bytes']==2933
         and m['verified_windows']==ref['windows']
         and all(m[x]==entry[x] for x in ('file','bytes','sha256')),'envelope')
    f=m['source']
    need(m['scripts']==locks['scripts'] and f['seed']==k and f['checkpoint_sha256']==cp
         and int(f['rows'])==ref['rows'],'source')
    state=[int(f['size']),f['sha256'],f['receipt_sha256']]
    need(m['source_before']==state==m['source_after'],'state')
    for name in ('receipt','readback'):
        blob=m['origin_'+name+'_utf8'].encode('utf8')
        need(digest(blob)==locks[k][name]==f[name+'_sha256'],name+'-bytes')
        x=parse(blob)
        need(x['model']=='ndpnet' and type(x['seed']) is int and x['seed']==int(k)
             and x['checkpoint_sha256']==cp and x['predictions']==ref['rows']
             and x['sqlite_bytes']==state[0],name+'-identity')
        if name=='receipt':
            need(x['rehearsal'] is False and x['prediction_sha256']==state[1],'receipt-state')
        else:
            need(x['result']=='PASS' and x['sample'] is False and x['windows']==ref['windows']
                 and x['sqlite_sha256']==state[1] and x['index_sha256']==f['index_sha256'],'readback-state')

class Custody:
    def __init__(self,cap,o,locks):
        self.cap=cap
        self.epoch=cap.epoch
        need(type(self.epoch) is str and self.epoch and cap.request_sha==REQUEST,'scope')
        self.active=True
        self.failed=False
        self.saved=False
        self.started=set()
        self.closed=set()
        self.locks=locks
        self.ref=o.REF
        self.reference_bytes=cap.reference_bytes
        self.landing_bytes=cap.landing_bytes
        need(digest(self.reference_bytes)==o.REF['REF_SHA'],'reference-pin')
        need(digest(self.landing_bytes)==locks['landing']==o.PIN,'landing-pin')
        refs,entries=o.pair(self.reference_bytes,self.landing_bytes,o.PIN,o.REF)
        self.entries=dict(zip(KEYS,entries))
        self.pins={role:o.REF['INPUTS'][key] for role,key in TABLES.items()}
        nested={}
        for k in KEYS:
            role='manifest/'+k
            need(refs[k]['manifest_sha']==locks[k]['manifest'],'manifest-pin')
            self.pins[role]=locks[k]['manifest']
            self.pins['stream/'+k]=refs[k]['payload']
            # The source row is covered by the whole manifest and the independent
            # FACTS table pin. This does not claim a separate row digest.
            nested[role]={'source':locks['scripts']['FACTS.tsv'],
                          'receipt':locks[k]['receipt'],'readback':locks[k]['readback']}
        need(len(self.pins)==9 and set(cap.proofs)==set(self.pins),'roles')
        self.members={}
        for role,h in self.pins.items():
            a=cap.proofs[role]
            need(a['epoch']==self.epoch and a['sha256']==h and a['isolated_no_label'] is True,'proof')
            pieces=nested.get(role,{})
            need(set(a['embedded'])==set(pieces),'embedded-list')
            for name,pin in pieces.items():
                e=a['embedded'][name]
                need(e['sha256']==pin and e['isolated_no_label'] is True,'embedded-proof')
            self.members[role]={'sha256':a['sha256'],'isolated_no_label':a['isolated_no_label']}
        self.audit()

    def audit(self,last=False):
        need(self.active and not self.failed,'inactive')
        obs=self.cap.snapshot(last=last)
        need(obs['epoch']==self.epoch and obs['current'] is True and obs['includes_children'] is True,'generation')
        for key,roles in (('members',self.started),('closed',self.closed)):
            m=obs[key]
            need(set(m)==roles and all(type(v) is int and v==1 for v in m.values()),key)
        for key in ('unlisted','label_calls','reservations','usage_delta'):
            need(type(obs[key]) is int and obs[key]==0,key)
        return obs

    @contextmanager
    def open_member(self,role,pin):
        try:
            self.audit()
            need(not self.saved and role in self.pins and self.pins[role]==pin
                 and role not in self.started,'take')
            self.started.add(role)
            with self.cap.open_readonly(role,pin) as fd:
                need(fd.readable() and fd.seekable() and not fd.writable() and fd.tell()==0,'mode')
                if role.startswith('stream/'):
                    # owner_bridge.Intake hashes and rewinds this same descriptor.
                    yield fd
                else:
                    raw=fd.read()
                    need(digest(raw)==pin,'content')
                    if role.startswith('manifest/'):
                        k=role.split('/')[1]
                        check_manifest(raw,k,self.entries[k],self.ref,self.ref['CP'][KEYS.index(k)],self.locks)
                    with io.BufferedReader(io.BytesIO(raw)) as view:
                        yield view
            need(fd.closed,'unclosed')
            self.closed.add(role)
            self.audit()
        except BaseException:
            self.failed=True
            self.cap.fail(role,'take')
            raise

    def counts(self,last=False):
        if last:need(self.saved,'no-retention')
        need(self.closed==self.started==set(self.pins),'incomplete')
        return self.audit(last=last)

    def retain_in_domain(self,result):
        self.counts()
        need(not self.saved and tuple(result)==ORDER,'retention')
        self.saved=True
        self.cap.retain_in_domain(result)
        self.audit()

def authority(pin):
    p=Path(__file__).resolve().with_name('issuer_n.py')
    need(p.resolve()==p,'issuer-origin')
    raw=p.read_bytes()
    need(digest(raw)==pin,'issuer-pin')
    scope={'__name__':'issuer_n','__file__':str(p)}
    exec(compile(raw,str(p),'exec'),scope)
    return scope['lease']

@contextmanager
def acquire():
    need(_once.acquire(False),'spent')
    need(_BIND is not None,'unissued')
    need(sys.flags.isolated and sys.dont_write_bytecode
         and sys.argv[1:]==['--p12-meter-worker','NDPNet'],'worker')
    issuer,locks=_BIND
    o=sys.modules['owner_n2']
    o.load_n2.origin()
    ok=False
    with authority(issuer)(REQUEST) as cap:
        c=Custody(cap,o,locks)
        try:
            yield c
            c.counts(last=True)
            need(c.saved,'no-retention')
            ok=True
        finally:
            c.active=False
    need(ok,'aborted')
