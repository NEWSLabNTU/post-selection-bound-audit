"""Version-compatibility adaptation ("版本兼容性适配") for AutoBotEgo.configure_optimizers. NOT an experimental variable.

Why: unitraj/models/autobot/autobot.py:388-389 builds  MultiStepLR(optimizer, milestones=..., gamma=0.5, verbose=True).
torch 2.7.1 has no `verbose` parameter in MultiStepLR.__init__, so the original call raises TypeError.

What this does: the ORIGINAL configure_optimizers is called unchanged. Only for the duration of that single call, the name
`MultiStepLR` inside the namespace of the already imported module unitraj.models.autobot.autobot is bound to a forwarding function
that removes the keyword `verbose` and passes every other argument, unchanged, to the real torch.optim.lr_scheduler.MultiStepLR.
The binding is restored in a `finally` block.

What it does not do: torch.optim.lr_scheduler.MultiStepLR (the global PyTorch class) is never replaced or altered; no file of
UniTraj / ScenarioNet / nuplan-devkit is modified; optimizer and scheduler are not rebuilt here; the return value of the original
function ([optimizer], [scheduler]) is returned as is. Interval / frequency are taken from Lightning's own parser of that return
value (pytorch_lightning.core.optimizer), i.e. what pl.Trainer would use."""
import contextlib, inspect, sys
import torch
from torch.optim.lr_scheduler import MultiStepLR as _TorchMultiStepLR

def verbose_supported(): return 'verbose' in inspect.signature(_TorchMultiStepLR.__init__).parameters

@contextlib.contextmanager
def _verbose_dropped(module, record):
    original = module.__dict__['MultiStepLR']; assert original is _TorchMultiStepLR, 'unexpected MultiStepLR binding in the AutoBot module'
    def forward_without_verbose(*args, **kwargs):
        record['calls'] += 1; record['verbose_passed'] = kwargs.pop('verbose', '<absent>'); record['other_keywords'] = sorted(kwargs); record['positional_arguments'] = len(args)
        return original(*args, **kwargs)
    module.MultiStepLR = forward_without_verbose
    try: yield
    finally: module.MultiStepLR = original

def configure_optimizers_compat(model):
    """returns (original return value, record). If this torch accepts `verbose`, the original function is called with no adaptation."""
    module = sys.modules[type(model).__module__]; record = dict(adaptation_needed=not verbose_supported(), calls=0, verbose_passed=None, module=module.__name__, torch=torch.__version__)
    if not record['adaptation_needed']: return model.configure_optimizers(), record
    with _verbose_dropped(module, record): ret = model.configure_optimizers()
    assert record['calls'] == 1, 'the adaptation must act on exactly one scheduler construction'
    assert module.__dict__['MultiStepLR'] is _TorchMultiStepLR and torch.optim.lr_scheduler.MultiStepLR is _TorchMultiStepLR, 'binding not restored'
    record['binding_restored'] = True; return ret, record

def lightning_schedule(ret):
    """optimizers and LRSchedulerConfig list exactly as pl.Trainer derives them from the return value (automatic optimization)."""
    from pytorch_lightning.core.optimizer import _configure_optimizers, _configure_schedulers_automatic_opt
    opts, scheds, monitor = _configure_optimizers(ret); return opts, _configure_schedulers_automatic_opt(scheds, monitor)

def describe(opt, sched, interval, frequency):
    """JSON-able description of optimizer / scheduler settings (no tensors)."""
    qual = lambda o: type(o).__module__ + '.' + type(o).__qualname__; js = lambda v: list(v) if isinstance(v, tuple) else v
    return dict(optimizer_type=qual(opt), scheduler_type=qual(sched), optimizer_defaults={k: js(v) for k, v in opt.defaults.items()},
                param_groups=[dict(hyper={k: js(v) for k, v in g.items() if k != 'params'}, tensors=len(g['params']), elements=int(sum(p.numel() for p in g['params']))) for g in opt.param_groups],
                milestones=sorted(int(m) for m in sched.milestones.elements()), gamma=float(sched.gamma), base_lrs=list(sched.base_lrs), last_epoch=int(sched.last_epoch), interval=interval, frequency=int(frequency))
