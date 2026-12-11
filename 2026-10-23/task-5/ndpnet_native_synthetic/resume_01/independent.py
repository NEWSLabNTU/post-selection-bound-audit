import hashlib
import importlib.util
import json
from pathlib import Path
import torch

BASE = Path(__file__).resolve().parent
SLOTS = (102,109,115,124,131,143,152,163,174,183,195,208,219,233)
DONORS = (305,407)
SCORE_VALID = (True,) * 30

def menu(start, early):
    def visible(i, f):
        if early and i == 407:
            return f < 10
        return f == 20 or (i + f) % 7 != 0
    eligible = {i for i in (*SLOTS,*DONORS,160) if any(visible(i,f) for f in range(start,21))}
    if not all(SCORE_VALID) or not set((*SLOTS,160)) <= eligible:
        return set()
    return {('synthetic',20,160,SLOTS,a,b) for a in SLOTS for b in DONORS if b in eligible}

def support():
    for early in (False,True):
        long, short = menu(0,early), menu(10,early)
        common = long & short
        counts = [(int(bool(s)),len(s)) for s in (long,short,common)]
        expected = [(1,28),(1,14),(1,14)] if early else [(1,28)]*3
        assert counts == expected
        key = ('synthetic',20,160,SLOTS,143,407)
        present = [key in s for s in (long,short,common)]
        assert present == [True,not early,not early]
        print('early_only_407',early,'windows/actions L,S,I expected/observed',expected,counts,
              'fixed_pair',present,'long_minus_short',sorted(k[-2:] for k in long-short),
              'short_minus_long',sorted(k[-2:] for k in short-long),flush=True)

def metadata():
    file = BASE.parent / 'NDPNet.ckpt'
    expected = 'c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a'
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    assert digest == expected
    print('SHA',digest,'bytes',file.stat().st_size,flush=True)
    globals_ = torch.serialization.get_unsafe_globals_in_checkpoint(file)
    print('nondefault_globals',globals_,flush=True)
    if globals_:
        print('Restricted reader prerequisite absent; no allowlisting or load.')
        return
    obj = torch.load(file,map_location='cpu',weights_only=True)
    print('checkpoint keys',list(obj),'epoch',obj.get('epoch'),'hyper_parameters',repr(obj.get('hyper_parameters')),
          'state_dict tensors',len(obj.get('state_dict',{})),flush=True)

if __name__ == '__main__':
    support()
    metadata()
    for module in ('pytorch_lightning','torchmetrics','shapely','tensorflow','torch_geometric','torch_cluster','torch_scatter','google','google.protobuf'):
        parent = module.split('.')[0]
        found = importlib.util.find_spec(parent) is not None and importlib.util.find_spec(module) is not None
        print(module,found)
