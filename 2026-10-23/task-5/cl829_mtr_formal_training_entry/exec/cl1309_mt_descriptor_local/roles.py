"""Local adapters to parent241.private_stage. No host bindings or issuer."""
from contextlib import contextmanager
from pathlib import Path
from cpu_origin import BASE,CONFIG,pack,sha,stable
from history import need,checked,ADAPTER
from parent241 import RUN,DEST,private_stage
from original import original
from descriptor_bridge import START
from private_io import BrokerIO,ModelIO,PairIO,ClosedIndex
import os

def input_paths(pin):
    s=pin['seed']
    return {'config':(BASE/CONFIG[int(s)]/('MTR_WOMD_S'+s+'_NAS.json'),pin['run_config_sha256']),
            'order':(BASE/'membership_v1'/('order_'+s+'.jsonl'),pin['order']),
            'membership':(BASE/'membership_v1/membership.jsonl',pin['membership'])}

class Role:
    def __init__(self,attested,step,pin):
        self.step=step
        self.pin=pin
        self.request,self.grant=attested.request,attested.grant
        need(sha(pack(pin))==self.request['pin'] and self.request['seed']==step.seed==int(pin['seed']))
        need(sha(pack(original(pin)))==self.request['source'])
        need(self.request['run']==RUN and self.request['role']==('pair' if step.role=='pair' else 'predict'))
        need(attested.check_namespace_and_grant(step) is True)
        self.binding=dict(run=RUN,seed=step.seed,grant=self.grant,origin=self.request['origin'],
                       pin=self.request['pin'],ego=self.request['ego'],roster=self.request['roster'],
                       sizes=attested.array_bytes)
    def authorized_exactly(self,run,host,root,step):
        return (run,host,root,step)==(RUN,'241',DEST,self.step)
    def require_training_role(self,name,pin):
        need(name==self.step.role and pin==self.pin)

class Reader(Role):
    def __init__(self,attested,step,pin):
        super().__init__(attested,step,pin)
        need(step.role in ('history','pair') and os.environ['CUDA_VISIBLE_DEVICES']=='')
        need(self.request['start']==START)
        self.rows=attested.snapshot_receipts
        need(type(self.rows) is dict and len(self.rows)==100)
        need(sha(pack(self.rows))==self.request['h5_index'])
        self.opened=set()
        self.material=set()
        origin=attested.origin_closure
        need(sha(pack(origin))==self.request['origin'] and origin['roster']==self.request['roster'])
        self.index=ClosedIndex(pin,origin,step.role=='history')
    def verified_index(self,run,pin):
        need(run==RUN and pin==self.pin)
        return self.index
    def training_bytes(self,field,identity):
        need(identity==self.pin['run_identity'] and field not in self.material)
        self.material.add(field)
        path,d=input_paths(self.pin)[field]
        need(path.resolve(strict=True)==path and os.statvfs(path).f_flag & os.ST_RDONLY)
        return checked(path.read_bytes(),d)
    @contextmanager
    def training_snapshot(self,row,role):
        import h5py
        rid=row['root_id']
        need(self.step.role==role and rid not in self.opened)
        self.opened.add(rid)
        proof=self.rows[rid]
        path=Path(row['train_mtr_241'])
        need(proof['path']==str(path) and len(proof['descriptor'])==5)
        need(path.resolve(strict=True)==path and os.statvfs(path).f_flag & os.ST_RDONLY)
        st=path.lstat()
        need((st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)==tuple(proof['descriptor']))
        need(proof['artifact']==row['artifact'] and proof['complete']==row['complete_sha'])
        need(proof['file_list']==row['file_list_sha'] and proof['origin']==self.request['origin'])
        with h5py.File(path,'r',driver='sec2') as source:
            fd=source.id.get_vfd_handle()
            need(stable(fd)==tuple(proof['descriptor']))
            yield source
            need(stable(fd)==tuple(proof['descriptor']))

class Broker(Reader,BrokerIO):
    def private_counts(self,rid,count,hits):
        need(rid in self.opened and 0<=hits<=count)

class Pair(Reader,PairIO):
    def prediction_closed(self,pin):
        return pin==self.pin and bool(self.request['prediction_close']) and bool(self.request['predictions'])

class Model(Role,ModelIO):
    def __init__(self,attested,step,pin):
        super().__init__(attested,step,pin)
        need(step.role=='predict' and os.environ['CUDA_VISIBLE_DEVICES']=='0')
        source=original(pin)
        self.checkpoint=Path(source['checkpoint'])
        self.sidecar=Path(source['sidecar'])
        need(self.sidecar.resolve(strict=True)==self.sidecar and os.statvfs(self.sidecar).f_flag & os.ST_RDONLY)
        need(self.checkpoint.is_absolute() and self.checkpoint.parent==BASE/'runs'/pin['run_identity']/'checkpoints')
        need(self.checkpoint.resolve(strict=True)==self.checkpoint and os.statvfs(self.checkpoint).f_flag & os.ST_RDONLY)
        self.loader=attested.training_model_loader
    @contextmanager
    def training_model(self,pin,adapter):
        need(self.pin==pin and adapter==ADAPTER)
        with self.loader(pin,self.checkpoint,self.sidecar) as (model,torch,live):
            ckpt=Path(live['checkpoint'])
            need(ckpt==self.checkpoint and ckpt.resolve(strict=True)==ckpt)
            need(ckpt.parent==BASE/'runs'/pin['run_identity']/'checkpoints')
            need(live['physical_device']=='241/GPU0' and live['tensor_receipt_verified'] is True)
            need(live['precision']=='highest' and live['epoch']==40 and live['adapter_sha256']==adapter)
            need(torch.cuda.device_count()==1 and torch.cuda.current_device()==0)
            yield model,torch,live

def dispatch(attested,step,pin,modules,tables):
    cls={'history':Broker,'predict':Model,'pair':Pair}[step.role]
    role=cls(attested,step,pin)
    return private_stage(step,role,modules,*tables)
