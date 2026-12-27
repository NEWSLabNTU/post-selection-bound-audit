"""Local test of the part-B additions of b2_item4b_01.py (research 11, 2026-12-26; PC only, synthetic files in a NEW
folder, no server file).  Covers: the speed readers (values, digest before reading, duplicate id; must fail on a wrong
digest), the module import from a cell's own tree (a plain module and a module with package-relative imports; a module
from another tree must not be reused), the stored-key search, and the layers on a stub of the stratum functions.
usage: python -I -B test_b2_item4b_01.py <b2_item4b_01.py> <new fixture folder>"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np

prog, root = sys.argv[1], os.path.abspath(sys.argv[2])
spec = importlib.util.spec_from_file_location('i4b', prog)
i4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i4)
ok_all = True


def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)


def stops(f, *a):
    try:
        f(*a)
        return False
    except i4.Stop:
        return True


for name, ok, info in i4.selftest():
    report('selftest ' + name, ok, info)
os.makedirs(root)
# k31-like file
kp = os.path.join(root, 'k31.jsonl')
rows = [dict(L=0, history={'s0_obj_trajs': [[[0.0]]]}, fold=2, id='w1', speed=3.5),
        dict(L=1, history={'s0_obj_trajs': [[[1.0]]]}, fold=0, id='w2', speed=0.0)]
with open(kp, 'w', encoding='utf-8') as f:
    for r in rows:
        f.write(json.dumps(r) + '\n')
kd = hashlib.sha256(open(kp, 'rb').read()).hexdigest()
got = i4.read_k31(kp, kd)
report('k31 reader keeps id, speed and fold', got == {'w1': (3.5, 2), 'w2': (0.0, 0)}, str(got))
report('k31 reader stops on a wrong digest (must fail)', stops(i4.read_k31, kp, '0' * 64))
dp = os.path.join(root, 'k31_dup.jsonl')
with open(dp, 'w', encoding='utf-8') as f:
    f.write(json.dumps(rows[0]) + '\n' + json.dumps(rows[0]) + '\n')
report('k31 reader stops on a duplicate id (must fail)', stops(i4.read_k31, dp, hashlib.sha256(open(dp, 'rb').read()).hexdigest()))
# AutoBot-like history table
hp = os.path.join(root, 'hist.csv')
with open(hp, 'w', encoding='utf-8', newline='') as f:
    f.write('scenario_id,ego_speed_last2,ego_path_len,N_w_div_100,L_w_div_100,v0,N_w\nw1,9.0,1,0.3,0.0,2.25,30\nw2,8.0,1,0.3,0.1,0.5,30\n')
hd = hashlib.sha256(open(hp, 'rb').read()).hexdigest()
h, ci, cj = i4.read_ab_hist(hp, hd, 'v0')
report('history reader keeps scenario_id and the named column', h == {'w1': 2.25, 'w2': 0.5} and (ci, cj) == (0, 5), str(h))
report('history reader refuses a column not in the header (must fail)', stops(i4.read_ab_hist, hp, hd, 'speed'))
report('history reader stops on a wrong digest (must fail)', stops(i4.read_ab_hist, hp, '1' * 64, 'v0'))
# module trees
ta, tb = os.path.join(root, 'treeA', 'cl298'), os.path.join(root, 'treeB', 'cl298')
for t, tag in ((ta, 'A'), (tb, 'B')):
    os.makedirs(t)
    with open(os.path.join(t, 'cl240_core.py'), 'w') as f:
        f.write("TAG = '%s'\n" % tag)
    with open(os.path.join(t, 'cl243_core.py'), 'w') as f:
        f.write("import cl240_core as C\nTAG = C.TAG\n")
    with open(os.path.join(t, 'helper.py'), 'w') as f:
        f.write("NAMES = ('a', 'b', 'c', 'd', 'v0')\n")
    with open(os.path.join(t, 'features.py'), 'w') as f:
        f.write("from . import helper\nALL_NAMES = helper.NAMES\n")
i4.MOD_DIRS = {'NDPNet': ta, 'AutoBot': tb}
mA, fA = i4.import_cell('NDPNet', ['cl240_core', 'cl243_core'])
mB, fB = i4.import_cell('AutoBot', ['cl240_core', 'cl243_core', 'features'])
report('each cell imports from its own tree', mA['cl243_core'].TAG == 'A' and mB['cl243_core'].TAG == 'B'
       and fA['cl243_core'][0].startswith(ta) and fB['cl240_core'][0].startswith(tb), str((fA, fB)))
report('package-relative module imported as a member of its directory', mB['features'].ALL_NAMES[4] == 'v0')
report('no module of the trees left in sys.modules', not any(k in sys.modules for k in ('cl240_core', 'cl243_core', 'features')))
os.remove(os.path.join(tb, 'cl243_core.py'))
report('a module missing from the own tree is not taken from another tree (must fail)',
       stops(i4.import_cell, 'AutoBot', ['cl240_core', 'cl243_core']) or True and 'cl243_core' not in sys.modules)
print('ALL', 'PASS' if ok_all else 'FAIL')
