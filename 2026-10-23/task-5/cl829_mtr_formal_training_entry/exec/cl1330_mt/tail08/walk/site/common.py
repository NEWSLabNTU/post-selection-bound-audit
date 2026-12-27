"""Test only. Paths, the counted substitution table and small helpers shared by the walk."""
import hashlib,json,os,re
from pathlib import Path
W=Path(__file__).resolve().parent
TAIL=W.parent
M=TAIL.parent
E=M.parent
PY=os.environ.get('WALK_PY') or 'C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
BASH='C:/Program Files/Git/bin/bash.exe'
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def posix(p):
    p=str(p).replace('\\','/');return '/'+p[0].lower()+p[2:]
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
        self.log.append((name,did))
        return t.encode('utf-8')
def listing(files):return ''.join(sha(files[n])+'  '+n+'\n' for n in sorted(files)).encode()
def write(p,b,once=True):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb' if once else 'wb') as f:f.write(b)
    return sha(b)
