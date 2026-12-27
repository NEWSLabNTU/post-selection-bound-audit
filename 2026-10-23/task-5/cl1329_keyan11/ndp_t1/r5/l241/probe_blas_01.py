"""241 probe (research 11, 2026-12-23): thread pools seen by numpy's BLAS before and after torch.set_num_threads(8) and
after setting 1 again, under the T1 environment (thread variables 1, no GPU).  Prints one JSON line; reads no data file."""
import json
import os

out = {}
import numpy as np
out['numpy'] = np.__version__


def pools():
    try:
        import threadpoolctl
        return [[d.get('user_api'), d.get('internal_api'), d.get('num_threads'), os.path.basename(d.get('filepath', ''))]
                for d in threadpoolctl.threadpool_info()]
    except Exception as e:
        return 'threadpoolctl ' + type(e).__name__


out['numpy_only'] = pools()
import torch
out['torch'] = torch.__version__
out['torch_threads_start'] = torch.get_num_threads()
out['with_torch'] = pools()
torch.set_num_threads(8)
out['after_torch_8'] = pools()
torch.set_num_threads(1)
out['after_torch_1'] = pools()
print(json.dumps(out, sort_keys=True))
