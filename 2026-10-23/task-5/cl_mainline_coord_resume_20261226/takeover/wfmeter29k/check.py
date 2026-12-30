"""PC-only WF29K01 interface with fake OS, synthetic worker and administrative files."""
from pathlib import Path
from types import SimpleNamespace as N
import ast,hashlib,json,os,re,sys,time,importlib.util,io,stat
B=Path(__file__).resolve().parent
def check(k,x,y):
 print(k,'observed',x,'expected',y,flush=True)
 assert x==y and type(x)==type(y)
def reject(k,fn):
 try:fn()
 except (ValueError,FileExistsError):ok=True
 else:ok=False
 check(k,ok,True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
sh=Path('cl131_post_seed2_tools/phase_b/ssh_log.py')
for p,h in [(B/'build.py','1bd976b634a3c2652832a8ea7f5a9654c202c886c7833cefd6504834769a49e3'),
 (B/'wf.in','c193177862f68cdfb8316022e732d8fcd1b86a3355b235867f62a4eae84d4c36'),
 (B/'start.sh','d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba'),
 (B/'status.sh','9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a'),
 (sh,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')]:
 check(p.name,sha(p),h)
sp=importlib.util.spec_from_file_location('builder',B/'build.py')
z=importlib.util.module_from_spec(sp)
sp.loader.exec_module(z)
files=z.make()
patterns=[ast.literal_eval(n.value.args[0]) for n in ast.parse(sh.read_text(encoding='utf-8-sig')).body if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM')]
check('guard count',len(patterns),2)
def code(name):
 raw=files[name]
 check('readback '+name,(B/name).read_bytes()==raw,True)
 check('guard hits '+name,sum((re.findall(p,raw.decode()) for p in patterns),[]),[])
 check('first help',raw.startswith(b'nvidia-smi --help'),True)
 check('cpu-only and no core',b"CUDA_VISIBLE_DEVICES=''" in raw and b'ulimit -c 0' in raw,True)
 g={}
 exec(raw.decode().split("<<'WF_ADMIN'\n")[1].rsplit('\nexit_code(',1)[0],g)
 return g
g=code('start.sh')
q=code('status.sh')
check('same bind',g['PIN'],q['PIN'])
check('same root',q['ADMIN'],g['ADMIN'])
check('no job or write in poll',set(q)&{'save','start','subprocess'},set())
check('separate cwd',g['ADMIN'].parent==g['T5'].parent and g['ADMIN']!=g['T5'],True)
runtime=(z.SITE/'WF_29K_RUNTIME.tsv').read_bytes()
entries=dict(x.split('\t') for x in runtime.decode().splitlines()[1:])
check('31 sources',len(entries),31)
check('pinned worker',entries[(z.SITE/'worker_wf_k.py').as_posix()],g['EXE'])
actual=Path.read_bytes
digest=g['digest']
def stubbytes(p):
 if p==g['HOME']/'WF_29K_RUNTIME.tsv':return runtime
 return ('stub/'+entries[p.relative_to(g['T5']).as_posix()]).encode()
def simulated(data):return data[5:].decode() if data.startswith(b'stub/') else digest(data)
for env in (g,q):env['checked']=lambda *a:None
try:
 Path.read_bytes=stubbytes
 g['digest']=simulated
 g['verify']()
 check('approved package',True,True)
 key=(z.SITE/'worker_wf_k.py').as_posix()
 entries[key]='0'*64
 reject('worker mismatch',g['verify'])
 entries[key]=g['EXE']
 g['REL']='1'*64
 reject('release mismatch',g['verify'])
 g['REL']=q['REL']
finally:
 Path.read_bytes=actual
 g['digest']=digest
roles=('manifest','ledger-code','reference-code','stage','excluded','history-index','seal','ledger-header','ledger-index','history','trajectory','read','worker','imports','consume')
check('journal whitelist',g['ROLES'],roles)
class FakeJournal:
 def __truediv__(self,_):return self
 def lstat(self):return N(st_mode=stat.S_IFREG|0o600,st_nlink=1)
qold=q['os']
q['ADMIN']=FakeJournal()
q['os']=N(O_RDONLY=1,O_NOFOLLOW=2,O_CLOEXEC=4,open=lambda p,f:9,fdopen=lambda fd,m:io.BytesIO(payload),path=N(samestat=lambda x,y:True),fstat=lambda fd:None)
payload=b'0\tphase\timports\n1\trequest\thistory\n1\tverified\thistory\n2\treq'
check('journal partial',q['journal'](),{'last':['verified','history'],'events_per_role':{'history':2,'imports':1}})
payload=b'2\tverified\tPRIVATE\n'
reject('journal role',q['journal'])
payload=b'2\tUNKNOWN\thistory\n'
reject('journal state',q['journal'])
q['os']=qold
parent=dict(pid=22,identity=[10,10,3])
began=dict(pid=23,identity=[22,10,5],start_ns=1)
tree={22:parent['identity'],23:began['identity'],24:[23,10,6]}
class P:
 def __init__(self,*args):self.name=args[-1]
 def __truediv__(self,name):return P(name)
 def read_text(self):return '24'
 def read_bytes(self):
  if self.name=='status':return b'VmHWM: 8 kB\n'
  return b'2 (a) S '+b'0 '*10+b'5 6'
q.update(Path=P,identity=lambda p:tree[p],os=N(sysconf=lambda _:100))
check('child peak and cpu',q['active'](parent,began)['worker'],{'cpu_ticks':11,'peak_rss_bytes':8192})
tree[24]=[42,10,6]
reject('alien child',lambda:q['active'](parent,began))
q.update(Path=Path,os=os)
labels=['total','read','project-and-draw']+[k+'/'+v for k in ('AB','none','A','B') for v in ('generate','fit-combine','fixed','profile')]
good=dict(terminal='ok',worker_exit=0,stages={k:dict(seconds=1.,tree_peak_rss_bytes=3,misses=0,status='ok') for k in labels},sample_misses=0,unmeasured=[],failed_stages=[])
def link(src,dst):
 with dst.open('xb') as f:f.write(src.read_bytes())
g.update(os=N(getpid=lambda:22,fsync=os.fsync,link=link),verify=lambda:None,identity=lambda p:tree[p])
calls=[]
class Job:
 pid=23
 def communicate(self):
  time.sleep(.05)
  return json.dumps(body).encode(),None
def spawn(argv,**kw):
 calls.append(1)
 check('argv',argv,[g['PY'],'-I','-B',g['CMD'],'--meter-approved',q['REL']])
 check('private cwd',kw['cwd'],str(g['ADMIN']))
 check('stderr',kw['stderr'],-3)
 return Job()
sys.modules['resource']=N(RUSAGE_CHILDREN=-1,getrusage=lambda _:N(ru_maxrss=101))
sys.modules['subprocess']=N(Popen=spawn,DEVNULL=-3,PIPE=-1)
for i,(rc,body,state) in enumerate([(0,good,'COMPLETE'),(23,good,'INCOMPLETE'),(0,dict(good,private=True),'INCOMPLETE')]):
 g['ADMIN']=q['ADMIN']=B/'records'/('sample'+str(i))
 Job.returncode=rc
 result=g['start']()
 check('terminal',result['state'],state)
 check('same readback',q['status'](),result)
 check('outer exit',result['rc'],rc)
 check('peak bytes',result['max_child_rss_bytes'],103424)
 check('elapsed',result['elapsed_ns']>0,True)
 if i==2:check('bad field dropped',result['report'],None)
 reject('repeated job denied',g['start'])
 check('one launch each',len(calls),i+1)
print('PASS PC only')
