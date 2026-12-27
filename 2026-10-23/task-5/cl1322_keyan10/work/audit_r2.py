from c22 import *
from boundary import full,old,missing,rows,require,budget
import re
v=dd/'cl1148_ctrain/ref_dense/run03/densetnt/formal'
p=Path.home()/'.codex/automations/08f0552a-a2d7-42bb-87de-e4abfab23a50/automation.toml'
for l in ('id = "'+p.parent.name+'"','status = "PAUSED"','name = "DenseTNT 一次性交接 B3 和 B4"'):
 require(l in t(p).splitlines());print(l)
print('local config SHA256',h(p))
for n,d in j(r/'sources.json').items():
 if n.endswith(('.py','.yaml')):require(h(v.parent.parent/n)==d)
print('pinned Python/YAML sources match; no current binary evidence inferred')
f=rec/'cl1322_break01'
require(h(f)=='09b39975a96b20933b4135a204809f4e02cfd836933297a9c50fe8ccd3a1e593')
for key in ('PID_UNIQUE_STOP True','UNIQUE07 True','SAME_WAVE_PLACEMENT True','missing 0 wrong_size 0 unsafe 0 orphan_count 1 orphan_first [[1, 3151, 7756315]] unexpected 0'):
 require(key in t(f))
for i in (0,1):
 n=rows[i+2][0]
 require('ORDER 20261007.%d lines %d malformed 0 tail_bytes 0'%(i,n) in t(f))
 line=next(s for s in t(f).splitlines() if s.startswith('LANE %d prefix True'%i))
 first,device,raw,left,actions=map(int,re.findall('[0-9]+',line.split('disk_bytes ')[1]))
 require((left,actions)==tuple(a-b for a,b in zip(rows[i][:2],rows[i+2][:2])))
 require(raw%5845==0)
 print(line, 'rows',raw//5845)
written,rem=divmod(7756315,5845)
require(rem==0 and written==1327 and (written+1+rows[2][1])%256==0)
print('3151 post-predict check call',written+1+rows[2][1], 'repeated up to',written+1,'not yet predicted',1334-written-1)
extra=10410819584-sum(old[2:])-((7756315+4095)//4096)*4096
print('Physical allocation minus modeled 4 KiB-rounded sizes across 3050 files',extra)
print('Cannot attribute to a specific file. No credit for orphan. Physical availability is measured net.')
q=rec/'cl1322_final01'
require(h(q)=='3b2aed4bd0f42f2f0d6fd613feba2c6b36fdb4bfe51fbaf47b06b427d157d481')
print('allocated released on D0',173719552+778612736+215080960)
def place(free,tag):
 a,b=free;budget(tag,free)
 u=sum(missing[2:]);w=sum(full[2:]); floor=15000000000; aux=512000000
 print('D1 only. D0 read-only policy pending. First 07 floor+aux+payload',floor+aux+u,'margin',b-floor-aux-u)
 print('D1 08 on fresh post-07 reading: minimum',floor+aux+w,'plus competition and uncovered overhead')
 print('07 + 08 baseline with one shared allowance',floor+aux+u+w, 'shortfall',floor+aux+u+w-b)
 print('07 + 08 for separate allowances',floor+2*aux+u+w, 'shortfall',floor+2*aux+u+w-b)
 print('Only if authorized: offloading all new 07 after 07 acceptance would give margin',b-floor-2*aux-w,'before unbudgeted costs. No compression credit.')
place((27772563456,33193840640),'23:40:34')
for key,n in [('07',missing[1]),('08',full[1])]:
 secs=n/(old[1]-87958)*(3*3600+72)
 print(key,'proxy wall hours at 20:32:04 to 23:33:16',round(secs/3600,3),'GPU hours',round(2*secs/3600,3))
