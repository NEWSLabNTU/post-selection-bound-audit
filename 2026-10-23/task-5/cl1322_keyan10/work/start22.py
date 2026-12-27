from c22 import *
import ast, re
from datetime import datetime, timedelta
fullcheck(P/'ISSUE_LOCAL_CL1322.md')
fullcheck(P/'REQUEST_CL1322_r3.md')
assert h(B/'independent22.txt')=='149ee6ed09ac055693d0dd181f573bc8337b85312f1767956d1aaa13424b7891'
linked=a22/'linked22'
man=linked/'package/MANIFEST.B1'
mh=h(man)
for k,v in json.loads(t(man)).items():assert h(man.parent/k)==v
fields={}
for item,file in [('pre','site22.sh'),('stage','stage.sh'),('plan','invoke.sh'),('issue','invoke.sh'),('ack','ack22.sh')]:
 f=rec/('cl1322_'+item+'07')
 s=t(f)
 assert h(linked/file) in s and s.strip().endswith('EXIT 0')
 fields[item]=s
 print(item,h(f))
plan=fields['plan'];issue=fields['issue'];ack=fields['ack']
assert h(B/'independent22.txt') in plan and mh in ack and mh in issue
name='DT-B1-CL1322-07-a01'
ticket,reg,binding=re.search(r'PLANNED '+name+' '+mh+r' (\w+) (\w+) (\w+)',plan).groups()
cmd,build=re.search(r'CMD (\w+) B2_BUILD (\w+)',plan).groups()
assert ticket in issue and ticket in ack and 'REQUESTED '+name in issue
assert 'expected outer cmd '+cmd+' issue_cmd '+cmd in ack
assert ack.count('live True parent and binding expect True True entered True')==2
assert ack.count('build expected '+build+' observed '+build+' expected calls 0 observed 0')==2
assert ack.count('expected absent while running present False')==4
assert 'early exit' not in ack and '2 initial spawn expected False observed False' in ack
at,started=re.search(r'start (\S+) expect True True live True sha (\w+)',ack).groups()
for v in (mh,reg,binding,started,ticket):assert v in t(P/'b3/anchors22.py')
print('BOUND',ticket,reg,binding,cmd,started,build)
d0,d1,n=map(int,re.search(r'FREE \[(\d+), (\d+)\] SPLIT False USED \[0, (\d+)\]',plan).groups())
assert n==8896417792
print('PLAN 07 site D0/D1 free',d0,d1,'margin after 15 GB + 2 GB + .512 GB + 07',d1-n-17512000000)
print('08 D1-only threshold incl 17 GB and .512 GB',19296333824+17512000000)
print('08 conditional margins at same free, original split illustrative only, 07 full .512 GB used, no further competition',d0-32512000000-8948588544,d1-n-512000000-17512000000-10347745280)
for key,n in [('07',1521051),('08',3299254)]:
 secs=n/(1778203-87958)*10872
 print('PROXY only',key,secs, datetime.fromisoformat(at)+timedelta(seconds=secs) if key=='07' else 'after actual launch')
print('MTR 241 cumulative and recent 200 from #9676')
s=t(src/'9676_10.4.42.241/stdout.txt')
marks={int(m[1]):(int(m[2]),int(m[3])) for m in re.finditer(r'mark (\d+) (\d+) (\d+)',s)}
for i in (2980,4128):
 speed=(marks[4328][1]-marks[i][1])*1e9/(marks[4328][0]-marks[i][0])
 print(i,speed,'remaining hours before 2h illustrative allowance',(3150786-2359263)/speed/3600)
j=Path.home()/'.codex/automations/08f0552a-a2d7-42bb-87de-e4abfab23a50/automation.toml'
for l in ('name = "DenseTNT 07 收货和 08 接续"','status = "ACTIVE"','COUNT=1;BYHOUR=2;BYMINUTE=44;BYSECOND=0','不按旧计划发 B3'):
 assert l in t(j)
 print(l)
print('one handoff config',h(j))
for f in (P/'b3').glob('*.py'):
 ast.parse(t(f),feature_version=(3,10));print('draft AST',f.name,h(f))
print('START ONLY - no scientific result or completion')
