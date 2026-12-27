"""Review only, made-up data of plain_04. One window where S_donor acted and the gain is exactly 0; and the same act told as an abstention in F_acted."""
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
def write(p, h, v): p.write_bytes(staged.wire(h) + b''.join(a.astype('<f8').tobytes() for a in v.values()))
for name, told in (('zero_gain_flag_1', 1.), ('zero_gain_flag_0', 0.)):
    x = HERE / ('case_' + name)
    x.mkdir()
    for p in FROM.iterdir():
        shutil.copy(p, x / p.name)
    h, v = K.record((x / 'F_statistics').read_bytes())
    v = {k: a.copy() for k, a in v.items()}
    i = int(np.flatnonzero(v['Sdonor_choice'] >= 0)[0])
    v['Sdonor|F0'][i] = v['baseline'][i]
    write(x / 'F_statistics', h, v)
    g, w = K.record((x / 'F_acted').read_bytes())
    w = {k: a.copy() for k, a in w.items()}
    w['Sdonor|F0'][i] = told
    if not told:
        g['counts']['Sdonor|F0']['acted'] -= 1
        g['counts']['Sdonor|F0']['abstained'] += 1
    write(x / 'F_acted', g, w)
    r = K.verdict(x)
    print(name, '|', r[0], r[1], '| held about acts', [t for t in r[4] if 'Sdonor' in t])
