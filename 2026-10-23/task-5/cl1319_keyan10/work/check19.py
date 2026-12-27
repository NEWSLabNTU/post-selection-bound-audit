from c19 import *
import ast,difflib
from datetime import datetime
D=dd/'cl1319_dense'
L=T/'cl1319_hp_origin'
print(datetime.now().astimezone().isoformat())
for f in (F,q(52),q(1),L/'STATUS_CL1319_r2.md',D/'DELTA_CL1319_DENSE_r2.md'):
    fullcheck(f)
def verify(index,root,n):
    entries=t(index).splitlines()
    assert len(entries)==n
    for row in entries:
        pin,k=row.split("  ",1)
        assert h(root/k)==pin,k
    print('matched',len(entries),index.name,h(index))
verify(dt18/'AB.sha256',dt18/'AB',28)
verify(P/'K6_final2.sha256',T,24)
for f in (P/'k6r2').glob('*.py'): ast.parse(t(f),feature_version=(3,10))
print('source syntax only')
for a,b in ((D/'AB_inputs19_r2.py','1a9140b52bc147f1d99b66e8d879b9750ad9a219143d504c47bd166385dc43c4'),
            (D/'C.sha256','6172e786d5d8128fa3c395d4a9dba481bc69cd2e5e8e3827505b4824ad660a44'),
            (P/'B3_PLAN.txt','6be6c02de0f3e1036f3feb5e1c33168160f970cfb282dbb38a8788261e91c988'),
            (L/'binding/HOLDER_BINDING.json','b3ed5084601a5903b5169af75b07da6b3de15548efba6ca92c9f1115fb2117b5'),
            (T/'cl1319_wf_main/RECEIPT_CL1319.json','d7e88a22f4b90a221cbc488e88d598b86ebb9813bea29caf82b99a4a9a8641d8'),
            (mt/'cl1319_mt/records/interval.txt','ed3e68778319697a1de1df723ec98a076eb9dc556b233317ddd6cfaf4dd2a905')):
    assert h(a)==b,a
    print(a.name,b)
for n,e in j(L/'binding/HOLDER_BINDING.json')['modules'].items():
    assert h(T/e['path'])==e['sha256']
for row in t(q(26)).splitlines():
    d,k,f=row.split('\t')
    assert h(T/f)==d
print('WF',len(t(q(26)).splitlines()),'HP',j(L/'binding/HOLDER_BINDING.json')['fd_floors'])
for n,a,b,d in [(0,47136571392,10546835456,57357765632),(1,41011146752,11772997632,46555235840)]:
    print('disk',n,'batch',a+b-d,'start',a+b-d+512000000)
print('NAS',16203533991936-51420000000-1000000000-10**12,'bank',3*3299254*367*8)
print('No candidate executed')
