"""Private caller only. No ssh invocation. Reconcile the original wrapper's full record."""
import json,hashlib,zipfile,io,datetime
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'preflight'
W='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
R='994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374'
Z='5c7f00be25149fde47ace85ac0267ed803e605296e7f3a5bc6718f1684d8e36f'
HOST='10.4.42.241'
BIND=('NDPNet','install55','ND29O-SW01','ND29O-local',1,R,W,HOST,180)
def need(x,k):
    if not x:raise ValueError(k)
def h(b):return hashlib.sha256(b).hexdigest()
def local(raw,wrapper,index):
    need(len(raw)==255497 and h(raw)==R,'request')
    need(h(wrapper)==W,'wrapper')
    need(tuple(index)==BIND,'binding')
def expect():
    blob=(P/'software.zip').read_bytes()
    need(h(blob)==Z,'archive')
    dirs={''}
    rows=[]
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        for n in sorted(z.namelist()):
            data=z.read(n)
            rows.append([n,len(data),h(data)])
            parts=n.split('/')
            dirs.update('/'.join(parts[:i]) for i in range(1,len(parts)))
    return dict(state='SOFTWARE_READ_BACK',files=55,dirs=len(dirs),
                bytes=sum(x[1] for x in rows),tree=h(json.dumps(rows,separators=(',',':')).encode('ascii')),archive=Z)
def unique(pairs):
    obj=dict(pairs)
    need(len(obj)==len(pairs),'duplicate')
    return obj
def parse(raw):return json.loads(raw,object_pairs_hook=unique)
def post(parts,raw,wrapper,index,exitcode):
    local(raw,wrapper,index)
    need(type(exitcode) is int and exitcode==0,'wrapper-exit')
    need(set(parts)=={'index.jsonl','request.txt','stdout.txt','stderr.txt','meta.json'},'streams')
    m=parse(parts['meta.json'])
    need([parse(x) for x in parts['index.jsonl'].splitlines()]==[m] and m['host']==HOST and
         type(m['n']) is int and m['n']==1,'index')
    need(parts['request.txt']==raw.replace(b'\n',b'\r\n') and m['request_sha256']==R,'wire')
    need(m['stdout_sha256']==h(parts['stdout.txt']) and m['stderr_sha256']==h(parts['stderr.txt']),'streams')
    start,end=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
    need(start.tzinfo and end.tzinfo and end>=start,'time')
    need(type(m['rc']) is int and m['rc']==0,'remote-exit')
    need(parts['stderr.txt']==b'','stderr')
    report=parse(parts['stdout.txt'])
    exp=expect()
    need(set(report)==set(exp)|{'start_ns','end_ns','capacity','origin'} and
         all(type(report[k]) is type(v) and report[k]==v for k,v in exp.items()),'report')
    a,b,c=report['capacity']
    dev,ino=report['origin']
    need(all(type(x) is int for x in (a,b,c,dev,ino,report['start_ns'],report['end_ns'])) and
         report['end_ns']>=report['start_ns']>0 and dev>=0 and ino>0 and
         a>=c>=exp['bytes'] and b>=exp['dirs']+55,'resources')
    return True

def sealed(root):
    """Only post-send, within hold.ps1, first attempt. Never inspect a prior instance."""
    path=root/('0001_'+HOST)
    need(set(root.iterdir())=={root/'index.jsonl',path} and path.resolve()==path,'layout')
    names={'request.txt','stdout.txt','stderr.txt','meta.json'}
    need(set(path.iterdir())=={path/n for n in names},'outputs')
    out={}
    for p in [root/'index.jsonl']+[path/n for n in names]:
        need(p.resolve()==p and p.is_file() and p.stat().st_nlink==1,'identity')
        out[p.name]=p.read_bytes()
    return out
