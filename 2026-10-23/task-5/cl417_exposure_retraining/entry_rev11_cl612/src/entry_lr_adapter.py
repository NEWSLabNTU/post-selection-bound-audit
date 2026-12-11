"""CL v0.98 note 2875e012... point 1: the MultiStepLR keyword adapter, one implementation for the tests and the formal entry alike.

Upstream autobot.py lines 388-389 pass verbose=True; the server's torch 2.11 MultiStepLR has no such parameter.  This replaces only the
name MultiStepLR inside the autobot module, drops only the keyword verbose, and hands every other argument unchanged to the real class,
whose object is what comes back.  No upstream file changes, torch's class stays as it is, any other argument error is torch's to raise.
Milestones, gamma, last_epoch and state save and restore are the real class's.  This fixes an interface mismatch: it does not show that
training on this torch equals training on a version that took verbose, and it is no approval of formal training."""
import importlib

ADAPTER_NONE = 'none'
ADAPTER_DROP_VERBOSE = 'drop_verbose_keyword_v1'
ADAPTERS = (ADAPTER_NONE, ADAPTER_DROP_VERBOSE)
LR_SCHEDULER_MODULE = 'torch.optim.lr_scheduler'


class AdapterRefused(RuntimeError):
    """The name to adapt is not what this adapter was written for, or the configured value is unknown."""


def drop_verbose_keyword(real_class):
    def adapted(optimizer, *args, **kwargs):
        kwargs.pop('verbose', None)
        return real_class(optimizer, *args, **kwargs)
    adapted.adapts = real_class
    return adapted


def install(autobot_module, mode):
    """Called after the route's source checks.  Returns the record for the run; with none nothing is touched."""
    if mode == ADAPTER_NONE:
        return {'mode': ADAPTER_NONE, 'replaced': False}
    if mode != ADAPTER_DROP_VERBOSE:
        raise AdapterRefused('unknown multistep_lr_adapter %r' % (mode,))
    real_class = importlib.import_module(LR_SCHEDULER_MODULE).MultiStepLR
    current = getattr(autobot_module, 'MultiStepLR', None)
    if current is real_class:
        autobot_module.MultiStepLR = drop_verbose_keyword(real_class)
    elif getattr(current, 'adapts', None) is not real_class:  # the same adapter already in place is a second route load of one process
        raise AdapterRefused('%s.MultiStepLR is not the real torch class' % autobot_module.__name__)
    return {'mode': ADAPTER_DROP_VERBOSE, 'replaced': True, 'name': autobot_module.__name__ + '.MultiStepLR', 'dropped_keyword': 'verbose',
            'real_class': '%s.%s' % (real_class.__module__, real_class.__qualname__)}
