"""Review only, made-up data of plain_04. F_acted is not there; Sdonor_choice holds nonsense: what does the acceptance name? Copies go below this folder."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = os.environ['OMP_NUM_THREADS'] = '1'
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = HERE.parents[2]
sys.path.insert(0, str(B / 'first_read_s_donor/code'))
import numpy as np
import check_records42 as K
import staged_r11 as staged
FROM = B / 'scratch_1224/w/run41/v2/plain_04/root/records_20261006/stage_01'
h, v = K.record((FROM / 'F_statistics').read_bytes())
for name, acted, change in (('as it is', True, None), ('no F_acted, right column', False, None), ('no F_acted, column all 0.5', False, .5), ('no F_acted, column all 99999', False, 99999.), ('F_acted there, column all 0.5', True, .5)):
    x = HERE / ('case_' + ''.join(c if c.isalnum() else '_' for c in name))
    x.mkdir()
    for p in FROM.iterdir():
        if p.name != 'F_statistics' and (acted or p.name != 'F_acted'):
            shutil.copy(p, x / p.name)
    w = {k: a.copy() for k, a in v.items()}
    if change is not None:
        w['Sdonor_choice'][:] = change
    (x / 'F_statistics').write_bytes(staged.wire(h) + b''.join(a.astype('<f8').tobytes() for a in w.values()))
    r = K.verdict(x)
    print(name, '|', r[0], r[1], '| C', r[2], '| held', r[4])
