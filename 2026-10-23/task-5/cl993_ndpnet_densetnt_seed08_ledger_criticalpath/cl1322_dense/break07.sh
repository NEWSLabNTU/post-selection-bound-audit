set -eu
date -Is
/usr/bin/python3 -IBS -u - <<'PY'
import os,pwd,socket,json,re,stat,hashlib,sys
from pathlib import Path
uid=os.getuid()
H=Path('/home/thsxw')
roots=(H/'dense_B1_cl1306',Path('/mnt/renegade/thsxw/dense_B1_cl1306'))
main=roots[0];base=main/'all';code=main/'package'
wave=[20261006,20261007,20261008]
cards=['GPU-24d17003-cd42-7adc-fa80-2da689e6f151','GPU-911e7491-9515-5b40-860a-2a3e24c60be8']
manifest='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
def check(q):
 if not q:raise ValueError()
def sha(x):return hashlib.sha256(x).hexdigest()
def enc(x):return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
def dkey(p):
 a=p.lstat()
 check(p.resolve(strict=True)==p and stat.S_ISDIR(a.st_mode) and a.st_uid==uid)
 return [a.st_dev,a.st_ino]
def data(p):
 a=p.lstat()
 check(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==uid and a.st_nlink==1 and a.st_size<=32*1024*1024)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOATIME|os.O_NOFOLLOW),'rb') as f:
  b=f.read()
 z=p.lstat()
 check(len(b)==a.st_size and (z.st_dev,z.st_ino,z.st_ctime_ns)==(a.st_dev,a.st_ino,a.st_ctime_ns))
 return b
def trace(w):
 raw=data(w/'private.log')
 known={'boot.py':{'<module>','main'},'control.py':{'run','room','reserve_verified','match_and_record','__init__','assignment_and_space','live_environment','observe_call'},'site118.py':{'main_ledger','history_only','match_and_record'},'b12.py':{'b1','ok','one','bound_model'},'storage.py':{'window','need','locked_read'},'contextlib.py':{'__enter__','__exit__'}}
 hdr=b'Traceback (most recent call last):'
 stack=[];ex='unknown'
 for line in raw.rsplit(hdr,1)[-1].decode('utf8','replace').splitlines():
  m=re.fullmatch(r'  File "([^"]+)", line ([0-9]+), in ([^ ]+)',line)
  if m:
   path=Path(m[1]);name=path.name
   if m[3] in known.get(name,set()) and (path.is_relative_to(code) or name=='contextlib.py'):
    stack.append([name,int(m[2]),m[3]])
   else:stack.append(['unlisted'])
  elif line.split(':')[0] in ('ValueError','RuntimeError','OSError','AssertionError','PermissionError','MemoryError','KeyError','TypeError','FileExistsError','FileNotFoundError','IndexError','KeyboardInterrupt'):
   ex=line.split(':')[0]
 print('TRACE',w.name,raw.count(hdr),stack,ex)
def journal(w,j,seed):
 raw=data(w/'windows')
 rows=[];bad=0;cut=raw.rfind(b'\n')+1
 for line in raw[:cut].splitlines(keepends=True):
  try:
   x=json.loads(line)
   i,k,n,c,d=x['placement']
   check(c==cards[j] and d in (0,1))
   check(all(type(z) is int for z in [i,k,n,d]) and 0<=i<5858 and n>0 and k>=0)
   check(not rows or i>rows[-1][0] and k>=rows[-1][1]+rows[-1][2])
   if seed==20261007:
    check(enc(x)+b'\n'==line and x['seed']==seed)
    check(re.fullmatch('[a-f0-9]{64}',x['assignment']) and re.fullmatch('[a-f0-9]{64}',x['sha256']))
    rows.append((i,k,n,c,d,x['assignment']))
   else:rows.append((i,k,n,c,d))
  except Exception:bad+=1
 if seed==20261007:print('ORDER',w.name,'lines',len(rows),'malformed',bad,'tail_bytes',len(raw)-cut,'journal_sha',sha(raw))
 return rows,bad==0 and len(raw)==cut
def run():
 check(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(uid).pw_name=='thsxw')
 raw=data(base/'start')
 check(sha(raw)=='be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40')
 start=json.loads(raw)
 check(start['roots']==[dkey(p) for p in roots] and start['manifest']==manifest and start['seeds']==wave)
 stop=data(base/'STOP')
 print('ROOTS_START_MATCH',True,'STOP_sha',sha(stop),'outer1',data(main/'issue-initial/rc')==b'1\n','absent_complete_yield_close08',
 all(not os.path.lexists(base/k) for k in ['complete','YIELD','20261007.2','20261008.0','20261008.1','20261008.2']))
 for j in range(2):trace(base/f'20261007.{j}')
 seen=set();stops=0;pair=[];clean=True
 for j in range(2):
  w=base/f'20261007.{j}'
  s=json.loads(data(w/'spawn'));e=json.loads(data(w/'entered'));b=data(w/'exit');x=json.loads(b)
  a=['/home/thsxw/cl820/cl823/venv/bin/python','-I','-B','-X','pycache_prefix='+str(w/'unused'),str(code/'boot.py'),'B1',manifest,start['ticket'],'20261007',str(j)]
  env=dict(PATH='/usr/bin:/bin',HOME=str(H),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES=cards[j],OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',N0_MAIN_ENTRY=str(code/'entry'),N0_SOURCES=str(H/'dense_n1zero118_20261213/sources'),MPLBACKEND='Agg')
  for k in ('TMPDIR','XDG_CACHE_HOME','XDG_CONFIG_HOME','TORCH_HOME','CUDA_CACHE_PATH','MPLCONFIGDIR'):env[k]=str(w)
  match=s==e['meta'] and s['pid']==x['pid'] and s['parent']==start['pid'] and s['ticket']==start['ticket'] and s['manifest']==manifest and s['card']==cards[j] and x['rc']==1 and x['result'] is None
  cmd=s['cmd']==sha(b''.join(os.fsencode(t)+b'\0' for t in a)) and s['env']==sha(enc(env))
  print('EXIT',j,'link',match,'command_env',cmd,'stop_match',b==stop,'sha',sha(b),'at',x['at'])
  stops+=int(b==stop);seen.add(s['pid'])
  rows,ok=journal(w,j,20261007);pair.append(rows);clean=clean and ok
 print('PID_UNIQUE_STOP',len(seen)==2 and stops==1)
 expected={(x[4],x[0]):x[2]*5845 for rows in pair for x in rows}
 found=set();wrong=bad=extra=blocks=0;extras=[]
 for d,p in enumerate(roots):
  for ent in os.scandir(p):
   if not ent.name.startswith('20261007') and not ent.name.endswith('.full60'):continue
   if re.fullmatch(r'20261006_[0-9]{4}\.full60',ent.name):continue
   m=re.fullmatch(r'20261007_([0-9]{4})\.full60',ent.name)
   if not m:extra+=1;continue
   i=int(m[1]);key=(d,i)
   z=ent.stat(follow_symlinks=False)
   if not (stat.S_ISREG(z.st_mode) and z.st_nlink==1 and z.st_uid==uid and stat.S_IMODE(z.st_mode)==0o600 and z.st_dev==start['roots'][d][0]):bad+=1
   if key not in expected:extras.append([d,i,z.st_size])
   elif z.st_size!=expected[key]:wrong+=1
   found.add(key);blocks+=z.st_blocks*512
 print('METADATA','files',len(found),'missing',len(set(expected)-found),'wrong_size',wrong,'unsafe',bad,'orphan_count',len(extras),'orphan_first',extras[:4],'unexpected',extra,'allocated',blocks)
 print('UNIQUE07',len({x[0] for rows in pair for x in rows})==sum(map(len,pair)))
 # 06 and 07 use the same signed wave. Project only administrative placement from 06.
 ref=[]
 for j in range(2):
  rows,ok=journal(base/f'20261006.{j}',j,20261006)
  ref.append(rows);clean=clean and ok
 flat=sorted(ref[0]+ref[1])
 h=sha(enc([wave,[x[:5] for x in flat]]))
 valid=clean and len(flat)==5858 and sum(x[2] for x in flat)==3299254 and all(x[0]==i and x[1]==(flat[i-1][1]+flat[i-1][2] if i else 0) for i,x in enumerate(flat)) and all(x[5]==h for lane in pair for x in lane)
 print('SAME_WAVE_PLACEMENT',valid)
 for j,rows in enumerate(pair):
  k=len(rows);same=valid and ref[j][:k]==[x[:5] for x in rows]
  print('LANE',j,'prefix',same,'last_global_0',rows[-1][0] if rows else None,'next_lane_1',k+1,
        'next_global_0_disk_bytes',([ref[j][k][0],ref[j][k][4],ref[j][k][2]*5845] if same and k<len(ref[j]) else None),
        'remaining_windows_actions',([len(ref[j])-k,sum(x[2] for x in ref[j][k:])] if same else None))
try:run()
except Exception as e:
 print('HOLD',type(e).__name__);sys.exit(1)
PY
