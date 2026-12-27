"""PC assembly of software files. No stage permits, deployment, model or data access."""
import csv,io,hashlib,json,sys,types,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
T=P.parents[3]
O=T/'cl_mainline_operations_20261222'
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
S=W/'cl1330/split/pc22/sources/site241'
F=S/'first22_r3'
Z=S/'parent241_pc02'
def need(x):
    if not x:raise ValueError('hold')
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def H(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def load(p,h):
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(exact(p,h),str(p),'exec'),vars(m))
    return m
host=load(D/'put241.py','fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c')
peer=load(P/'peer13.py','909bf26f799ebac4ec927f08f27dfca53de2507f9b5fd39ee7346cd798ef8f31')
def files():
    paths={'parent241.py':Z/'r2/parent241.py','first_service241.py':S/'admin241_pc01/first_service241.py',
           'trust241.py':F/'trust241.py','COLD.tsv':F/'COLD.tsv','RECIPE.json':F/'RECIPE.json',
           'authority/models.review.json':W/'supplement9/models.review.json','s05_241.py':Z/'s05_pc01/s05_241.py'}
    table={k:exact(p,host.OUTER[k]) for k,p in paths.items()}
    z=exact(F/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa')
    with zipfile.ZipFile(io.BytesIO(z)) as f:
        for info in f.infolist():
            need(info.filename not in table and not info.is_dir())
            table[info.filename]=f.read(info)
    need(len(table)==71)
    return table
def check():
    pair,admin=peer.build()
    need(pair==json.loads(exact(P/'PAIR_UNBOUND.json','c9586c8161a0a11ad7c3009444cf02c02fff6f76b3acb2874aad41d38967a4d7')))
    need(admin==json.loads(exact(P/'ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10')))
    exact(O/'WF7B_PREINPUT_RECEIPT_20261222_r2.md','692c186c9da78cc1e76e255ae3673f9ba2d349c50f29770ba6e3024e22d93a48')
    raw=exact(P/'issue_WF7B241_OWN33_A01/accepted.json',host.ACCEPTED)
    exact(T/'cl471_wayformer_training/remote/ssh142_log/3263_10.2.15.142/stdout.txt','a2371c6536def745cf2267deb98cfa298a273f8803a6f37a56b77bcb7e1c7833')
    cfg=pair['241']
    need(cfg['root']==host.ROOT.as_posix() and cfg['python']==host.PY and cfg['writer_static']['unitraj_root']==host.U.as_posix())
    need(pair['142']['root']=='/tmp3/thsxw_wf/wf1206')
    # Frozen proposed bytes for the later build order. BOUND identifies exact configuration
    # and reviewed files only. Neither host receives this inventory in the software step.
    cfg['state']=pair['142']['state']='BOUND'
    cfg['accepted_storage_contract']='owner-approved-s05-accounting'
    cfg['writer_static']['limit_bytes']=137438953472
    return raw,pack(pair)+b'\n'
def assemble():
    raw,proposal=check()
    table=files()
    stream=io.BytesIO()
    with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_STORED) as z:
        for name,b in sorted(table.items()):
            zi=zipfile.ZipInfo(name)
            zi.create_system=3
            zi.external_attr=0o100600<<16
            z.writestr(zi,b)
    payload=stream.getvalue()
    rx,h=host.unpack(payload)
    need(rx==table and 'inventory.json' not in rx and not any(x.startswith('authority/') and x!='authority/models.review.json' for x in rx))
    for n,b in rx.items():
        if n.endswith('.py'):compile(b,n,'exec')
    return payload,pack(h),raw,proposal
def retain(p,b):
    with p.open('xb') as f:need(f.write(b)==len(b))
    need(p.read_bytes()==b)
    print(p.name,len(b),H(b))
if __name__=='__main__':
    payload,manifest,accepted,proposal=assemble()
    retain(D/'INSTALL71.zip',payload)
    retain(D/'INSTALL71.json',manifest)
    retain(D/'FUTURE_INVENTORY.proposal.json',proposal)
    print('71/71 offline, no issue, no network, no stage ticket')
