nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'AB_METER_PC'
import hashlib,json,math,os,re,stat,subprocess,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/cl436_womd_reader/p12_29j')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CMD,EXE,REL,ID=('/home/thsxw/cl436_womd_reader/p12_29j/29k/fast30p/launch_ab_29k.sh', '4f6ec8cf415a980962267ef9de308560c754d47381805508beb81463442c12d7', 'a323cb32f3f247c5b519e4802b59d9d92e99edff64b52692a399b497dc431d0d', 'AB29KFAST01')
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

raise SystemExit(main("start",b'import hashlib,json,math,os,re,stat,subprocess,sys,time\nfrom pathlib import Path\nROOT=Path(\'/home/thsxw/cl436_womd_reader/p12_29j\')\nPY=\'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\'\nCMD,EXE,REL,ID=(\'/home/thsxw/cl436_womd_reader/p12_29j/29k/fast30p/launch_ab_29k.sh\', \'4f6ec8cf415a980962267ef9de308560c754d47381805508beb81463442c12d7\', \'a323cb32f3f247c5b519e4802b59d9d92e99edff64b52692a399b497dc431d0d\', \'AB29KFAST01\')\nADMIN=ROOT/(\'admin_\'+ID)\nLABELS=(\'total\',\'read\',\'project-and-draw\')+tuple(\n w+\'/\'+stage for w in (\'AB\',\'none\',\'A\',\'B\') for stage in (\'generate\',\'fit-combine\',\'fixed\',\'profile\'))\ndef need(b):\n if not b: raise ValueError()\ndef digest(b):return hashlib.sha256(b).hexdigest()\ndef dumps(o):return json.dumps(o,sort_keys=True,allow_nan=False,separators=(\',\',\':\')).encode(\'ascii\')\nPIN=digest(dumps([CMD,EXE,REL,ID]))\ndef checked(p,folder=False):\n s=p.lstat()\n need((stat.S_ISDIR if folder else stat.S_ISREG)(s.st_mode) and p.resolve(strict=True)==p and\n      s.st_uid==os.getuid() and not s.st_mode&0o077)\ndef pairs(items):\n d=dict(items)\n need(len(items)==len(d))\n return d\ndef save(name,fields):\n p=ADMIN/(name+\'.new\')\n with p.open(\'xb\') as f:\n  f.write(dumps(dict(fields,bind=PIN)))\n  f.flush()\n  os.fsync(f.fileno())\n os.link(p,ADMIN/(name+\'.json\'))\ndef get(name):\n p=ADMIN/(name+\'.json\')\n checked(p)\n raw=json.loads(p.read_bytes(),object_pairs_hook=pairs)\n need(raw.pop(\'bind\')==PIN)\n return raw\ndef validate(c):\n need(type(c)==dict and set(c)==set(\'terminal worker_exit stages sample_misses unmeasured failed_stages\'.split()))\n need(c[\'terminal\'] in (\'ok\',\'incomplete\'))\n need(c[\'worker_exit\'] is None or type(c[\'worker_exit\']) is int)\n for k in (\'unmeasured\',\'failed_stages\'):\n  need(type(c[k])==list and len(set(c[k]))==len(c[k]) and set(c[k])<=set(LABELS))\n need(c[\'sample_misses\'] is None or (type(c[\'sample_misses\'])==int and c[\'sample_misses\']>=0))\n ss=c[\'stages\']\n need(type(ss)==dict and set(ss)<=set(LABELS))\n for row in ss.values():\n  need(type(row)==dict and set(row)==set(\'seconds tree_peak_rss_bytes misses status\'.split()))\n  need(row[\'status\'] in (\'ok\',\'failed\'))\n  for k in (\'tree_peak_rss_bytes\',\'misses\'):\n   need(row[k] is None or (type(row[k])==int and row[k]>=0))\n  t=row[\'seconds\']\n  need(t is None or (type(t) in (int,float) and t>=0 and math.isfinite(t)))\n if c[\'terminal\']==\'ok\':\n  need(set(ss)==set(LABELS) and c[\'worker_exit\']==0 and c[\'sample_misses\']==0 and\n      not c[\'failed_stages\'] and not c[\'unmeasured\'])\n  need(all(r[\'status\']==\'ok\' and r[\'seconds\'] is not None and r[\'tree_peak_rss_bytes\'] and\n           r[\'misses\']==0 for r in ss.values()))\n return c\ndef identity(pid):\n need(type(pid)==int and pid>1)\n statrow=Path(\'/proc\',str(pid),\'stat\').read_bytes().rsplit(b\') \',1)[1].split()\n return [int(statrow[i]) for i in (1,3,19)]\ndef running():\n b=get(\'began\')\n pid=b[\'pid\']\n ident=b[\'identity\']\n need(type(ident)==list and len(ident)==3 and all(type(x)==int for x in ident))\n need(identity(pid)==ident and type(b[\'start_ns\'])==int)\n ans=dict(state=\'RUNNING\',start_ns=b[\'start_ns\'],sample_ns=time.time_ns())\n # Restrict live samples to the launcher and its single administrative child.\n roles=[(\'outer\',pid,ident)]\n children=Path(\'/proc\',str(pid),\'task\',str(pid),\'children\').read_text().split()\n if len(children)==1:\n  ch=int(children[0])\n  ci=identity(ch)\n  if ci[0]==pid and ci[1]==ident[1]:\n   roles.append((\'worker\',ch,ci))\n for label,p,ident0 in roles:\n  statrow=Path(\'/proc\',str(p),\'stat\').read_bytes().rsplit(b\') \',1)[1].split()\n  high=[int(r.split()[1])*1024 for r in Path(\'/proc\',str(p),\'status\').read_bytes().splitlines()\n        if r.startswith(b\'VmHWM:\')]\n  need(identity(p)==ident0)\n  ans[label]=dict(cpu_ticks=int(statrow[11])+int(statrow[12]),peak_rss_bytes=high[0] if high else None)\n need(identity(pid)==ident)\n ans[\'hz\']=os.sysconf(\'SC_CLK_TCK\')\n return ans\ndef inspect_end(out):\n need(set(out)==set(\'rc end_ns start_ns elapsed_ns max_child_rss_bytes report\'.split()))\n need(all(type(out[k])==int for k in out if k!=\'report\'))\n c=out[\'report\']\n if c is not None:validate(c)\n ok=out[\'rc\']==0 and c is not None and c[\'terminal\']==\'ok\'\n return dict(out,state=\'COMPLETE\' if ok else \'INCOMPLETE\')\ndef status():\n checked(ADMIN,True)\n need(get(\'tmux\')=={\'rc\':0})\n if (ADMIN/\'end.json\').exists():return inspect_end(get(\'end\'))\n if (ADMIN/\'hold.json\').exists():return dict(state=\'WATCH_HOLD\')\n if not (ADMIN/\'began.json\').exists():return dict(state=\'SUBMITTED\')\n try:return running()\n except Exception:\n  if (ADMIN/\'end.json\').exists():return inspect_end(get(\'end\'))\n  return dict(state=\'UNKNOWN\')\ndef verify():\n path=Path(CMD)\n checked(path)\n need(digest(path.read_bytes())==EXE)\ndef wait_until(name,limit):\n for _ in range(limit):\n  if (ADMIN/(name+\'.json\')).exists():return True\n  time.sleep(.1)\n return False\ndef watch():\n import resource\n checked(ADMIN,True)\n need(wait_until(\'tmux\',300) and get(\'tmux\')=={\'rc\':0})\n verify()\n save(\'reserved\',{\'at\':time.time_ns()})\n start=time.time_ns()\n clock=time.monotonic_ns()\n job=subprocess.Popen([\'/bin/sh\',CMD,REL],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)\n try:\n  save(\'began\',dict(start_ns=start,pid=job.pid,identity=identity(job.pid)))\n finally:\n  raw=job.communicate()[0]\n end=time.time_ns()\n elapsed=time.monotonic_ns()-clock\n peak=int(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)*1024\n try: c=validate(json.loads(raw,object_pairs_hook=pairs))\n except Exception: c=None\n save(\'end\',dict(start_ns=start,end_ns=end,elapsed_ns=elapsed,rc=job.returncode,\n                 max_child_rss_bytes=peak,report=c))\ndef begin(raw):\n verify()\n ADMIN.mkdir(mode=0o700)\n checked(ADMIN,True)\n script=ADMIN/\'watch.py\'\n with script.open(\'xb\') as f:\n  f.write(raw)\n  f.flush()\n  os.fsync(f.fileno())\n need(script.read_bytes()==raw)\n save(\'issued\',dict(watch_sha=digest(raw),at=time.time_ns()))\n cmd=\'exec \'+PY+\' -IBS \'+str(script)+\' </dev/null >/dev/null 2>&1\'\n rc=subprocess.run([\'/usr/bin/tmux\',\'-S\',str(ADMIN/\'m.sock\'),\'-f\',\'/dev/null\',\'new-session\',\n                    \'-d\',\'-s\',\'ab_meter\',\'-c\',str(ADMIN),cmd],\n                   stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode\n save(\'tmux\',dict(rc=rc))\n need(rc==0)\n wait_until(\'began\',80)\n return status()\ndef main(mode,raw=None):\n os.umask(0o077)\n try:\n  need(os.getuid()==os.geteuid()!=0 and os.uname().nodename.split(\'.\')[0]==\'newslab-server-241\')\n  checked(ROOT,True)\n  if mode==\'watch\':\n   watch()\n   return 0\n  out=begin(raw) if mode==\'start\' else status()\n  print(dumps(dict(out,attempt=ID,bind=PIN)).decode(\'ascii\'),flush=True)\n  return int(out[\'state\'] not in (\'RUNNING\',\'COMPLETE\',\'SUBMITTED\'))\n except Exception:\n  if mode==\'watch\':\n   save(\'hold\',dict(at=time.time_ns()))\n  else: print(dumps(dict(state=\'ADMIN_HOLD\',attempt=ID,bind=PIN)).decode(\'ascii\'),flush=True)\n  return 1\n\nraise SystemExit(main("watch"))\n'))
AB_METER_PC
