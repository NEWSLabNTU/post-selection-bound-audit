"""Original restricted sources. Called only inside an admitted, pinned interpreter."""
from pathlib import Path
from types import SimpleNamespace as NS
import json,os,stat,struct,sys,types,importlib
from .receipts import SEEDS,APP,RUN,MH,F_PIN,need,sha,wire,digest
from .cursor import registry,STAGE,EXCLUDED,WF9_START,RELEASE
from .native_link import RECEIPT
from . import custody as ct
HOME=Path('/home/thsxw')
ROOT=HOME/'WF-MAIN-CL1313-a01'
F9=HOME/'WF9-CL1314-a01'
META=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
REL=HOME/'cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
ANN='/mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord'
PROTO=HOME/'cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py'
PROTO_SHA='fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843'
TRANSFER='eda757a31d2501e7a98d7293603bd4e11374cbd85f4686a163792cfee88c35a9'
OWNER='5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b'

def read(p,h,private=False):
    need(p.is_absolute() and p.resolve(strict=True)==p and digest(h))
    a=p.lstat()
    need(stat.S_ISREG(a.st_mode))
    if private:need(a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o600 and a.st_nlink==1)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        b=f.read()
        sig=lambda x:(x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns,x.st_ctime_ns)
        need(sig(a)==sig(os.fstat(f.fileno()))==sig(p.lstat()))
    need(sha(b)==h)
    return b

def admin(plan,n,h):
    need(plan['code']['admin/'+n]==h)
    return read(Path(plan['code_root'])/'admin'/n,h,True)

def metadata():
    return (read(META/'stage0/windows.jsonl',STAGE),read(META/'EXCLUDED_INPUT_WINDOWS.jsonl',EXCLUDED),
            read(REL,RELEASE),read(F9/'start.json',WF9_START,True))

def projection(plan):
    stage,excluded,release,start=metadata()
    records=registry(stage,excluded,release,start)
    identity=[dict(sid=v.sid,source_sdc=v.ego,superset_index=v.i,anchor=20) for v in records]
    receipt=admin(plan,'RECEIPT_WF9_9654.json',RECEIPT)
    c=json.loads(receipt)['complete']
    need(c['start']==sha(start))
    end=read(F9/'end.json',c['end'],True)
    index=read(F9/'exceptions.json',c['evidence'],True)
    pins=json.loads(index)['rows']
    need(len(pins)==9)
    rows=[read(F9/('verified_%02d.json'%i),h,True) for i,h in enumerate(pins)]
    return dict(stage_bytes=stage,excluded_bytes=excluded,source_identity=identity,
                wf9=dict(receipt=receipt,start=start,end=end,index=index,verified=rows))

def annotations(release,ids):
    need(sha(release)==RELEASE)
    ann=json.loads(release)['annotations']
    need(ann['path']==ANN and Path(ann['proto_dir'])==PROTO.parent)
    counts=ann['track_id_counts']
    need(len(counts)==5867 and set(ids)<=set(counts))
    name='causal_labels_pb2'
    need(name not in sys.modules)
    proto=types.ModuleType(name)
    proto.__file__=str(PROTO)
    sys.modules[name]=proto
    exec(compile(read(PROTO,PROTO_SHA),str(PROTO),'exec'),vars(proto))
    data=read(Path(ANN),ann['sha256'])
    def once():
        i=0
        while i<len(data):
            need(i+12<=len(data))
            n,=struct.unpack_from('<Q',data,i)
            i+=12
            need(i+n+4<=len(data))
            rec=proto.CausalLabels()
            rec.ParseFromString(data[i:i+n])
            i+=n+4
            yield rec
        need(i==len(data))
    return once(),counts

def pair(plan,pin,owner):
    need(pin==TRANSFER and owner==OWNER)
    z=json.loads(admin(plan,'custody.json',pin))
    need(z['downstream_release'] is False and digest(z['channel']))
    out={}
    for role in ('export','receive'):
        raw=z['records'][role]
        t,p,o=(raw[k] for k in ('transport','process','shell'))
        b=raw['receipt']
        reg=raw['reserved']
        need(p['raw']==0 and p['rc']==o['rc']==t['rc']==z['ssh_exits'][role]['rc']==0)
        need(p['waiter']==t['pid'] and t['parent']==o['pid'] and reg['channel']==z['channel'])
        claim=b['claim'].encode()
        done=b['done'].encode()
        v=json.loads(claim)
        scope=ct.wire(v['scope'])
        need(sha(scope)==reg['scope'] and v['ticket']['transaction']==sha(ct.wire(reg)))
        need(v['ticket']['evidence']==reg['evidence'] and reg['evidence']['owner_transfer']==owner)
        out[role]=dict(scope=scope,claim=claim,done=done,pid=p['pid'],exit_observed=True,
            process_rc=p['rc'],shell_rc=o['rc'],transport_rc=t['rc'],complete=True,
            owner_transfer=owner,channel=z['channel'],done_sha256=sha(done))
    return out

def sources(plan):
    app=Path(APP)
    files=read(app/'FILES.json',MH)
    manifest=json.loads(files)
    need(manifest['F.json']==F_PIN)
    f=read(app/'F.json',F_PIN)
    for rel,h in manifest.items():
        need((app/rel).is_relative_to(app) and '..' not in Path(rel).parts)
        if rel.endswith('.py'):read(app/rel,h)
    pins=plan['o_pins']
    names={'grant','intent','complete'}|{'%02d_%s'%(i,k) for i in range(6)
           for k in ('start','pid','claim','commit','raw','exit')}
    need(set(pins)==names)
    receipts={k:read(HOME/(RUN+'.grant.json') if k=='grant' else HOME/RUN/(k+'.json'),pins[k],True) for k in names}
    need(not any(n.split('.')[0] in ('wayformer','wfledger') for n in sys.modules))
    sys.path.insert(0,APP)
    from . import native_exception
    u=NS(exceptions=native_exception)
    for key,name in dict(H='wfledger.history',A='wfledger.adapter',L='wfledger.ledger',
           arc='wayformer.archive',src='wayformer.sources',order='wayformer.order',
           binding='wayformer.binding',spec='wayformer.order_origin',facts='wayformer.facts').items():
        setattr(u,key,importlib.import_module(name))
    guard=types.ModuleType('_wf_o_sequence')
    guard.__file__=str(app/'run.py')
    exec(compile(read(app/'run.py',manifest['run.py']),guard.__file__,'exec'),vars(guard))
    u.guard=guard
    return u,receipts,f,files
