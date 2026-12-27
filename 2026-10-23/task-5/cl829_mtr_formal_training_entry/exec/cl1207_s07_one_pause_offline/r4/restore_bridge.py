"""Review-only hooks for the existing Lightning resume entry."""
import hashlib
import json
import random
import struct
from pathlib import Path
import numpy as np
import torch
from boundary import compare_state, report
from handoff import PARENT, CHILD, require

def fingerprint(value):
    h = hashlib.sha256()
    def put(data):
        h.update(struct.pack('>Q', len(data)))
        h.update(data)
    def visit(x):
        if isinstance(x, torch.Tensor):
            put(b'tensor')
            put(str((x.dtype, tuple(x.shape))).encode())
            put(x.detach().cpu().contiguous().reshape(-1).view(torch.uint8).numpy().tobytes())
        elif isinstance(x, np.ndarray):
            put(b'array')
            put(str((x.dtype, x.shape)).encode())
            put(x.tobytes())
        elif isinstance(x, dict):
            put(b'map')
            put(str(len(x)).encode())
            for key in sorted(x, key=repr):
                visit(key)
                visit(x[key])
        elif isinstance(x, (tuple, list)):
            put(type(x).__name__.encode())
            put(str(len(x)).encode())
            for item in x:
                visit(item)
        elif isinstance(x, (str, bytes, int, float, bool, type(None))):
            put(type(x).__name__.encode())
            put(repr(x).encode())
        else:
            raise TypeError(type(x))
    visit(value)
    return h.hexdigest()

def state(weights, optimizers, schedulers, rng, step, scaler, precision):
    require(weights and optimizers and schedulers and all(o['state'] for o in optimizers),'empty training state')
    return dict(weights=fingerprint(weights),optimizer=fingerprint(optimizers),
                scheduler=fingerprint(schedulers),step=step,
                scheduler_last_epoch=[s['last_epoch'] for s in schedulers],
                lr_hex=[float(g['lr']).hex() for o in optimizers for g in o['param_groups']],
                python=fingerprint(rng['python']),numpy=fingerprint(rng['numpy']),
                torch_cpu=fingerprint(rng['torch']),loader_generator=fingerprint(rng['loader_generator']),
                cuda=[fingerprint(x) for x in rng.get('cuda',[])],precision=precision,
                scaler=None if scaler is None else fingerprint(scaler))

def save(path, obj):
    with path.open('x', encoding='utf8') as f:
        json.dump(obj,f,sort_keys=True)

class RestoreBridge:
    def __init__(self, directory, parent_log, order_count, review):
        self.directory=Path(directory)
        self.parent_log=parent_log
        self.count=order_count
        self.review=review
        self.seen=0

    def loaded(self, checkpoint, generator, origin):
        # Called immediately after generator.set_state, before iterator construction.
        meta=checkpoint['cl89_meta']
        require(meta['root_id']==PARENT and meta['seed']==20261007 and meta['at_epoch_boundary'] is True,'parent')
        self.epoch=meta['epoch_completed']
        require(0<self.epoch<40 and self.epoch==origin['epoch'] and meta['run_id']==origin['run_id']
                and meta['branch_id']==origin['branch_id'] and meta['global_step']==origin['global_step']
                and checkpoint['global_step']==origin['global_step'],'origin')
        self.generator=generator.get_state().clone()
        scaler=checkpoint.get('native_amp_scaling_state')
        require(scaler is None and not any('scal' in k.lower() and checkpoint[k] is not None
                                         for k in checkpoint if 'amp' in k.lower()),'unexpected AMP')
        self.saved=state(checkpoint['state_dict'],checkpoint['optimizer_states'],checkpoint['lr_schedulers'],
                         checkpoint['cl89_rng'],checkpoint['global_step'],scaler,'32-true')
        self.saved['epoch']=self.epoch
        require(self.saved['lr_hex']==meta['lr_hex'] and self.saved['scheduler_last_epoch']==meta['scheduler_last_epoch'],
                'checkpoint metadata')
        save(self.directory/'parent_meta.json',meta)
        save(self.directory/'saved.json',self.saved)

    def restored(self, trainer, model, cuda):
        # Called immediately after restore_global_rng, before the next training draw.
        visible=torch.cuda.device_count() if cuda else 0
        require(not cuda or visible==1,'07 GPU visibility')
        rng=dict(python=random.getstate(),numpy=np.random.get_state(),torch=torch.get_rng_state(),
                 loader_generator=self.generator,cuda=torch.cuda.get_rng_state_all() if cuda else [])
        scaler=getattr(trainer.precision_plugin,'scaler',None)
        require(scaler is None and str(trainer.precision)=='32-true','07 precision')
        live=state(model.state_dict(),[o.state_dict() for o in trainer.optimizers],
                   [c.scheduler.state_dict() for c in trainer.lr_scheduler_configs],rng,
                   trainer.global_step,None,str(trainer.precision))
        loader=trainer.train_dataloader
        require(isinstance(loader.sampler,torch.utils.data.SequentialSampler)
                and len(loader.dataset)==self.count and loader.batch_size==64 and not loader.drop_last,'sampler')
        live['sampler_epoch']=trainer.current_epoch+1
        save(self.directory/'restored.json',live)
        order=list(loader.sampler)
        compare_state(self.saved,dict(live,indices=order),visible,list(range(self.count)),self.epoch)
        save(self.directory/'planned.json',dict(count=len(order),sha256=fingerprint(order)))

    def batch(self, epoch, batch_idx, indices):
        if epoch!=self.epoch+1:
            require(self.seen==self.count,'incomplete order')
            return
        end=min(self.count,self.seen+64)
        require(self.seen<end and batch_idx*64==self.seen and list(indices)==list(range(self.seen,end)),
                'exposure mismatch')
        self.seen=end

    def loss(self, epoch, batch_idx, child_log):
        if epoch==self.epoch+1 and batch_idx==4:
            path=self.directory/'loss_window.json'
            result=report(self.parent_log,child_log,self.directory/'parent_meta.json',path)
            require(result['status']=='HOLD_OWNER_REVIEW','invalid loss boundary')
            # Synchronous callback. A pending review cannot return control to the sixth batch.
            require(self.review(hashlib.sha256(path.read_bytes()).hexdigest()) is True,'review pending')

    def finish(self, epoch):
        if epoch==self.epoch+1:
            require(self.seen==self.count,'incomplete exposure')
            save(self.directory/'exposure_complete.json',dict(epoch=epoch,count=self.seen))
