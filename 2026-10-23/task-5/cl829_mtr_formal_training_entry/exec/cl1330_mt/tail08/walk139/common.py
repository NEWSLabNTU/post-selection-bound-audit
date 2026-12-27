"""Test only. Paths, the counted substitution table and small helpers shared by the walk."""
import hashlib,json,os,re
from pathlib import Path
W=Path(__file__).resolve().parent
TAIL=W.parent
M=TAIL.parent
E=M.parent
REAL_RUNTIME='/var/tmp/thsxw_mtr_womd07_139_20261210/runtime'
PY=REAL_RUNTIME+'/bin/python'
BASH='/bin/bash'
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def posix(p):
    return str(p)
PATHS=(('/var/tmp','vt'),('/home/thsxw','h'),('/mnt/wd/thsxw','wd/thsxw'),('/proc','proc'),('/sys/fs/cgroup','cg'),
       ('/usr/lib/x86_64-linux-gnu','usr/lib/x86_64-linux-gnu'),('/lib/x86_64-linux-gnu','usr/lib2/x86_64-linux-gnu'))
NUMBERS={}
class Sub:
    """Applies one table to program text and writes down every rule that changed something and how often."""
    def __init__(self,root,digests=(),numbers=(),lines=()):
        self.root=str(root).replace('\\','/');self.digests=dict(digests);self.numbers=dict(numbers);self.lines=dict(lines);self.log=[]
    def __call__(self,name,data,shell=False):
        t=data.decode('utf-8');did={}
        base=posix(self.root) if shell else self.root
        for old,new in self.lines.get(name,()):
            assert t.count(old)==1,(name,old,t.count(old));t=t.replace(old,new);did['line: '+old.strip()[:50]]=1
        # Longest first, so that /usr/lib/... is not read as /lib/...
        pattern='|'.join(re.escape(a) for a,_ in sorted(PATHS,key=lambda x:-len(x[0])))
        def path(m):
            did['path '+m[0]]=did.get('path '+m[0],0)+1;return base+'/'+dict(PATHS)[m[0]]
        t=re.sub('(?<![A-Za-z0-9_./}-])(?:'+pattern+')',path,t)
        for old,new in self.digests.items():
            if old in t and old!=new:did['digest '+old[:8]]=t.count(old);t=t.replace(old,new)
        for old,new in self.numbers.items():
            t,k=re.subn(r'(?<![0-9A-Za-z_.])'+re.escape(str(old))+r'(?![0-9A-Za-z_])',str(new),t)
            if k:did['number '+str(old)+'->'+str(new)]=k
        # The card is never asked: the synthetic host answers from its own host.json.
        t,k=re.subn(r"'(?:/usr/bin/)?nvidia-smi'",repr(self.root+'/bin/nvidia-smi'),t)
        if k:did['nvidia-smi']=k
        self.log.append((name,did))
        return t.encode('utf-8')
def foreign(root):
    """Every absolute path in the synthetic host's files that does not lie inside it. Must be empty before anything there starts."""
    top=str(root)+'/';hits=[]
    for p in root.rglob('*'):
        if p.is_symlink() or not p.is_file() or not (p.suffix in ('.py','.sh') or p.parent.name=='bin' and p.name!='python3.10'):continue
        t=p.read_bytes().decode('utf-8','replace')
        for m in re.finditer(r'/(?:home/thsxw|mnt/wd/thsxw|var/tmp)(?![A-Za-z0-9_])',t):
            if not (t.startswith(str(W)+"'",m.start()) or t.startswith(top,m.start()) or t.startswith(str(root)+"'",m.start()) or t.startswith(str(root)+'"',m.start())):
                hits.append((str(p.relative_to(root)),t[max(0,m.start()-30):m.start()+70]))
    return hits
def listing(files):return ''.join(sha(files[n])+'  '+n+'\n' for n in sorted(files)).encode()
def write(p,b,once=True):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb' if once else 'wb') as f:f.write(b)
    return sha(b)
