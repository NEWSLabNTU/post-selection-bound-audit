"""CL1148: the trial's 66 NDPNet records on the CPU with the card's rule for capped neighbour searches: the reference of the on-card start check.
NDPNet looks for the map polygons within 200 m and takes at most 300 per polygon. Where there are more, torch_cluster's CPU routine (a tree) and its CUDA routine (index order) take different ones.
Training and the formal ledgers ran on cards, so index order is the model as used. This program puts an index-order search in and then runs forward_train.py unchanged.
Usage: CL1148_SET=trial_05 python -B cpu_reference.py <root>      prints counts and digests only; reads no label"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'code'))
import torch
import torch_cluster

import forward_train as F

mod, seen = sys.modules['torch_cluster.radius'], {}


def search(x, y, r, batch_x=None, batch_y=None, max_num_neighbors=32, num_workers=1, batch_size=None, ignore_same_index=False):
    """For each y the first max_num_neighbors points x within r, in index order."""
    hit = torch.cdist(y.view(len(y), -1).double(), x.view(len(x), -1).double()) <= r
    if batch_x is not None: hit &= batch_y[:, None] == batch_x[None, :]
    if ignore_same_index: hit &= ~torch.eye(len(y), len(x), dtype=torch.bool)
    who = sys._getframe(1).f_code.co_filename.split('/')[-1] + ':' + str(sys._getframe(1).f_lineno)
    if who.startswith('radius.py'): f = sys._getframe(2); who = f.f_code.co_filename.split('/')[-1] + ':' + str(f.f_lineno)
    n = int(hit.sum(1).max()) if len(y) else 0; s = seen.setdefault(who, [0, 0, 0, max_num_neighbors]); s[0] += 1; s[1] += n > max_num_neighbors; s[2] = max(s[2], n)
    return (hit & (hit.cumsum(1) <= max_num_neighbors)).nonzero().t()


native = mod.radius; mod.radius = search; load = F.Ndp.__init__


def init(self):
    load(self)
    for name, m in list(sys.modules.items()):
        if name.split('.')[-1].startswith('NDPNet') and getattr(m, 'radius', None) is native: m.radius = search; print('INDEX_ORDER in', name)


F.Ndp.__init__ = init; sys.argv = [sys.argv[0], 'ndpnet', 'cpu', *sys.argv[1:]]; F.main()
for who, (calls, over, most, cap) in sorted(seen.items()): print('SEARCH', who, 'calls', calls, 'calls over the cap', over, 'most points within reach', most, 'cap', cap)
