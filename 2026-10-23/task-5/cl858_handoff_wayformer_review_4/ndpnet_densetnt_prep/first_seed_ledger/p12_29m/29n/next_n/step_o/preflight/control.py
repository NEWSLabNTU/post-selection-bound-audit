"""Private preparation only. No live authority, request credentials or deployment.
Caller authenticates software and trust pins separately. Never log returned bytes."""
import json,re,stat,os
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
BASE='4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23'
ASM='3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346'
SOFT='cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82'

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
def render(grant_path,approved_grant_sha,epoch):
    need(type(epoch) is str and epoch and type(grant_path) is str and
         grant_path.startswith('/') and '..' not in grant_path.split('/')
         and re.fullmatch('[a-f0-9]{64}',approved_grant_sha),'binding')
    b=checked(D/'issuer_candidate.py',BASE)
    return b+('TRUST='+repr((grant_path,approved_grant_sha,epoch))+'\n').encode('utf8')
def assemble_private(approved_issuer_sha,grant_path,grant_sha,epoch):
    # Only original cited ordinary software is examined here. No grant file read.
    issuer=render(grant_path,grant_sha,epoch)
    a=load(D.parent/'assemble.py',ASM)
    return a['build'](issuer,approved_issuer_sha)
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
