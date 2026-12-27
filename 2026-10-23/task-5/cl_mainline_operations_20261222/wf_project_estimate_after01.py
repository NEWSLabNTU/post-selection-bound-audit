"""Desk estimates from the approved engineering proxy and authenticated administrative counts only."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
from decimal import Decimal
import json,hashlib,sys
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
root=Path(__file__).resolve().parents[1]
def read(p,h):
    raw=(root/p).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    return raw
A="cl1330_keyan10/wf/approval22/"
B="wayformer_posttraining_ports/policy31/cl1206_7b/"
p=json.loads(read(A+"preflight13/project_pc02/issue_WF7B241_PROJECT_A01/accepted.json","40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801"))
h=read(B+"REPORT_CL1206_FIRST_r3.md","f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4").decode().splitlines()[31]
k=read(B+"REPORT_CL1206_GATE_SUPPLEMENT_r2.md","ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1").decode().splitlines()[60]
e=p['receipt']; pin=e['checked']['project_pin']
assert e['wait_rc']==0 and e['checked']['pass'] is True and p['send_history_permit'] is p['truth_join'] is False
assert pin['windows']==4817 and pin['actions']==4975485 and p['order']=='b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e'
assert all(term in h for term in ['4,235,606','7,226','512','20 percent','117,990,429,221','91,819,466,868'])
assert '9,041,428,770' in k and '127,031,857,991' in k
def stamp(ns):
    s,rem=divmod(ns,10**9)
    return datetime.fromtimestamp(s,timezone(timedelta(hours=8))).strftime('%Y-%m-%d %H:%M:%S')+'.'+str(rem).zfill(9)
b=e['began']['began_ns']; f=e['ended_ns']
print('Taipei station start',stamp(b),'end',stamp(f),'elapsed_ns',f-b)
print('samples',e['samples'],'increase B',e['increase']['allocated'],'inode',e['increase']['inodes'],'raw peak B',e['peak']['allocated'])
print('windows',pin['windows'],'actions',pin['actions'],'manifest members by design',pin['windows']+1)
unit=(6*60*5+6)*4+2
assert unit==7226
def budget(actions,seeds):
    payload=actions*unit*seeds
    base=payload+actions*512*seeds
    return payload,(base*6+4)//5
old=(2563170*4817+2914)//2915
assert old==4235606 and budget(old,3)==(91819466868,117990429221)
print('past actions',old,'net and projected',*budget(old,3))
n=pin['actions']
print('delta actions',n-old,'increase percent',Decimal(n-old)*100/old)
for t in (1,3):
    x,y=budget(n,t)
    assert y==x+(n*512*t)+(x+n*512*t+4)//5
    print('seeds',t,'net B',x,'planned B',y)
print('three planned plus old history proxy B',budget(n,3)[1]+9041428770,'each receiving volume if all coexist')
print('future S3 temporary arrays only B',n*3*1464)
print('No live space measurement, phase authorization, or inference. No new label or research access.')
