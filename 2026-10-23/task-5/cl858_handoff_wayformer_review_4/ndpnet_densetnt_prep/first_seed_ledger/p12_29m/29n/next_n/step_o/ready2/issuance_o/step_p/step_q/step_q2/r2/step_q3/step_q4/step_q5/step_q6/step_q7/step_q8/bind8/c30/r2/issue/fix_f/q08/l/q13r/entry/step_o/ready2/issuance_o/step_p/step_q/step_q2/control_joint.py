"""Private preparation only. No live authority, request credentials or deployment.
Caller authenticates software and trust pins separately. Never log returned bytes."""
import json,re,stat,os
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
Q=HERE.parent
CLIENT='288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319'
PARENT='6f72748e9d29755ca7ebfe0a93e1e8e5cd811feab792c7a65ac0ea7eccc23027'
D=Q.parents[3]/'preflight'
BASE='8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6'
ASM='abe1b2ca415994c033f921cb11fdf0eb6ea27dfa87d805e0cb79520155008b00'
SOFT='46e3dc39768fdf8533fb582575bf1eef65b525c9b051417dcc36b378b1151c22'

def need(x,k):
    if not x:raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def checked(p,pin):
    data=p.read_bytes()
    need(h(data)==pin,'code')
    return data
def load(p,pin):
    env={'__file__':str(p),'__name__':p.stem}
    exec(compile(checked(p,pin),str(p),'exec'),env)
    return env
def projection(g):
    """Protected parent after the original J.members and full control review."""
    keys=('epoch','request_sha','purpose','confirmed_row','valid_from_ns','valid_until_ns',
          'admitted_ns','reference','reference_sha','landing','landing_sha')
    slim={k:g[k] for k in keys}
    slim['files']={r:{'sha256':f['sha256']} for r,f in g['files'].items()}
    slim['proofs']={}
    for r,p in g['proofs'].items():
        v={k:p[k] for k in ('epoch','sha256','isolated_no_label')}
        v['embedded']={n:{k:e[k] for k in ('sha256','isolated_no_label')}
                       for n,e in p['embedded'].items()}
        slim['proofs'][r]=v
    return json.dumps(slim,sort_keys=True,allow_nan=False,separators=(',',':')).encode()

def scope(J,g,witness,terms,epoch,last_check_ns,grant_bytes):
    J.members(g,witness,terms,epoch,last_check_ns)
    need(projection(g)==grant_bytes,'parent-view')
    return True

class Bound:
    """Pass this instance as C in K.compose, P.reviewer and K.install_once."""
    def __init__(self,raw,client_pin,parent_bytes):
        need(client_pin==CLIENT and h(parent_bytes)==PARENT,'parent-client')
        need(type(raw) is bytes and raw and h(raw)==client_pin,'client-pin')
        compile(raw,'client_q.py','exec')
        self.client=(raw,client_pin)
    def render(self,grant_path,approved_grant_sha,epoch):
        need(type(epoch) is str and epoch and type(grant_path) is str and
             grant_path.startswith('/') and '..' not in grant_path.split('/')
             and re.fullmatch('[a-f0-9]{64}',approved_grant_sha),'binding')
        b=checked(HERE/'issuer_joint.py',BASE)
        need(h(self.client[0])==self.client[1]==CLIENT,'client-pin')
        trust=(grant_path,approved_grant_sha,epoch)
        out=b+('CLIENT='+repr(self.client)+'\nTRUST='+repr(trust)+'\n').encode('utf8')
        compile(out,'issuer_n.py','exec')
        return out
    def assemble_private(self,approved_issuer_sha,grant_path,grant_sha,epoch):
        issuer=self.render(grant_path,grant_sha,epoch)
        a=load(Q/'assemble.py',ASM)
        return a['build'](issuer,approved_issuer_sha)
    D=D
    SOFT=SOFT
    load=staticmethod(load)
    def complete_tree(self,*a):
        return complete_tree(*a)
    def overlay(self,*a):
        return overlay(*a)

def overlay(assembled,original_pair,independent,bill):
    software=load(D/'software.py',SOFT)
    _,private=software['split'](bill)
    need(set(assembled)=={'keeper_n.py','issuer_n.py','entry_n.py'}
         and set(original_pair)=={'reference_n.py','landing_pin.py'}
         and set(independent)==set(private),'private-list')
    all5=dict(assembled,**original_pair)
    result={}
    for key in private:
        raw=all5[Path(key).name]
        need(h(raw)==independent[key],'private-pin')
        result['t5/'+key]=raw
    return result
def complete_tree(assembled,original_pair,independent,bill):
    """Only with a future independent private order. No command-line entry."""
    files=overlay(assembled,original_pair,independent,bill)
    sw=load(D/'software.py',SOFT)
    soft,_=sw['split'](bill)
    root=sw['HOME']/sw['NEW']
    need(os.name=='posix' and os.getuid()==os.geteuid()!=0,'owner')
    sw['confirm'](root,True)
    for name,pin in soft.items():
        p=root/'t5'/name
        sw['confirm'](p,False)
        checked(p,pin)
    for key in files:
        p=root/key
        while p.parent!=root:
            p=p.parent
            sw['confirm'](p,True)
        need(not os.path.lexists(root/key),'occupied')
    for key,raw in files.items():
        p=root/key
        with os.fdopen(os.open(p,os.O_EXCL|os.O_CREAT|os.O_WRONLY|os.O_NOFOLLOW,0o600),'wb') as f:
            need(f.write(raw)==len(raw),'write')
        sw['confirm'](p,False)
        need(p.read_bytes()==raw,'readback')
    return len(files)

def reconcile(parts,expected,local,global_index):
    """Private C3895 exact attempt. Request on Windows is newline-translated text."""
    keys=('cell','purpose','attempt','domain','sequence')
    need(tuple(local[k] for k in keys)==tuple(global_index[k] for k in keys)
         and local['cell']=='NDPNet' and all(local[k] for k in keys)
         and type(local['sequence']) is int and local['sequence']>0,'index')
    need(set(parts)=={'request.txt','stdout.txt','stderr.txt','meta.json','index.jsonl'},'streams')
    meta=json.loads(parts['meta.json'])
    matching=[json.loads(v) for v in parts['index.jsonl'].splitlines() if v.strip()]
    need([v for v in matching if v['n']==local['sequence']]==[meta] and
         meta['n']==local['sequence'] and meta['host']==expected['host'] and meta['start'] and meta['end'],'metadata')
    raw=expected['request']
    need(parts['request.txt']==raw.replace(b'\n',b'\r\n') and meta['request_sha256']==h(raw)
         and meta['stdout_sha256']==h(parts['stdout.txt']) and meta['stderr_sha256']==h(parts['stderr.txt'])
         and type(meta['rc']) is int and meta['rc']==expected['rc'],'streams')
    return True
