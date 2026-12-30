import ast,hashlib,re
from pathlib import Path
p=Path(__file__).resolve().parent
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def cs(t):return [x for x in ast.walk(t) if isinstance(x,ast.Call)]
def calls(t):return [ast.unparse(x.func) for x in cs(t)]
def names(t):return {x.name for x in t.body if isinstance(x,ast.FunctionDef)}
def named(t,key):return next(x for x in ast.walk(t) if isinstance(x,(ast.ClassDef,ast.FunctionDef)) and x.name==key)
def const(t):return {x.targets[0].id:ast.literal_eval(x.value) for x in t.body if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and isinstance(x.value,ast.Constant)}
def kws(t,key):return {k.arg for k in next(x for x in cs(t) if ast.unparse(x.func)==key).keywords}
lines=(p/'records/inputs').read_text(encoding='utf8').splitlines()
s={}
for line in lines[:38]:
    k,h,f=line.split(' ',2)
    s[int(k)]=Path(f).read_bytes()
    check(k,sha(s[int(k)]),h)
for k in [1,6,9,11,16]:
    txt=s[k+1].decode('utf-8-sig').splitlines()
    check(('paired',k),(txt[1],txt[-1]),('draft sha256 after fill: '+sha(s[k]),'RESULT: PASS'))
for i in (3,4,5,6,7,8,9,10,11,12,13,14,15,16,17):
    check(('dispatch',i),sha(s[i]).encode() in s[1],True)
client=ast.parse(s[37])
join=ast.parse(s[38])
check('attachment',const(join)['ATTACH'],sha(s[37]))
for tree in [client,join]:check('keeper',const(tree)['MANAGER'],sha(s[8]))
for i in (37,38):compile(s[i],'new','exec',dont_inherit=True)
# Parse the real tail in its declared function scope. No synthetic body or service.
tail=const(join)['TAIL']
compile('def child_surface(pid, ppid, seed):\n'+tail,'tail','exec',dont_inherit=True)
check('delayed',tail.count('original(p, parent, member)'),1)
check('client dispatch',calls(client).count('manager.dispatch'),1)
check('render',calls(join).count('module.render'),1)
check('no launch in composition','module.dispatch' in calls(join),False)
check('retained holder',kws(named(ast.parse(s[14]),'_holder'),'dict'),{'admit','acquire','groups'})
check('client',names(named(client,'HolderClient'))-{'__init__','_burn'},{'admit','acquire','groups'})
check('control',names(named(client,'_Control'))-{'__init__'},{'active','reserve','commit'})
check('review',calls(client).count('return_review'),1)
check('retained source',calls(client).count('transfer'),1)
check('no source self-accept',any(x in calls(client) for x in ['accept','first','prepare','commit','boot06']),False)
check('fd release',calls(client).count('self.sock.sendmsg'),1)
check('fd receive',calls(client).count('self.sock.recvmsg'),1)
check('original message',calls(client).count('peer.message'),1)
for attr in ('SO_PEERCRED','SO_PASSCRED','SCM_CREDENTIALS','MSG_CMSG_CLOEXEC','SCM_RIGHTS','SOCK_SEQPACKET'):
    check(attr,attr in {x.attr for x in ast.walk(client) if isinstance(x,ast.Attribute)},True)
check('receipt methods',{n.split('.')[-1] for n in calls(ast.parse(s[23])) if n.startswith('self.proof.')},
      (names(named(client,'Observation'))-{'__init__','__getattr__'})|{'admission','same_pair','key','end'})
check('control stages',set(re.findall(rb"_event\(scope,control,'([a-z]+)'",s[19])+re.findall(rb"allow\('([a-z]+)'",s[19])),
      {b'reserve',b'fit',b'open',b'fetch',b'audit',b'put',b'seal',b'close',b'commit'})
check('original plan',const(ast.parse(s[19]))['N'],2915)
for row in lines:
    if row.startswith('>'):check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
for key,t in [('client',client),('join',join),('audit',ast.parse(Path(__file__).read_bytes()))]:
    seen=sorted(set(calls(t)))
    print(key,seen)
    check(key,[c for c in seen if c.split('.')[-1] in {'bind_socket','connect','listen','unlink','remove','kill','rename','chmod','chown','rmtree','truncate'}],[])
