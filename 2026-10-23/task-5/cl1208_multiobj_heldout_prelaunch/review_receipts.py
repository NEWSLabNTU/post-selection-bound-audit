from pathlib import Path
from hashlib import sha256
import json,ast,re
p=Path('cl1005_multi_object_autobot_dev/heldout_port').resolve()
r=p/'records'
def digest(x):return sha256(x.read_bytes()).hexdigest()
def lines(x):return x.read_text(encoding='utf-8-sig').splitlines()
s=lines(r/'REH_STATUS.txt')
rows=lines(p/'SHA256_CL1183_PREP.txt')
seen=set()
for i,row in enumerate(rows):
 h,path=row.split(None,1)
 assert path not in seen
 seen.add(path)
 if i<5:
  b,rel=s[i].split()
  assert h==b and path=='241:/home/thsxw/cl131/cl1005_multiobj/heldout/'+rel
  if i:assert digest(p/'code'/rel.replace('launch/','launch_gen/'))==h
 else:
  a=Path(path).resolve()
  assert a.is_relative_to(p) and (a.suffix in ('.py','.sh','.txt','.md','.diff','.json') or a.is_relative_to(r/'logtry'))
  assert digest(a)==h, a
print('unique manifest matched',len(seen),'local',len(rows)-5,'remote via REH_STATUS 5 of which source equality 4')
assert s.count('EVIDENCE COMPLETE')==10
assert [int(re.search(r'"label_openings": (\d+)',x)[1]) for x in s if '"label_openings":' in x]==[0]*5+[1]*5
assert json.loads((r/'SUMMARY_a1.json').read_text())['all_checks_pass']
assert any('Q-4 pass True skipped 0' in x for x in lines(r/'P2_WAIT.txt'))
assert 'preflight rc=0' in lines(r/'P2B.txt')
assert 'PASS real log unchanged 1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e' in lines(r/'LOG_CASES.txt')
q=lines(r/'Q10_DUAL.txt')
hits=[x for x in q if x.startswith('HIT ')]
assert hits==['HIT reh/'+n+'/root/RESULTS_DESCRIPTIVE.json file 101582 digit digit' for n in ('a2','e3')]
print(*hits,sep='\n')
pl=[x for x in q if x.startswith('PLANTED ')]
assert len(pl)==3 and all(x.endswith(' 86 86') for x in pl)
d={}
for line in q:
 m=re.fullmatch(r'(\w+) (check_run(?:_2)?.py) (\d+) (\{.*\})',line)
 if not m:continue
 n,a,rc,obj=m.groups()
 o=json.loads(obj)
 failure=n in ('a2','e3') and a=='check_run.py'
 assert int(rc)==4*failure and o['pass']==(not failure)
 assert [k for k,v in o['results'].items() if v!=True]==(['Q-10 no name in the run folder'] if failure else [])
 if failure:assert o['info']['names']['date']==1
 d[n,a]=o
assert len(d)==12
for n,rc in zip(('a2','b2','c2','d2','e3'),(0,4,4,4,0)):
 o=d[n,'check_run_2.py']
 f=o['info']['final']
 assert (f['exit_code'],f['label_openings'],f['windows_read'],f['main_sealed'])==(rc,1,4817,n!='b2')
 assert n+' main exists '+str(n!='b2') in q
 ev=ast.literal_eval(next(x[3:] for x in q if x.startswith(n+' [{')))
 assert ev[0]['fields']==24 and ev[0]['different']==(['N6-C-med / 20261007 / point'] if n=='b2' else [])
 if n=='d2': assert list(ev[1]['identical'].values())==[False]*3
 if n=='e3': assert o['results']['descriptive tables equal to those of the good run'] and f['child_failures']==1
 print(n,rc,f['stage'],f['category'],f['main_sealed'],f['child_failures'])
c=lines(r/'SSH_COPY_CHECK2.txt')
for x in c:
 if x.startswith('check_run'):assert not any(ast.literal_eval(x.split(None,1)[1]).values())
print('copy digests',len([x for x in c if re.search(r' [a-f0-9]{64}$',x)]))
u=p/'code/launch_gen'
v=p/'code/launch_gen2'
for x in ('ho_evidence.py','ho_start_common.sh'):assert digest(u/x)==digest(v/x)
a,b=lines(u/'call_formal.sh'),lines(v/'call_a2.sh')
assert len(a)==len(b) and [i+1 for i,t in enumerate(zip(a,b)) if t[0]!=t[1]]==[5,6,7,8]
assert any(x.startswith(a[6].split('=')[1]+'  ') for x in lines(r/'P2B.txt'))
print('PASS on receipts only. No open of data, formal outputs or access log.')
