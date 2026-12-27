"""Debug only: a stand-in config with EMPTY random-deletion files, CPU child, a few forwarded scenes.  Never a result.
usage: debug_cfg.py WORK_DIR SCENES"""
import io
import json
import os
import sys

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)
import wmo_build_config as B  # noqa: E402
import wmo_common as U  # noqa: E402

d, n = sys.argv[1], int(sys.argv[2])
os.umask(0o077)
fr = os.path.join(d, 'fake_free')
os.makedirs(fr)
for s in U.SEEDS:
    b = io.BytesIO()
    np.savez(b, pos=np.zeros(0, np.int32), k=np.zeros(0, np.int8), slots=np.zeros((0, 5), np.int8), xy=np.zeros((0, 30, 2)), mode=np.zeros(0, np.int8))
    U.put(os.path.join(fr, 'RANDDEL_%d.npz' % s), b.getvalue())
U.put_json(os.path.join(fr, 'FREE.json'), {'pass': True, 'note': 'DEBUG placeholder, no forward was made'})
sys.argv = ['x', os.path.join(d, 'cfg'), fr]
B.main()
c = json.load(open(os.path.join(d, 'cfg', 'config_standin.json'), encoding='utf-8'))
c.update(gpu=None, access_log=os.path.join(d, 'ACCESS_LOG_DEBUG.jsonl'), test={'forward_scenes': n}, warmup_stride=1000)
p = os.path.join(d, 'config_debug.json')
U.put_json(p, c)
print('DEBUG', U.sha_file(p), p)
