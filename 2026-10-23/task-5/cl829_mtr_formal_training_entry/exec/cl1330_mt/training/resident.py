"""PC only generates original administrative handoff for a signed p07 or p08."""
import sys,hashlib
from pathlib import Path
w=Path(__file__).resolve().parent
tag,grant=sys.argv[1:]
assert tag in ('p07','p08')
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha((w/(tag+'.grant.json')).read_bytes())==grant
stage=(w/('stage_'+tag+'.sh')).read_text()
assert grant in stage
admin=(w/'live7.sh').read_text()
own=(w/'own30.sh').read_text().replace('p06',tag)
guard=own[own.index('import os,'):own.index('try:\n a,b=own()')]
budget=admin[admin.index('import os,time'):admin.index('c=credit30(p)')]
tail=r"""
import hashlib,json
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
tag='TAG'
stage=root/('202610'+tag[1:]+'_predict')
def digest(b):return hashlib.sha256(b).hexdigest()
def safe(f):
 assert f.is_file() and f.stat().st_uid==UID and f.resolve()==f and f.stat().st_size<524288
 return f.read_bytes()
def ticket():
 bind='GRANT'
 assert digest(safe(root/(stage.name+'.grant.json')))==bind
 x=safe(stage/'START.json')
 msg=json.loads(x)
 q=msg['request']
 assert q['run']=='MT-CL1308-a02' and q['seed']==int('202610'+tag[1:]) and q['role']=='predict'
 assert msg['grant']==digest((json.dumps(dict(request=q,release=bind),sort_keys=True,separators=(',',':'))+'\n').encode())
 assert not any(os.path.lexists(f) for f in (stage/'HOLD.json',stage/'EXIT.json',root/(tag+'.exit')))
 return digest(x)
def worker():
 token=ticket()
 a,b=own()
 row=smi('gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu')
 assert row.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, ')
 apps=smi('compute-apps=pid,used_gpu_memory').splitlines()
 live=[(i,b[i],m) for i,m in (map(int,s.split(',')) for s in apps) if i in b]
 (pid,tick,mib),=live
 print('GPU',row,'count',len(apps))
 print(tag+'_pane',a,'worker',pid,'tick',tick,'used_mib',mib)
 boot=Path('/proc/sys/kernel/random/boot_id')
 assert boot.read_text().strip()==p['boot']
 def leaf(i):
  return not (Path('/proc')/str(i)/'task'/str(i)/'children').read_text().strip()
 def rss(i):
  r=Path('/proc')/str(i)
  def identity():
   st=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
   assert r.stat().st_uid==UID and st[0] not in (b'Z',b'X') and int(st[19])==b[i] and leaf(i)
  def sizes(f,names):
   fields={}
   with (r/f).open('rt') as stream:
    for line in stream:
     k,_,s=line.partition(':')
     if k not in names:continue
     v,u=s.split()
     assert k not in fields and v.isdigit() and u=='kB'
     fields[k]=int(v)*1024
   return [fields[k] for k in names]
  try:
   identity()
   anon,swap=sizes('status',('RssAnon','VmSwap'))
   private,pss=sizes('smaps_rollup',('Anonymous','Pss_Anon'))
   identity()
   assert 0<=pss<=private and not swap
   return [anon,swap,private,pss,max(0,min(anon,2*pss-private))]
  except (KeyError,OSError,ValueError,AssertionError):return None
 leaves=[i for i in b if leaf(i) and i!=int(a)]
 assert pid in leaves and 1<=len(leaves)<=2
 first={i:rss(i) for i in leaves}
 c=credit30(p)
 ram=available30()
 last={i:rss(i) for i in leaves}
 x,y=own()
 assert x==a and y[pid]==tick and ticket()==token and boot.read_text().strip()==p['boot']
 own_credit=0
 print('start',token,'boot',p['boot'],'RssAnon VmSwap Anonymous Pss_Anon private_min')
 for i in leaves:
  if y.get(i)==b[i] and first[i] is not None and last[i] is not None:
   v=min(first[i][-1],last[i][-1])
   own_credit+=v
   print('leaf',i,b[i],first[i],last[i],v)
  else:print('leaf_uncredited',i)
 own_credit=min(own_credit,8*2**30)
 print('credited_once',own_credit,'bank_only',credit30(dict(p,credit_anon=False)))
 after=ram+c-102*2**30
 print('epoch',time.time(),'ram',ram,'k6',c,'after8',after,'current_only',after+own_credit)
try:worker()
except (KeyError,OSError,ValueError,AssertionError,subprocess.SubprocessError):print('NO_CREDIT',available30(),credit30(p))
""".replace('TAG',tag).replace('GRANT',grant)
program=guard+budget+tail
compile(program,'admin','exec')
stage=stage.replace('vmstat 1 2','vmstat -n 1 4')
shell=stage+"""if echo "$state" | grep -q PENDING;then
/usr/bin/python3 -IBS - <<'ACTIVE'
"""+program+"""
ACTIVE
df -B1 --output=avail,iavail /home/thsxw
cut -d' ' -f1-3 /proc/loadavg
vmstat -n 1 4
date -Is
fi
"""
aux=(w/'settle3_c06.sh').read_text()
shell+=aux[aux.index("/usr/bin/python3 -IBS - <<'CAP'"):]
with (w/('resident_'+tag+'.sh')).open('xb') as f:f.write(shell.encode())
print(sha(shell.encode()))

