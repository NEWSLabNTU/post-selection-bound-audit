"""Made-up records of plain_04, seed 20261008, copied; one index of Sdonor_choice changed. Does check_records42 accept it? No label or ledger is opened."""
import json, shutil, sys
from pathlib import Path
import numpy as np
EXEC = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path.insert(0, str(EXEC / 'first_read_s_donor/code'))
import check_records42 as K
SRC = EXEC / 'scratch_1224/w/run41/v2/plain_04/root/records_20261008/stage_01'
OUT = Path(__file__).resolve().parent / 'wrong'
OUT.mkdir()
h, v0 = K.record((SRC / 'F_statistics').read_bytes())
on = np.flatnonzero(v0['Sdonor_choice'] >= 0)
print('acting windows', on.tolist(), 'indices', v0['Sdonor_choice'][on].astype(int).tolist())
canon = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
def past(x): x[on[0]] = 1022
def swap(x): x[on] = np.roll(x[on], 1)
def zero(x): x[on] = 0
def over(x): x[on[0]] = 1023
def none(x): pass
for name, f in (('unchanged', none), ('all moved to the next acting window', swap), ('every index 0', zero), ('one index 1022, the largest menu', past), ('one index 1023', over)):
    d = OUT / name.replace(' ', '_').replace(',', '')
    d.mkdir()
    for p in SRC.iterdir():
        if p.name != 'F_statistics':
            shutil.copy(p, d / p.name)
    v = {k: np.array(x) for k, x in v0.items()}
    f(v['Sdonor_choice'])
    (d / 'F_statistics').write_bytes(canon(h) + b''.join(x.astype('<f8').tobytes() for x in v.values()))
    r = K.verdict(d)
    print(name, '->', r[0], r[1][:2])
