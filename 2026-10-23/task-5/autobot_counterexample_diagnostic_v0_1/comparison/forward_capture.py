"""Native CPU/32-true input route. This module itself imports only stdlib.

The sole interception is an instance forward method that raises before its body.
No Trainer loop, prediction body, optimizer or checkpoint operation is invoked.
"""
import types


class AtForward(BaseException):
    def __init__(self, owner, batch):
        self.owner=owner;self.batch=batch


def capture_forward(model, precision, strategy, batch, trace):
    """Objects are native in real mode; synthetic objects are explicit local fixtures."""
    trace.append('Precision.convert_input')
    batch=precision.convert_input(batch)
    trace.append('LightningModule._on_before_batch_transfer')
    batch=model._on_before_batch_transfer(batch,0)
    trace.append('Strategy.batch_to_device')
    batch=strategy.batch_to_device(batch,dataloader_idx=0)
    sentinel=object();previous=model.__dict__.get('forward',sentinel)
    def boundary(self, actual_batch):
        trace.append(type(self).__name__+'.forward:CAPTURE_BEFORE_BODY')
        raise AtForward(self,actual_batch)
    model.forward=types.MethodType(boundary,model)
    try:
        trace.append('BaseModel.predict:CALL_ONLY_UNTIL_FORWARD')
        model.predict(batch)
    except AtForward as captured:
        if captured.owner is not model: raise RuntimeError('foreign forward capture')
        return captured.batch
    finally:
        if previous is sentinel: del model.forward
        else: model.forward=previous
    raise RuntimeError('native caller returned without forward interception')


class NativeRoute:
    def __init__(self, name, config):
        # Called ONLY after the shared namespace Landlock/fd/environment boundary.
        import torch
        from omegaconf import OmegaConf
        from pytorch_lightning import Trainer
        from pytorch_lightning.plugins.precision import Precision
        from pytorch_lightning.strategies import SingleDeviceStrategy
        if name=='autobot':
            from unitraj.models.autobot.autobot import AutoBotEgo as Model
        elif name=='wayformer':
            from unitraj.models.wayformer.wayformer import Wayformer as Model
        else:raise ValueError('fixed native model name required')
        from unitraj.models.base_model.base_model import BaseModel
        if torch.get_default_dtype()!=torch.float32: raise RuntimeError('default dtype is not float32')
        self.model=Model(OmegaConf.create(config))
        self.model.eval()
        self.trainer=Trainer(accelerator='cpu',devices=1,precision='32-true',
            logger=False,enable_checkpointing=False,enable_progress_bar=False,
            enable_model_summary=False,callbacks=[],default_root_dir='/tmp/runtime',
            num_sanity_val_steps=0,use_distributed_sampler=False)
        self.strategy=self.trainer.strategy;self.precision=self.trainer.precision_plugin
        if type(self.strategy) is not SingleDeviceStrategy or type(self.precision) is not Precision:
            raise RuntimeError('native CPU single-device / base precision selection mismatch')
        if self.precision.precision!='32-true' or self.strategy.root_device.type!='cpu':
            raise RuntimeError('CPU32 binding mismatch')
        self.strategy.connect(self.model)
        self.trainer._data_connector.attach_data(self.model,datamodule=None)
        selector=self.trainer._data_connector._datahook_selector
        for hook in ('on_before_batch_transfer','transfer_batch_to_device','on_after_batch_transfer'):
            if selector.get_instance(hook) is not self.model: raise RuntimeError('non-model hook source')
        if self.trainer.datamodule is not None: raise RuntimeError('unexpected DataModule')
        if self.model.predict.__func__ is not BaseModel.predict:
            raise RuntimeError('native pre-forward caller differs')
        if any(p.device.type!='cpu' or (p.is_floating_point() and p.dtype!=torch.float32)
               for p in self.model.parameters()): raise RuntimeError('model constructed off CPU32')
        self.constructor_evidence={'class':type(self.model).__module__+'.'+type(self.model).__name__,
            'strategy':type(self.strategy).__module__+'.'+type(self.strategy).__name__,
            'precision':self.precision.precision,'device':'cpu','datamodule':None,
            'trainer_loop_called':False,'checkpoint_loaded':False,'optimizer_constructed':False,
            'forward_body_called':False,'hook_selector':'native _DataHookSelector: model for all three hooks'}

    def capture(self, batch):
        import torch
        trace=[]
        with torch.no_grad():
            result=capture_forward(self.model,self.precision,self.strategy,batch,trace)
        return result,trace
