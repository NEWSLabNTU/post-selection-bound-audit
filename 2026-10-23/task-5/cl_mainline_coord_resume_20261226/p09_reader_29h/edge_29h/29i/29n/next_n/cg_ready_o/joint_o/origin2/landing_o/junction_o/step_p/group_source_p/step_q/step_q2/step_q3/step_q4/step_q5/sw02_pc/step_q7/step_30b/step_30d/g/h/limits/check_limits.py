"""Pure assembly checks, no confinement call, live activation, IPC, process or fixture."""
from pathlib import Path
import ast,hashlib,inspect,types,difflib,re
here=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def check(k,seen,want):
    print(k,'observed',seen,'expected',want,flush=True)
    if seen!=want:raise AssertionError(k)
def case(k,expect,fn,*args):
    try:fn(*args)
    except RuntimeError:ok=False
    else:ok=True
    check(k,ok,expect)
rows=(here/'records/inputs').read_text(encoding='utf8').splitlines()
d={}
for row in rows[:35]:
    n,_,pin,path=row.split(' ',3)
    n=int(n)
    d[n]=Path(path).read_bytes()
    check(n,sha(d[n]),pin)
for i in (1,7,10,12,14,16,20):
    lines=d[i+1].decode('utf-8-sig').splitlines()
    check(i,[lines[1],lines[-1]],['draft sha256 after fill: '+sha(d[i]),'RESULT: PASS'])
def module(i):
    u=types.ModuleType('pc_check_'+str(i))
    exec(compile(d[i],str(i),'exec',dont_inherit=True),vars(u))
    return u
lim=module(35)
host=module(34)
parent=module(33)
route=module(24)
for k,o,w in [('host',lim.HOST,sha(d[34])),('guard',lim.PARENT,sha(d[33])),('route',lim.ROUTE,sha(d[24])),
              ('host guard',host.SUPERVISOR,lim.PARENT),('host route',host.ROUTE,lim.ROUTE)]:
    check(k,o,w)
for a,b in [(18,33),(23,34)]:
    print('diff',a,b,*difflib.unified_diff(d[a].decode().splitlines(),d[b].decode().splitlines()),sep='\n')
check('only pin changed',d[23].replace(sha(d[18]).encode(),sha(d[33]).encode())==d[34],True)
check('parent only guard changed',d[18].replace(b'    need(not os.access(path,os.X_OK,effective_ids=True))',
    b'    # Landlock checks opens, not DAC search. Require the same installed role policy.\n    from cl812_limits30h import require_guard\n    require_guard(path)')==d[33],True)
for f,keyset in [(host.run06,'main_name role route_bytes parent_bytes image live supply'),
                 (route.source06,'image live batch custody witness lease'),
                 (route.holder06,'image live control lease'),
                 (parent.child_entry,'seed host peer child_fields plan parent_ids lifetime fields'),
                 (parent.parent_entry,'host peer plan fields')]:
    check(f.__name__,list(inspect.signature(f).parameters),keyset.split())
case('host exact',True,lim.pin,d[34],lim.HOST)
case('changed host',False,lim.pin,d[34]+b' ',lim.HOST)
roots=tuple(('/test/kept/'+x,1,i+1) for i,x in enumerate(('admin','private','watch','archive')))
r=(('/test/code',1,10),)
w=(('/test/own',1,11),)
for role in ('child','source','holder'):
    check(role,lim._policy(role,roots,r,w),((r[0],12),(w[0],16654)))
for key,v in [('parent path',('/test',1,10)),('child path',('/test/kept/admin/d',1,10)),
              ('other inode alias',('/test/code',1,2)),('proc',('/proc/self',1,10))]:
    case(key,False,lim._policy,'child',roots,(v,),w)
case('unexpected role',False,lim._policy,'operator',roots,r,w)
case('parent no rules',True,lim._policy,'parent',roots,(),())
case('parent borrowed spool',False,lim._policy,'parent',roots,(),w)
def evaluate(arch,n):
    pc=0
    code=lim._filter()
    while pc<len(code):
        op,t,f,k=code[pc]
        pc+=1
        if op==32:acc={0:n,4:arch}[k]
        elif op==21:pc+=t if acc==k else f
        elif op==53:pc+=t if acc>=k else f
        elif op==6:return k
        else:raise ValueError(op)
    raise AssertionError('missing action')
for n in (0,1,3,257):
    check(n,evaluate(0xc000003e,n),0x7fff0000)
for n in (90,91,268,452,101,310,311,438,425,59,0x40000000):
    check(n,evaluate(0xc000003e,n),0x00050001)
check('other ABI',evaluate(3,0),0x00050001)
src=d[35].decode().split('def run06(',1)[1]
check('restrict before supply',src.index('_enter(')<src.index('route=_load(')<src.index('app.run06('),True)
for row in rows:
    if row.startswith('>'):
        check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
for n,src in [(0,Path(__file__).read_bytes())]+[(i,d[i]) for i in (33,34,35)]:
    names=sorted({ast.unparse(x.func) for x in ast.walk(ast.parse(src)) if isinstance(x,ast.Call)})
    print(n,'direct calls',names)
    check(n,[x for x in names if x.split('.')[-1] in ('unlink','rmtree','rename','remove','kill','chown','chmod','truncate','setuid','setgid')],[])
print('Static and pure functions only, no Linux execution.')
