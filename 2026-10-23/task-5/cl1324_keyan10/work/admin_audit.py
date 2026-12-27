from c24 import *
import hashlib
d=dd/'cl1324_dense'
src=T/'cl131_post_seed2_tools/phase_b/ssh_log'
def ident(o):return hashlib.sha256(json.dumps(o,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def log(n):
 p=src/(str(n)+'_10.4.42.241')
 m=json.loads(t(p/'meta.json'))
 assert m['rc']==int(n==9690) and h(p/'stdout.txt')==m['stdout_sha256']
 return p/'stdout.txt'
z=json.loads(t(d/'r3accept241.json'))
out=[]
both={}
for f in (dd/'n0_entry/records/cl1324_r3close',log(9689)):
 a=json.loads(t(f).split('ADMIN24 ')[1].splitlines()[0])
 r=a['role']; x=a['receipt']; both[r]=x; v=z['records'][r]
 assert ident(x)==a['pin']==z['pins'][r]
 out.append(f'{r} {h(f)} {a["pin"]}')
 assert x['exit']['rc']==x['end']['child_exit']==0 and x['end']['eof'] is True and x['end']['hold'] is x['exit']['hold'] is False
 for k in ('end','exit'):
  out.append(f"{k}.when submitted-minus-original ns {v[k]['when']-x[k]['when']}")
  v[k]['when']=x[k]['when']
 assert ident(v)==a['pin']
s,i=(both['B3-'+r]['end']['result'] for r in ['source','intake'])
for k in ('20261006','20261007','20261008'):
 v=s['transport'][k];u=i['transport'][k]
 assert v['ack']==u['ack']==s['acks'][k]==i['acks'][k]
 for name in ['drive','channel','ciphertext']:assert v[name]==u[name]
 out.append(f"{k} ACK {v['ack']} joint_drive {v['drive']}")
fault=t(log(9690)).split('HOLD ')[1].splitlines()[0]
assert json.loads(fault)['frames'][-2]==['driver.py','process',116]
doc=dict(kit=json.loads(t(d/'KIT24.json')),extra=json.loads(t(d/'r3/delta.json')),fault=hashlib.sha256(fault.encode()).hexdigest(),records=both,pins=z['pins'],failed_request=h(d/'r3accept241.sh'))
assert ident(doc)=='4ae15c0cb8f8eef34c65d5bb750bc8ee222978c159bdc615af28f6aa0ef9cda3'
out.append('Independent administrative evidence match only. No production, record correction or acceptance. Input '+ident(doc))
print(*out,sep='\n')
with (B/'admin_audit.txt').open('x') as a:a.write('\n'.join(out)+'\n')
