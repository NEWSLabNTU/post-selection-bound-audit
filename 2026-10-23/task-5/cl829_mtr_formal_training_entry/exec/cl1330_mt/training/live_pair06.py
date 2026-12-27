"""PC only generates original administrative handoff for a signed p07 or p08."""
import sys,hashlib
from pathlib import Path
w=Path(__file__).resolve().parent
tag,grant=sys.argv[1:]
assert tag=='c06'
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
stage=root/('202610'+tag[1:]+'_pair')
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
 assert q['run']=='MT-CL1308-a02' and q['seed']==int('202610'+tag[1:]) and q['role']=='pair'
 assert msg['grant']==digest((json.dumps(dict(request=q,release=bind),sort_keys=True,separators=(',',':'))+'\n').encode())
 assert not any(os.path.lexists(f) for f in (stage/'HOLD.json',stage/'EXIT.json',root/(tag+'.exit')))
 return digest(x)
def worker():
 token=ticket()
 a,b=own()
 row=smi('gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu')
 assert row.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, ')
 apps=smi('compute-apps=pid,used_gpu_memory').splitlines()
 assert not any(int(line.split(',')[0]) in b for line in apps)
 leaves=[i for i in b if not (Path('/proc')/str(i)/'task'/str(i)/'children').read_text().strip()]
 pid,=leaves
 tick=b[pid];mib=0
 print('GPU',row,'count',len(apps))
 print(tag+'_pane',a,'worker',pid,'tick',tick,'used_mib',mib)
 r=Path('/proc')/str(pid)
 def identity():
  st=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
  assert r.stat().st_uid==UID and st[0] not in (b'Z',b'X') and int(st[19])==tick
 def rss():
  identity()
  fields={}
  for l in (r/'status').read_text().splitlines():
   k,_,s=l.partition(':')
   if k in ('RssAnon','VmSwap'):
    v,u=s.split()
    assert k not in fields and v.isdigit() and u=='kB'
    fields[k]=int(v)*1024
  identity()
  return fields['RssAnon'],fields['VmSwap']
 first,s1=rss()
 c=credit30(p)
 print("bank_only",credit30(dict(p,credit_anon=False)))
 ram=available30()
 last,s2=rss()
 x,y=own()
 assert x==a and y[pid]==tick and ticket()==token
 own_credit=min(first,last,8*2**30) if not(s1 or s2) else 0
 print('start',token,'RssAnon',first,last,'VmSwap',s1,s2,'credited_once',own_credit)
 after=ram+c-102*2**30
 print('epoch',time.time(),'ram',ram,'k6',c,'after8',after,'current_only',after+own_credit)
print('p07 grant, stage, exit',*[os.path.lexists(root/x) for x in ['20261007_predict.grant.json','20261007_predict','p07.exit']])
try:worker()
except (KeyError,OSError,ValueError,AssertionError,subprocess.SubprocessError):print('NO_CREDIT',available30(),credit30(p))
""".replace('TAG',tag).replace('GRANT',grant)
program=guard+budget+tail
compile(program,'admin','exec')
shell=stage+"""if echo "$state" | grep -q PENDING;then
/usr/bin/python3 -IBS - <<'ACTIVE'
"""+program+"""
ACTIVE
df -B1 --output=avail,iavail /home/thsxw
ulimit -n
cut -d' ' -f1-3 /proc/loadavg
vmstat 1 2
date -Is
fi
"""
with (w/('active_'+tag+'.sh')).open('xb') as f:f.write(shell.encode())
print(sha(shell.encode()))

