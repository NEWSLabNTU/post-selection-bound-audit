import hashlib,json,math,os,re,stat,subprocess,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/cl436_womd_reader/p12_29j')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CMD,EXE,REL,ID=('/home/thsxw/cl436_womd_reader/p12_29j/29k/launch_ab_29k.sh', 'b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b', '33abf84bdad64c32b8fa2162f59ffbe69ad93556e78ecd529dfa01b9cfbd9884', 'AB29K01')
ADMIN=ROOT/('admin_'+ID)
LABELS=('total','read','project-and-draw')+tuple(
 w+'/'+stage for w in ('AB','none','A','B') for stage in ('generate','fit-combine','fixed','profile'))
def need(b):
 if not b: raise ValueError()
def digest(b):return hashlib.sha256(b).hexdigest()
def dumps(o):return json.dumps(o,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
PIN=digest(dumps([CMD,EXE,REL,ID]))
def checked(p,folder=False):
 s=p.lstat()
 need((stat.S_ISDIR if folder else stat.S_ISREG)(s.st_mode) and p.resolve(strict=True)==p and
      s.st_uid==os.getuid() and not s.st_mode&0o077)
def pairs(items):
 d=dict(items)
 need(len(items)==len(d))
 return d
def save(name,fields):
 p=ADMIN/(name+'.new')
 with p.open('xb') as f:
  f.write(dumps(dict(fields,bind=PIN)))
  f.flush()
  os.fsync(f.fileno())
 os.link(p,ADMIN/(name+'.json'))
def get(name):
 p=ADMIN/(name+'.json')
 checked(p)
 raw=json.loads(p.read_bytes(),object_pairs_hook=pairs)
 need(raw.pop('bind')==PIN)
 return raw
def validate(c):
 need(type(c)==dict and set(c)==set('terminal worker_exit stages sample_misses unmeasured failed_stages'.split()))
 need(c['terminal'] in ('ok','incomplete'))
 need(c['worker_exit'] is None or type(c['worker_exit']) is int)
 for k in ('unmeasured','failed_stages'):
  need(type(c[k])==list and len(set(c[k]))==len(c[k]) and set(c[k])<=set(LABELS))
 need(c['sample_misses'] is None or (type(c['sample_misses'])==int and c['sample_misses']>=0))
 ss=c['stages']
 need(type(ss)==dict and set(ss)<=set(LABELS))
 for row in ss.values():
  need(type(row)==dict and set(row)==set('seconds tree_peak_rss_bytes misses status'.split()))
  need(row['status'] in ('ok','failed'))
  for k in ('tree_peak_rss_bytes','misses'):
   need(row[k] is None or (type(row[k])==int and row[k]>=0))
  t=row['seconds']
  need(t is None or (type(t) in (int,float) and t>=0 and math.isfinite(t)))
 if c['terminal']=='ok':
  need(set(ss)==set(LABELS) and c['worker_exit']==0 and c['sample_misses']==0 and
      not c['failed_stages'] and not c['unmeasured'])
  need(all(r['status']=='ok' and r['seconds'] is not None and r['tree_peak_rss_bytes'] and
           r['misses']==0 for r in ss.values()))
 return c
def identity(pid):
 need(type(pid)==int and pid>1)
 statrow=Path('/proc',str(pid),'stat').read_bytes().rsplit(b') ',1)[1].split()
 return [int(statrow[i]) for i in (1,3,19)]
def running():
 b=get('began')
 pid=b['pid']
 ident=b['identity']
 need(type(ident)==list and len(ident)==3 and all(type(x)==int for x in ident))
 need(identity(pid)==ident and type(b['start_ns'])==int)
 ans=dict(state='RUNNING',start_ns=b['start_ns'],sample_ns=time.time_ns())
 # Restrict live samples to the launcher and its single administrative child.
 roles=[('outer',pid,ident)]
 children=Path('/proc',str(pid),'task',str(pid),'children').read_text().split()
 if len(children)==1:
  ch=int(children[0])
  ci=identity(ch)
  if ci[0]==pid and ci[1]==ident[1]:
   roles.append(('worker',ch,ci))
 for label,p,ident0 in roles:
  statrow=Path('/proc',str(p),'stat').read_bytes().rsplit(b') ',1)[1].split()
  high=[int(r.split()[1])*1024 for r in Path('/proc',str(p),'status').read_bytes().splitlines()
        if r.startswith(b'VmHWM:')]
  need(identity(p)==ident0)
  ans[label]=dict(cpu_ticks=int(statrow[11])+int(statrow[12]),peak_rss_bytes=high[0] if high else None)
 need(identity(pid)==ident)
 ans['hz']=os.sysconf('SC_CLK_TCK')
 return ans
def inspect_end(out):
 need(set(out)==set('rc end_ns start_ns elapsed_ns max_child_rss_bytes report'.split()))
 need(all(type(out[k])==int for k in out if k!='report'))
 c=out['report']
 if c is not None:validate(c)
 ok=out['rc']==0 and c is not None and c['terminal']=='ok'
 return dict(out,state='COMPLETE' if ok else 'INCOMPLETE')
def status():
 checked(ADMIN,True)
 need(get('tmux')=={'rc':0})
 if (ADMIN/'end.json').exists():return inspect_end(get('end'))
 if (ADMIN/'hold.json').exists():return dict(state='WATCH_HOLD')
 if not (ADMIN/'began.json').exists():return dict(state='SUBMITTED')
 try:return running()
 except Exception:
  if (ADMIN/'end.json').exists():return inspect_end(get('end'))
  return dict(state='UNKNOWN')
def verify():
 path=Path(CMD)
 checked(path)
 need(digest(path.read_bytes())==EXE)
def wait_until(name,limit):
 for _ in range(limit):
  if (ADMIN/(name+'.json')).exists():return True
  time.sleep(.1)
 return False
def watch():
 import resource
 checked(ADMIN,True)
 need(wait_until('tmux',300) and get('tmux')=={'rc':0})
 verify()
 save('reserved',{'at':time.time_ns()})
 start=time.time_ns()
 clock=time.monotonic_ns()
 job=subprocess.Popen(['/bin/sh',CMD,REL],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 try:
  save('began',dict(start_ns=start,pid=job.pid,identity=identity(job.pid)))
 finally:
  raw=job.communicate()[0]
 end=time.time_ns()
 elapsed=time.monotonic_ns()-clock
 peak=int(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)*1024
 try: c=validate(json.loads(raw,object_pairs_hook=pairs))
 except Exception: c=None
 save('end',dict(start_ns=start,end_ns=end,elapsed_ns=elapsed,rc=job.returncode,
                 max_child_rss_bytes=peak,report=c))
def begin(raw):
 verify()
 ADMIN.mkdir(mode=0o700)
 checked(ADMIN,True)
 script=ADMIN/'watch.py'
 with script.open('xb') as f:
  f.write(raw)
  f.flush()
  os.fsync(f.fileno())
 need(script.read_bytes()==raw)
 save('issued',dict(watch_sha=digest(raw),at=time.time_ns()))
 cmd='exec '+PY+' -IBS '+str(script)+' </dev/null >/dev/null 2>&1'
 rc=subprocess.run(['/usr/bin/tmux','-S',str(ADMIN/'m.sock'),'-f','/dev/null','new-session',
                    '-d','-s','ab_meter','-c',str(ADMIN),cmd],
                   stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode
 save('tmux',dict(rc=rc))
 need(rc==0)
 wait_until('began',80)
 return status()
def main(mode,raw=None):
 os.umask(0o077)
 try:
  need(os.getuid()==os.geteuid()!=0 and os.uname().nodename.split('.')[0]=='newslab-server-241')
  checked(ROOT,True)
  if mode=='watch':
   watch()
   return 0
  out=begin(raw) if mode=='start' else status()
  print(dumps(dict(out,attempt=ID,bind=PIN)).decode('ascii'),flush=True)
  return int(out['state'] not in ('RUNNING','COMPLETE','SUBMITTED'))
 except Exception:
  if mode=='watch':
   save('hold',dict(at=time.time_ns()))
  else: print(dumps(dict(state='ADMIN_HOLD',attempt=ID,bind=PIN)).decode('ascii'),flush=True)
  return 1

raise SystemExit(main("watch"))
