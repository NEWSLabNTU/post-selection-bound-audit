"""Local mock only. No actual tmux, shell, SSH or external worker."""
from pathlib import Path
from types import SimpleNamespace as NS
import ast,hashlib,json,os,re,sys,time
B=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,a,b):
 print(name,'observed',a,'expected',b,flush=True)
 assert a==b and type(a)==type(b)
SH=Path('cl131_post_seed2_tools/phase_b/ssh_log.py')
for path,expect in [
 (SH,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
 (B/'build.py','07509a43216a9a04b6a55ad0ac2d57a2530f742493a4e542110a139d12bbb990'),
 (B/'foreground.sh','c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b')]:
 check(path.name,sha(path),expect)
import importlib.util
sp=importlib.util.spec_from_file_location('builder',B/'build.py')
builder=importlib.util.module_from_spec(sp)
sp.loader.exec_module(builder)
raw,watch=builder.make()
check('same bytes',raw==(B/'foreground.sh').read_bytes(),True)
check('watch',hashlib.sha256(watch).hexdigest(),'6092a60c687b58ddcf7fb4a90026c15e18bc9ae60675d85f48668a7cd5619a7a')
patterns=[ast.literal_eval(n.value.args[0]) for n in ast.parse(SH.read_text(encoding='utf-8-sig')).body if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM')]
check('ssh patterns',len(patterns),2)
check('hits',sum([re.findall(p,raw.decode('ascii')) for p in patterns],[]),[])
check('no server',b'new-session' in raw or b'subprocess.run' in raw,False)
def body(b):
 return b.decode('ascii').split("<<'AB_METER_PC'\n")[1].removesuffix('AB_METER_PC\n')
fg=body(raw).split('raise SystemExit(run())')[0]
poll=body(builder.STATUS.read_bytes()).split('\ntry:\n need(os.getuid()')[0]
g={};q={}
exec(fg,g);exec(poll,q)
check('original status same PIN',g['PIN'],q['PIN'])
check('original same path',g['ADMIN'],q['ADMIN'])
check('same reserved primitive',fg[fg.index('def save('):fg.index('def get(')] in watch.decode(),True)
W=['total','read','project-and-draw']+[k+'/'+s for k in ('AB','none','A','B') for s in ('generate','fit-combine','fixed','profile')]
ok=dict(terminal='ok',worker_exit=0,stages={k:dict(seconds=1.,tree_peak_rss_bytes=2,misses=0,status='ok') for k in W},sample_misses=0,unmeasured=[],failed_stages=[])
calls=[]
class Job:
 pid=2
 def communicate(self):
  time.sleep(.05)
  return json.dumps(ok).encode(),None
def popen(argv,**kwargs):
 check('approved args',argv,['/bin/sh',g['CMD'],g['REL']])
 check('stderr',kwargs['stderr'],-3)
 calls.append(1)
 return Job()
def link(src,dst):
 # NTFS sandbox simulation only. First exclusive creation uses original xb.
 with dst.open('xb') as out:out.write(src.read_bytes())
sys.modules['resource']=NS(RUSAGE_CHILDREN=-1,getrusage=lambda _:NS(ru_maxrss=120))
os2=NS(umask=lambda _:None,fsync=os.fsync,link=link,getuid=lambda:10,geteuid=lambda:10,uname=lambda:NS(nodename='newslab-server-241'),getpid=lambda:6)
g.update(os=os2,checked=lambda *a:None,identity=lambda _:[1,2,3],subprocess=NS(Popen=popen,DEVNULL=-3,PIPE=-1))
q.update(checked=lambda *a:None)
for n,key in enumerate(['success','nonzero','wrong_watch','tmux_failure','postcheck_race']+[k+e for k in ('reserved','began','end','hold') for e in ('.new','.json')]):
 lab=B/'records'/('lab'+str(n))
 lab.mkdir()
 g.update(ADMIN=lab,acquired=False)
 q.update(ADMIN=lab)
 (lab/'watch.py').write_bytes(watch if key!='wrong_watch' else b'bad')
 g['save']('issued',dict(at=1,watch_sha=g['WATCH']))
 g['save']('tmux',dict(rc=int(key=='tmux_failure')))
 if '.' in key:(lab/key).touch()
 def verify():
  if key=='postcheck_race':(lab/'reserved.new').touch()
 g['verify']=verify
 Job.returncode=23 if key=='nonzero' else 0
 count=len(calls)
 if key in ('success','nonzero'):
  r=g['foreground']()
  check('monitor pid',g['get']('reserved')['supervisor'],6)
  check('began pid',g['get']('began')['pid'],2)
  check('former status',q['status']()==r,True)
  check('outer exit',r['rc'],Job.returncode)
  check('state',r['state'],'COMPLETE' if key=='success' else 'INCOMPLETE')
  check('elapsed',r['elapsed_ns']>0,True)
  check('rss',r['max_child_rss_bytes'],122880)
  try:g['save']('reserved',{'at':1})
  except FileExistsError:rejected=True
  else:rejected=False
  check('late original claim rejected',rejected,True)
 else:
  try:g['foreground']()
  except (ValueError,FileExistsError):rejected=True
  else:rejected=False
  check(key,rejected,True)
 check(key+' launches',len(calls)-count,int(key in ('success','nonzero')))
print('PASS foreground PC only')
