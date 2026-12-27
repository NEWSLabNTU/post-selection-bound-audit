"""Independent loading case. The worker CPU predicate block below is copied verbatim at build time."""
import sys,hashlib,json
from pathlib import Path
def need(ok):
    if not ok:raise ValueError('load check')
def main():
    code='/home/thsxw/cl788/wf1206/code'
    sys.path[:0]=[code]+[code+'/frozen/'+x for x in ('cl259','cl162v12','cl131','wfledger')]
    raw=Path(sys.argv[1]).read_bytes()
    need(hashlib.sha256(raw).hexdigest()==sys.argv[2])
    b=json.loads(raw)
    system=b['system']
    need(system in (20261007,20261008) and b['mode']=='standin' and b['runtime']['device']=='cpu')
    import numpy as np
    from cl162 import core as PC, features_v1 as FV
    from wfledger import ledger as LG, history as HC
    from cl449 import inputs
    lf = inputs.LabelFree(PC, FV, LG, HC, b, system)
    dev = lf.dev
    rt = b['runtime']
    import torch
    need(torch.__version__ == rt['torch'] and str(torch.version.cuda) == rt['cuda'] and np.__version__ == rt['numpy'])
    if rt['device'].startswith('cuda'):
        need(torch.cuda.is_available())
        torch.zeros(1, device=rt['device']).sum().item()
        device_name = torch.cuda.get_device_name(torch.device(rt['device']))
    else:
        device_name = 'cpu'
    need(device_name == rt['device_name'])
    need(dev.n==2915)
    with Path('load.json').open('x') as f:
        json.dump(dict(system=system,binding=sys.argv[2],windows=int(dev.n),folds=lf.fold_counts,runtime='MATCH'),f)
main()
