"""PC-only. Artificial administrative records, no site receipt or numerical table."""
from pathlib import Path
from copy import deepcopy
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import receive07 as receiver

jobs,pairs,w,cfg,pins = receiver.roles()
digest=lambda text:receiver.sha(text.encode())
issue='PC-SYNTHETIC-ONLY'
ledgers={n:digest(n) for n in jobs}
base={}
for n,(h,j) in jobs.items():
    model=dict(seed=20261007,checkpoint_sha256=w['weights_sha256'],checkpoint_epoch=40,run_id=w['run_id'],
               weights_spec_sha256=pins[1],a1_eval_config_sha256=pins[2],formal_config_sha256=pins[3],
               intention_points_sha256=cfg['mtr']['anchors']['sha256'],
               required_process_env=cfg['fields']['required_process_env']['value'],torch='2.11.0+cu128')
    flags=dict(mode='real',device_name='NVIDIA GeForce RTX 4090',matmul_precision='highest',
               deterministic_algorithms=False,cudnn_benchmark=False)
    base['HEAD',n]=dict(job_sha256=h,scientific_ledger=False,ledger_jsonl_sha256=ledgers[n],
                        cache_header_sha256=j['windows_jsonl_sha256'],kind=j['kind'],packing=j['packing'],
                        order=j.get('order'),batch_size=j['batch'],strict_determinism=False,
                        flags=flags,model=model,code={receiver.ROLE:pins[0]})
    base['RESULT',n]=dict(job=n,job_sha256=h,program_sha256=pins[0],complete=True,
                          header_sha256=digest('HEAD'+n),ledger_jsonl_sha256=ledgers[n],
                          kept_from_before=0,labels_read=False)
def parent(n):
    j=jobs[n][1]
    return dict(dir=j['out'],ledger=ledgers[n],strict=False,order=j['order'],batch=j['batch'],device=j['gpu_name'])
for k,(kind,x,y) in pairs.items():
    c=dict(pair=k,comparable=True)
    if kind=='pair':
        c.update(a=parent(x),b=parent(y))
    else:
        c.update(ledger=ledgers[x],strict=False,comparison_tags=sorted(receiver.TAGS))
    base['CMP',k]=c

def pack(b):
    rows=[]
    pins_by_slot={}
    for (kind,n),v in b.items():
        h=digest(kind+n)
        pins_by_slot[kind,n]=dict(issue=issue,file_sha256=h,projection_sha256=receiver.projection_sha(v),
                                  exit=0,program_sha256=pins[13 if kind=='CMP' else 0])
        rows.append((issue,kind,n,h,v))
    return dict(number=issue,roles_sha256=receiver.PIN,attested=pins_by_slot),rows

class Slot:
    def __init__(self):
        self.used=set()
    def reserve(self,n):
        if n in self.used:
            return False
        self.used.add(n)
        return True

def reject(reason,meta,records,slot=None):
    try:
        receiver.accept(meta,records,(slot or Slot()).reserve)
    except ValueError:
        print('REJECT',reason)
    else:
        raise AssertionError(reason)

ticket,rows=pack(base)
slot=Slot()
assert receiver.accept(ticket,rows,slot.reserve)==dict(issue=issue,jobs=7,comparisons=4,identity_only=True)
print('PASS synthetic 7 RESULT + 7 HEAD + 4 CMP, identity only')
reject('reused issue',ticket,rows,slot)
reject('other issue',ticket,[('other',*rows[0][1:])]+rows[1:])
for kind in ('HEAD','RESULT','CMP'):
    row=next(r for r in rows if r[1]==kind)
    reject('duplicate '+kind,ticket,rows+[row])
    reject('missing '+kind,ticket,[r for r in rows if r is not row])
n=next(iter(jobs))
for key,field,val in [('flags','matmul_precision','medium'),('model','seed',20261008),
                      ('model','checkpoint_sha256',digest('wrong')),('model','run_id','other'),
                      ('model','a1_eval_config_sha256',digest('old A1')),('model','weights_spec_sha256',digest('old weights')),
                      ('model','formal_config_sha256',digest('other config'))]:
    b=deepcopy(base)
    b['HEAD',n][key][field]=val
    reject(field,*pack(b))
for field in ('header_sha256','program_sha256','job_sha256'):
    b=deepcopy(base)
    b['RESULT',n][field]=digest('other')
    reject(field,*pack(b))
for k in pairs:
    b=deepcopy(base)
    c=b['CMP',k]
    if k=='K7':
        c['ledger']=digest('other')
    else:
        c['a'],c['b']=c['b'],c['a']
    reject('wrong parents '+k,*pack(b))
print('Synthetic only. Original attestation and durable one-use reservation not tested.')
