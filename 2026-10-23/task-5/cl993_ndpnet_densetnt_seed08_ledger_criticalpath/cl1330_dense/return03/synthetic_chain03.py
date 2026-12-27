"""Synthetic in-memory handoff. No live worker, SSH, raw event log, registration or actual filesystem writes."""
import ast,base64,builtins,contextlib,hashlib,io,json,os,re,runpy,shlex,stat,sys
from pathlib import Path,PurePosixPath
from types import SimpleNamespace as NS
from unittest.mock import patch
D=Path(__file__).resolve().parent
test=NS(**runpy.run_path(str(D/'synthetic03.py')))
c,p,need=test.c,test.p,test.need
raw_grid=c.exact(c.GRID)
test.fixture.__globals__.update(old=test.originals(),plan=p.order(raw_grid))
files,terminal=test.fixture()
ret=dict(stage='241',parent=p.PID,receipt='0'*64,journal='synthetic',release=False)
terminal['exit']['returned']=p.sha(p.wire(ret))
exit_pin=p.sha(p.wire(terminal))
# Replace the OS, hostname, account, open/close, time and descriptor reads for the domain function.
root=PurePosixPath(p.ROOT.as_posix())
root_entries={'returned':ret,'outer':terminal['exit'],'budget-close':terminal['budget']}
seen=[]
def stat_f(d):
    return NS(st_uid=1000090,st_mode=(stat.S_IFDIR|0o700) if d else (stat.S_IFREG|0o600),st_nlink=1,
              st_size=0,st_mtime_ns=1)
def opened(path,flags,dir_fd=None):
    need(flags&os.O_NOFOLLOW if hasattr(os,'O_NOFOLLOW') else flags&8)
    if dir_fd is None:
        need(path in (root,root/'restricted'))
        return path
    need((dir_fd,path) not in seen)
    seen.append((dir_fd,path))
    b=p.wire(root_entries[path]) if dir_fd==root else files[path]
    st=stat_f(False);st.st_size=len(b)
    return NS(payload=b,st=st)
def mock_stream(fd,mode):
    f=io.BytesIO(fd.payload)
    f.fileno=lambda:fd
    return f
fake_os=NS(geteuid=lambda:1000090,getuid=lambda:1000090,O_RDONLY=0,O_DIRECTORY=4,
           O_NOFOLLOW=getattr(os,'O_NOFOLLOW',8),O_NONBLOCK=2,open=opened,close=lambda fd:None,
           fstat=lambda fd:fd.st if hasattr(fd,'st') else stat_f(True),fdopen=mock_stream,
           stat=lambda *a,**kw:stat_f(True),path=NS(lexists=lambda n:False,samestat=lambda s,t:True))
fakes=dict(os=fake_os,stat=stat,pwd=NS(getpwuid=lambda i:NS(pw_name='thsxw')),
           socket=NS(gethostname=lambda:'newslab-server-241'),time=NS(time=lambda:p.DEADLINE-600),
           resource=NS(getrlimit=lambda k:(0,0),RLIMIT_CORE=1),sys=sys)
def imports(n,*args):
    return fakes[n]
shell=c.pack(p,raw_grid,exit_pin)
body=shell.split(b"<<'K6DONE'\n")[1].split(b'\nK6DONE\n')[0]
# Run the actual projection code with a synthetic root and mock imports, never invoke a shell.
tree=ast.parse(body)
env={'__builtins__':dict(vars(builtins),__import__=imports)}
with patch.object(PurePosixPath,'resolve',lambda x,**kw:x,create=True):
    prefix={}
    exec(compile(ast.Module(body=tree.body[:-1],type_ignores=[]),'<functions>','exec'),prefix)
    prefix['__builtins__']=env['__builtins__']
    prefix['ROOT']=root
    exec(compile(ast.parse((D/'domain03.py').read_bytes()),'<domain>','exec'),prefix)
    stream=io.StringIO()
    with contextlib.redirect_stdout(stream):
        try:exec(compile(ast.Module(body=tree.body[-1:],type_ignores=[]),'<mock entry>','exec'),prefix)
        except SystemExit as err:raise err.__context__
    y=p.decode(stream.getvalue().encode().split(b' ',1)[1].rstrip(),p.wire)
    need(y==test.sample(files,terminal))
    need(len(seen)==115 and sum(d==root/'restricted' for d,k in seen)==112)
    seen.clear()
    test.refuse('wrong exit before private read',lambda:prefix['restricted_once']('f'*64,raw_grid))
    need(not any(d==root/'restricted' for d,k in seen))
print('PASS domain mock: 3 administrative + 112 allowlisted single reads, no other inputs')
# Exercise the original exit branch with injected readers and inert substitutes, never run its main.
sess=dict(host='241',python='mock',activation='mock',B5='mock',owner='mock',request='mock',scope='E9',
          issue_by=0,handoff_by=0,terminal_by=p.DEADLINE,code='mock')
admin_env=dict(here=lambda host:root,read=lambda path:dict(root_entries,session=sess,go={})[path.name],
               ident=lambda v:p.EVENT if v==sess else p.sha(p.wire(v)),need=need,PY={'241':'mock'},
               ACTIVE='mock',ac=NS(RESULT='mock',OWNER24='mock',REQUEST24='mock'),os=fake_os,
               time=fakes['time'],verify_tree=lambda *args:None)
test.load(admin_env,c.E.parent/'admin24.py',{'admin'})
answer=admin_env['admin']('241','exit',p.EVENT,{})
need(answer==terminal)
# Virtual PC. All writes, subprocesses, paths and SSH outputs are in memory.
store={}
ops=[]
def exact(path,h=None):
    if path in store:
        x=store[path]
        need(h is None or h==p.sha(x))
        return x
    need(path.parent==D and path.suffix=='.py')
    return c.exact(path,h)
def once(path,b):
    if path in store:raise FileExistsError()
    store[path]=b
def fake_log(n,request,out):
    folder=c.LOG.parent/'ssh_log'/('%04d_10.4.42.241'%n)
    meta=dict(host='10.4.42.241',n=n,rc=0,request_sha256=p.sha(request),stdout_sha256=p.sha(out),
              stderr_sha256=p.sha(b''))
    for k,b in [('meta.json',p.wire(meta)),('request.txt',request),('stdout.txt',out),('stderr.txt',b'')]:
        once(folder/k,b)
    return NS(stdout=out+('\n[ssh_log] #%d host=10.4.42.241 rc=0\n'%n).encode(),returncode=0)
# Build the exit with a strictly fictional session on a virtual desktop.
fake_session={'SYNTHETIC':True}
fake_tag=p.sha(p.wire(fake_session))
env=dict(need=need,cached=lambda n:fake_session,wire=p.wire,sha=p.sha,ident=lambda v:p.sha(p.wire(v)),
         ROOT={'241':root.as_posix()},base64=base64,shlex=shlex,sys=sys,WORK=c.E,T=c.T,L=c.LOG,
         save=lambda name,b:once(c.E/name,b),re=re,json=json,check=exact,
         note=lambda name,value:once(c.E/(name+'.json'),p.wire(value)))
class LogPath:
    def __init__(self,path):self.path=path
    def __truediv__(self,k):return LogPath(self.path/k)
    def read_bytes(self):return exact(self.path)
    def __str__(self):return 'in-memory'
    @property
    def parent(self):return LogPath(self.path.parent)
env['check']=lambda path,h:exact(path.path,h)
env['L']=LogPath(c.LOG)
env['ssh_log']=NS(**runpy.run_path(str(c.LOG)))
env['subprocess']=NS(run=lambda *a,**kw:fake_log(90001,store[c.E/'exit241.sh'],b'E9_ADMIN '+p.wire(answer)+b'\n'))
test.load(env,c.E.parent/'pc24.py',{'admin'})
def execute(cmd,**kw):
    if cmd[2]==str(c.E.parent/'pc24.py'):
        need(cmd[3:]==['exit','stage_a03.json',c.PERMIT])
        ops.append('exit')
        env['admin']('241','exit',{})
        need(fake_tag.encode() in store[c.E/'exit241.sh'])
        return
    need(cmd[2]==str(c.LOG) and store[D/'read241.sh']==shell)
    ops.append('project')
    return fake_log(90002,shell,stream.getvalue().encode())
g=dict(c.run.__globals__)
g.update(exact=exact,once=once,load_project=lambda:p,verify_inputs=lambda mod:raw_grid,
         time=fakes['time'],subprocess=NS(run=execute),os=fake_os)
from types import FunctionType
for fn in (c.run,c.validate,c.log_receipt,c.check_original):
    g[fn.__name__]=FunctionType(fn.__code__,g)
a=dict(op='exit',attempt=p.A,operator=c.THREAD,authority=c.RULE,session=p.EVENT,go=p.GO,
       exclusive=True,slot241=True,in_flight=False,terminal_confirmed=True,fault=False,until=p.DEADLINE,
       terminal_evidence_sha256='a'*64,allocation_sha256='b'*64,terminal=terminal,
       role11='offline_not_collecting',no_prior_request=True,
       code={n:p.sha(c.exact(D/n)) for n in ('custody03.py','project03.py','domain03.py')})
def invoke(a):
    k=D/'mock';store[k]=p.wire(a)
    args=[a['op'],str(k),p.sha(store[k])]
    if a['op']=='project':args+=['90001',exit_pin]
    with contextlib.redirect_stdout(io.StringIO()):g['run'](args)
fake_os.path.lexists=lambda path:path in store
invoke(a)
test.refuse('exit already generated',lambda:invoke(a))
b=dict(a,op='project',exit_log=90001,exit_sha256=exit_pin,projection_sha256=p.sha(shell),
       original_exit_accepted=True,no_prior_projection=True)
test.refuse('foreign tag on previous request',lambda:invoke(b))
# Same fictional session for receipt matching only. No change to the actual expected tag or source.
g['check_original'].__globals__['matching']=NS(**dict(vars(p),EVENT=fake_tag))
prior=g['check_original']
g['check_original']=lambda _,*rest:prior(g['matching'],*rest)
invoke(b)
test.refuse('project already issued',lambda:invoke(b))
need(ops==['exit','project'] and store[D/'receipt.json']==p.wire(y))
print('PASS synthetic pc24 admin + admin24 exit + delegated branch + mocked ssh_log linkage, single-use x2')
print('No real exit, request, auth, site, scientific observation or release.')
