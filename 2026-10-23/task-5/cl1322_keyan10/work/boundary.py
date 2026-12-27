from c22 import *
import json, re
from decimal import Decimal
z=rec/'cl1322_terminal01'
def require(v):
 if not v: raise RuntimeError('evidence mismatch')
require(h(r/'MANIFEST.B1')=='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03')
require(all(h(r/n)==d for n,d in j(r/'MANIFEST.B1').items()))
require(h(z)=='e57ed9be102358169cb26442527e25d64992ee6f640544ff54577f345e430cee')
s=t(z)
for key in ('STOP True','YIELD False','complete False','OUTER_RC 1','20261007.2 spawn entered actual end exit 0 0 0 0 0'):
 require(key in s)
for lane in range(3):
 require('20261006.%d/exit rc 0'%lane in s)
 require('20261008.%d spawn entered actual end exit 0 0 0 0 0'%lane in s)
for lane in range(2):
 require('20261007.%d/exit rc 1'%lane in s)
 require('20261007.%d spawn entered actual end exit 1 1 1 0 1'%lane in s)
raw=re.findall(r'(?m)^2026100([67])\.([01])/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=0$',s)
require([i+j for i,j,*_ in raw]==['60','61','70','71'])
rows=[tuple(map(int,x[2:])) for x in raw]
full=tuple(map(sum,zip(*rows[:2])))
old=tuple(map(sum,zip(*rows[2:])))
require(full==(5858,3299254,8948588544,10347745280))
missing=tuple(a-b for a,b in zip(full,old))
print('ADMIN ONLY. Columns: windows, actions, D0, D1 allocated at original placement, 4096 block')
print('06 baseline',full,'07 logged candidates',old,'complement if admitted',missing)
for i in range(2):
 print('07 lane',i,'logged',rows[2+i],'complement',tuple(a-b for a,b in zip(rows[i],rows[i+2])))
print('Provisional full60 payload old/missing',old[1]*5845,missing[1]*5845)
print('Window/action progress percent',*[round(old[k]*100/full[k],4) for k in [0,1]])
print('Physical amount for entire new 07 remainder, then 08, unchanged blocks',sum(missing[2:]),sum(full[2:]))
def budget(tag,free):
 print(tag,'D0/D1 free',free)
 floor=(30_000_000_000,15_000_000_000)
 for label,asked in [('floor only',(0,0)),('07 original',missing[2:]),('07 all remaining on D1',(0,sum(missing[2:]))),('07+08 original',tuple(a+b for a,b in zip(missing[2:],full[2:])))]:
    margin=tuple(f-l-q-(0 if label=='floor only' else 512000000) for f,l,q in zip(free,floor,asked))
    print(label,margin,'combined',sum(margin))
 print('Assumes intact receipts, no new competition, same blocks, two 512 MB allowances, no other new overhead. No runtime approval.')
budget('at STOP snapshot',tuple(map(int,re.findall(r'(?m)^/dev/\S+\s+(\d+)\s+/',s))))
