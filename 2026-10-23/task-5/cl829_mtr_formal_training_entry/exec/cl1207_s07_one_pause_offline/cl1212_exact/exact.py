"""CL1212 read-only comparison. No setters, sampler iteration or random draws."""
import hashlib
import random
import struct
import numpy as np
import torch

ORDER07 = '025974fdc0a290d736e583489191d48d83c9dc4307f547903473c97ca1143208'

class Mismatch(ValueError):
    pass

def need(condition, key):
    if not condition:
        raise Mismatch(key)

def fingerprint(value):
    h = hashlib.sha256()
    def put(raw):
        h.update(len(raw).to_bytes(8, 'big'))
        h.update(raw)
    def visit(item):
        if torch.is_tensor(item):
            put(b'tensor')
            put(str((item.dtype, tuple(item.shape))).encode())
            put(item.detach().cpu().contiguous().reshape(-1).view(torch.uint8).numpy().tobytes())
        elif isinstance(item, np.ndarray):
            need(not item.dtype.hasobject, 'object array')
            put(b'array')
            put(str((item.dtype.str, item.shape)).encode())
            put(item.tobytes())
        elif isinstance(item, dict):
            put(b'dict')
            put(str(len(item)).encode())
            for k in sorted(item, key=repr):
                visit(k)
                visit(item[k])
        elif isinstance(item, (list,tuple)):
            put(type(item).__name__.encode())
            put(str(len(item)).encode())
            for element in item:
                visit(element)
        elif type(item) is float:
            put(b'float')
            put(struct.pack('>d',item))
        elif type(item) in (bool,int,str,bytes,type(None)):
            put(type(item).__name__.encode())
            put(repr(item).encode())
        else:
            raise Mismatch('unsupported state type '+str(type(item)))
    visit(value)
    return h.hexdigest()

def rng_snapshot(cuda_states):
    return dict(python=random.getstate(),numpy=np.random.get_state(),
                torch=torch.get_rng_state(),cuda=cuda_states)

def read_visible_cuda():
    # Production hook only, after the trainer restored already initialized devices.
    need(torch.cuda.is_initialized(), 'CUDA not initialized')
    return [torch.cuda.get_rng_state(i) for i in range(torch.cuda.device_count())]

def components(weights, groups, slots, layout, scheduler, step, epoch, precision, scaler):
    need(weights and groups and slots and scheduler, 'missing state')
    result={'model/'+k:fingerprint(v) for k,v in weights.items()}
    need(len(groups)==len(layout),'group count')
    assigned=set()
    for i,(group,names) in enumerate(zip(groups,layout)):
        ids=group['params']
        need(len(ids)==len(names) and names,'group layout')
        result['group/'+str(i)]=fingerprint((tuple(names),{k:v for k,v in group.items() if k not in ('params','lr')}))
        result['lr/'+str(i)]=fingerprint(group['lr'])
        for key,name in zip(ids,names):
            need(name in weights and key not in assigned and key in slots,'missing slot/'+name)
            assigned.add(key)
            slot=slots[key]
            need({'step','exp_avg','exp_avg_sq'} <= slot.keys(),'missing slot/'+name)
            for field,value in slot.items():
                result['slot/'+name+'/'+field]=fingerprint(value)
    need(assigned==set(slots),'unmapped slot')
    need('last_epoch' in scheduler and '_step_count' in scheduler,'schedule fields')
    result['scheduler']=fingerprint(scheduler)
    result['progress']=fingerprint((epoch,step))
    if precision=='32-true':
        need(scaler is None,'AMP')
    else:
        need(precision=='16-mixed' and scaler and 'scale' in scaler and '_growth_tracker' in scaler,'AMP')
    result['AMP']=fingerprint((precision,scaler))
    return result

class Exact:
    def __init__(self,path,expected_sha,layout,manifest,epoch,step,visible,precision='32-true'):
        with open(path,'rb') as stream:
            h=hashlib.sha256()
            for chunk in iter(lambda:stream.read(1048576),b''):
                h.update(chunk)
            need(h.hexdigest()==expected_sha,'checkpoint SHA')
            stream.seek(0)
            ck=torch.load(stream,map_location='cpu',weights_only=False)
        meta=ck['cl89_meta']
        need(meta['manifest_sha256']==manifest and len(manifest)==64 and meta['seed']==20261007
             and meta['epoch_completed']==epoch and meta['at_epoch_boundary'] is True
             and meta['global_step']==ck['global_step']==step and 0<epoch<40,'parent')
        self.epoch=epoch
        self.manifest=manifest
        self.visible=visible
        self.layout=tuple(tuple(g) for g in layout)
        flat=[name for group in self.layout for name in group]
        need(len(flat)==len(set(flat)),'duplicate parameter')
        opt,=ck['optimizer_states']
        schedule,=ck['lr_schedulers']
        need(meta['lr_hex']==[float(g['lr']).hex() for g in opt['param_groups']]
             and meta['scheduler_last_epoch']==[schedule['last_epoch']]==[epoch],'schedule metadata')
        self.expected=components(ck['state_dict'],opt['param_groups'],opt['state'],self.layout,
                                 schedule,step,epoch,precision,ck.get('native_amp_scaling_state'))
        if precision=='32-true':
            need(not any('amp' in k.lower() and 'scal' in k.lower() and ck[k] is not None for k in ck),'AMP')
        rng=ck['cl89_rng']
        for key in ('python','numpy','torch','loader_generator'):
            need(key in rng and rng[key] is not None,key)
            self.expected[key]=fingerprint(rng[key])
        need(len(rng['cuda'])==visible and visible>0,'CUDA count')
        for i,value in enumerate(rng['cuda']):
            need(value.dtype==torch.uint8 and value.numel()>0,'CUDA bytes')
            self.expected['cuda/'+str(i)]=fingerprint(value)
        self.actual={}

    def match(self,key,value):
        self.actual[key]=value
        need(key in self.expected and self.expected[key]==value,key)

    def loader(self,generator):
        self.match('loader_generator',fingerprint(generator.get_state()))

    def global_rng(self,cuda_states):
        need(len(cuda_states)==self.visible,'CUDA count')
        current=rng_snapshot(cuda_states)
        for key in ('python','numpy','torch'):
            self.match(key,fingerprint(current[key]))
        for i,value in enumerate(cuda_states):
            self.match('cuda/'+str(i),fingerprint(value))

    def live(self,model,optimizer,scheduler,step,epoch,precision,scaler):
        need(type(optimizer) is torch.optim.AdamW and type(scheduler) is torch.optim.lr_scheduler.LambdaLR
             and scheduler.optimizer is optimizer,'optimizer')
        params=dict(model.named_parameters())
        names={id(v):k for k,v in params.items()}
        layout=tuple(tuple(names[id(p)] for p in group['params']) for group in optimizer.param_groups)
        need(layout==self.layout,'group order')
        weights={**params,**dict(model.named_buffers())}
        # Use live parameter objects as slot keys. No lookup into a missing defaultdict key.
        current=components(weights,optimizer.param_groups,optimizer.state,layout,scheduler.state_dict(),
                           step,epoch,precision,None if scaler is None else scaler.state_dict())
        for key,value in current.items():
            self.match(key,value)
        need(self.expected.keys()==self.actual.keys(),'missing component')
        return {'checkpoint':dict(self.expected),'restored':dict(self.actual)}

    def prefix(self,loader,epoch,batch_idx,first_ids,manifest,order_sha,frozen_keys):
        need(self.expected==self.actual,'state incomplete')
        need(type(epoch) is int and epoch==self.epoch+1 and type(batch_idx) is int and batch_idx==0,'epoch')
        need(manifest==self.manifest and order_sha==ORDER07,'manifest')
        need(type(loader.sampler) is torch.utils.data.SequentialSampler and
             type(loader.batch_sampler) is torch.utils.data.BatchSampler and
             loader.batch_sampler.sampler is loader.sampler and loader.sampler.data_source is loader.dataset
             and loader.batch_size==loader.batch_sampler.batch_size==64 and not loader.drop_last
             and not loader.batch_sampler.drop_last,'sampler')
        dataset=loader.dataset.dataset
        need(len(frozen_keys)==320 and len(dataset.data_loaded_keys)>=320
             and len(dataset.identity_rows)>=320,'prefix length')
        for i,expected in enumerate(frozen_keys):
            row=dataset.identity_rows[i]
            need(len(expected)==2 and all(isinstance(v,str) and v for v in expected)
                 and tuple(expected)==dataset.data_loaded_keys[i]==(row['root_id'],row['record_key']),'key/'+str(i))
        need(type(first_ids) is list and len(first_ids)==64 and
             all(type(value) is int and value==i for i,value in enumerate(first_ids)),'first IDs')
        return dict(epoch=epoch,planned=320,observed=64,first_sha=fingerprint(first_ids),
                    prefix_sha=fingerprint(frozen_keys),manifest=manifest,order=order_sha)
