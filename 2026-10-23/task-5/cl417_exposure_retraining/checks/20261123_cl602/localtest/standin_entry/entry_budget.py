"""CL602 local test: a stand-in for entry_budget.save_state_bounded (the real one writes through a bounded, fsync'ed writer opened 'xb',
entry_budget.py:411-476).  Same call shape: (torch, state, path, limit_bytes, recheck)."""
import os


def save_state_bounded(torch, state, path, limit_bytes, recheck):
    with open(path, 'xb') as handle:
        torch.save(state, handle)
    if os.path.getsize(path) > limit_bytes:
        raise RuntimeError('state over the limit')
