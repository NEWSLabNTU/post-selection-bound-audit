"""Local test of the part-B additions of b2_item4b_01.py (research 11, 2026-12-26; PC only, synthetic files in a NEW
folder, no server file).  Version 02 of test_b2_item4b_01.py (kept; it ran on the earlier draft, ALL PASS): the
package-relative import case is gone with the import of features.py, which the program now reads statically; adds the
static read of ALL_NAMES and the profile reader, and states the last case plainly.
Covers: the speed readers (values, digests; must fail on a wrong digest, a duplicate id, a column not in the header),
the static column read (starred literal tuples; must fail on a computed entry before index 4 and on a wrong digest),
the profile reader (keeps top1 / t10 / n rows of the three P3 cells per side; must fail on a duplicate row and on
other columns), the module import from a cell's own tree (a module missing there must not come from another tree),
the stored-key search, and the layers on a stub of the stratum functions (through the program's selftest).
usage: python -I -B test_b2_item4b_02.py <b2_item4b_01.py> <new fixture folder>"""
import hashlib
import importlib.util
import json
import os
import sys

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


def digest(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def write(p, text):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    return digest(p)


for name, ok, info in i4.selftest():
    report('selftest ' + name, ok, info)
os.makedirs(root)
# k31-like file
kp = os.path.join(root, 'k31.jsonl')
rows = [dict(L=0, history={'s0_obj_trajs': [[[0.0]]]}, fold=2, id='w1', speed=3.5),
        dict(L=1, history={'s0_obj_trajs': [[[1.0]]]}, fold=0, id='w2', speed=0.0)]
kd = write(kp, ''.join(json.dumps(r) + '\n' for r in rows))
got = i4.read_k31(kp, kd)
report('k31 reader keeps id, speed and fold', got == {'w1': (3.5, 2), 'w2': (0.0, 0)}, str(got))
report('k31 reader stops on a wrong digest (must fail)', stops(i4.read_k31, kp, '0' * 64))
dp = os.path.join(root, 'k31_dup.jsonl')
dd = write(dp, json.dumps(rows[0]) + '\n' + json.dumps(rows[0]) + '\n')
report('k31 reader stops on a duplicate id (must fail)', stops(i4.read_k31, dp, dd))
# AutoBot-like history table
hp = os.path.join(root, 'hist.csv')
hd = write(hp, 'scenario_id,ego_speed_last2,ego_path_len,N_w_div_100,L_w_div_100,v0,N_w\n'
               'w1,9.0,1,0.3,0.0,2.25,30\nw2,8.0,1,0.3,0.1,0.5,30\n')
h, ci, cj = i4.read_ab_hist(hp, hd, 'v0')
report('history reader keeps scenario_id and the named column', h == {'w1': 2.25, 'w2': 0.5} and (ci, cj) == (0, 5), str(h))
report('history reader refuses a column not in the header (must fail)', stops(i4.read_ab_hist, hp, hd, 'speed'))
report('history reader stops on a wrong digest (must fail)', stops(i4.read_ab_hist, hp, '1' * 64, 'v0'))
# static read of ALL_NAMES
fp = os.path.join(root, 'features.py')
fd = write(fp, 'import hashlib\nfrom cl131 import cache_build\nCOUNTS = ("N_w_div_100", "L_w_div_100", "v0")\n'
               'S0_NAMES = tuple("s0_%d" % k for k in range(3))\n\n'
               'ALL_NAMES = ("ego_speed_last2", "ego_path_len", *COUNTS, *S0_NAMES)\n')
names, line = i4.static_names(fp, fd)
report('static read gives ALL_NAMES[:5] and its line without running the module',
       names == ['ego_speed_last2', 'ego_path_len', 'N_w_div_100', 'L_w_div_100', 'v0'] and line == 6, str((names, line)))
fp2 = os.path.join(root, 'features_bad.py')
fd2 = write(fp2, 'COUNTS = tuple(["N_w_div_100", "L_w_div_100", "v0"])\n'
                 'ALL_NAMES = ("ego_speed_last2", "ego_path_len", *COUNTS)\n')
report('static read stops on a computed entry before index 4 (must fail)', stops(i4.static_names, fp2, fd2))
report('static read stops on a wrong digest (must fail)', stops(i4.static_names, fp, '2' * 64))
# profile table
pp = os.path.join(root, 'PROFILE_AGGREGATES.csv')
hdr = 'side,predictor,cell,time,stat,value,suppressed_small_cell\n'
body = ('eval,top1,P3=static,t10,n,7,0\neval,top1,P3=mid,t10,n,11,0\neval,top1,P3=high,t10,n,13,0\n'
        'eval,top1,P3=high,t10,mean,1.5,0\neval,top1,P3=high,t20,n,99,0\neval,cv,P3=high,t10,n,98,0\n'
        'eval,top1,P3=high|a0=acc,t10,n,4,0\ntrain,top1,P3=static,t10,n,70,0\n')
write(pp, hdr + body)
st = i4.ab_profile_p3(pp)
report('profile reader keeps top1 / t10 / n of the three P3 cells per side',
       st == {'eval': {0: 7, 1: 11, 2: 13}, 'train': {0: 70}}, str(st))
pp2 = os.path.join(root, 'PROFILE_dup.csv')
write(pp2, hdr + body + 'eval,top1,P3=mid,t10,n,12,0\n')
report('profile reader stops on a duplicate row (must fail)', stops(i4.ab_profile_p3, pp2))
pp3 = os.path.join(root, 'PROFILE_cols.csv')
write(pp3, 'side,predictor,cell,time,stat,value\n' + 'eval,top1,P3=mid,t10,n,12\n')
report('profile reader stops on other columns (must fail)', stops(i4.ab_profile_p3, pp3))
# module trees
ta, tb = os.path.join(root, 'treeA', 'cl298'), os.path.join(root, 'treeB', 'cl298')
for t, tag in ((ta, 'A'), (tb, 'B')):
    os.makedirs(t)
    write(os.path.join(t, 'cl240_core.py'), "TAG = '%s'\n" % tag)
    write(os.path.join(t, 'cl243_core.py'), "import cl240_core as C\nTAG = C.TAG\n")
i4.MOD_DIRS = {'NDPNet': ta, 'AutoBot': tb}
mA, fA = i4.import_cell('NDPNet', ['cl240_core', 'cl243_core'])
mB, fB = i4.import_cell('AutoBot', ['cl240_core', 'cl243_core'])
report('each cell imports from its own tree', mA['cl243_core'].TAG == 'A' and mB['cl243_core'].TAG == 'B'
       and fA['cl243_core'][0].startswith(ta) and fB['cl240_core'][0].startswith(tb), str((fA, fB)))
report('no module of the trees left in sys.modules', not any(k in sys.modules for k in ('cl240_core', 'cl243_core')))
os.remove(os.path.join(tb, 'cl243_core.py'))
miss = stops(i4.import_cell, 'AutoBot', ['cl240_core', 'cl243_core'])
report('a module missing from the own tree is not taken from another tree (must fail)',
       miss and 'cl243_core' not in sys.modules, str(miss))
print('ALL', 'PASS' if ok_all else 'FAIL')
