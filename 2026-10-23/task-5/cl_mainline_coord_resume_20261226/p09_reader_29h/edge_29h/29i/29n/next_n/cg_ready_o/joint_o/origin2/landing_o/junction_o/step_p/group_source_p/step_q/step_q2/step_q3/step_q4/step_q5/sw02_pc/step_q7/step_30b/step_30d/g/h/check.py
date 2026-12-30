import ast,hashlib,re
from pathlib import Path
d=Path(__file__).resolve().parent
def compare(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise AssertionError(label)
def expect(label,fn,ok,*args):
    try: fn(*args)
    except ValueError: seen=False
    else: seen=True
    compare(label,seen,ok)
def sha(data):return hashlib.sha256(data).hexdigest()
rows=(d/'records'/'inputs').read_text(encoding='utf8').splitlines()
data={}
for row in rows[:40]:
    i,label,h,path=row.split(' ',3)
    data[int(i)]=Path(path).read_bytes()
    compare(i,sha(data[int(i)]),h)
for i in (1,7,10,12,14,16):
    lines=data[i+1].decode('utf-8-sig').splitlines()
    compare(i,(lines[1],lines[-1]),('draft sha256 after fill: '+sha(data[i]),'RESULT: PASS'))
src=data[37].decode('utf8')
tree=ast.parse(src)
m={}
exec(compile(tree,'parent30h.py','exec'),m)
f=m['true_exit']
row=dict(pid=51,entry='local',exit=0)
obj=[8,9,10,11,12]
expect('exit',f,True,row,51,'local',0,obj,obj)
expect('exit changed',f,False,row,51,'local',1,obj,obj)
expect('pid changed',f,False,row,52,'local',0,obj,obj)
expect('generation changed',f,False,row,51,'local',0,obj,obj[:4]+[13])
expect('byte equality',m['match'],True,b'AB',b'AB')
expect('byte changed',m['match'],False,b'AB',b'AC')
frame=m['_gate']('fetch',3,51)
expect('frame',m['frame'],True,frame,'fetch',3,51)
expect('ordinal changed',m['frame'],False,frame,'fetch',4,51)
expect('member',m['name'],True,20261006)
expect('member changed',m['name'],False,20261007)
def ordered(start,end,terms):
    text=src[src.index(start):src.index(end,src.index(start)+1)]
    at=0
    for term in terms:
        pos=text.find(term,at)
        compare(term,pos>=at,True)
        at=pos+len(term)
ordered('def put(','def _inaccessible',['os.O_TMPFILE','os.write(','os.fsync(fd)','os.lseek(','os.read(','match(raw,back)','validate(back,raw)','os.fchmod(fd,0)','os.link(','os.close(fd)','os.fsync(d)','os.stat('])
ordered('def supervise06(','def child_entry(',["mark('slot'",'member.begin(','_pin(left','mark(\'consumed\'','write(entry.encode','allow(\'fetch\'','allow(\'audit\'','mark(\'access\'','put(d,raw','mark(\'immutable-first\'','push(write,back)','member.join()','rc=member.exitcode','recheck()','s._verify_receipts','peer.run.match_bytes','peer.run.archive(','control.commit','peer.finish','recheck()'])
ordered('def worker06(','def true_exit(',['_pin(sock','_inaccessible(p)','write(wire','snap=_receive','joint.launch.prepare','joint.launch.run_one','cur.abort()'])
compare('only seed passed to Member','target=boot,args=(SEED,)' in src,True)
for i,name in [(37,'delta'),(0,'check')]:
    unit=tree if i else ast.parse(Path(__file__).read_bytes())
    calls=sorted({ast.unparse(n.func) for n in ast.walk(unit) if isinstance(n,ast.Call)})
    print(name,'calls',calls)
    compare(name,[n for n in calls if n.split('.')[-1] in ('unlink','rmtree','rename','remove','kill','chown','chmod','truncate','replace')],[])
compare('new fd mode only',[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='os.fchmod'],['os.fchmod(fd, 0)'])
for row in rows:
    if row.startswith('>'):
        compare(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
print('Pure decisions and source order only. No deployment or worker execution.')
