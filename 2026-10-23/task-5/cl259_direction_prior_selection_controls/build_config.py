"""Build code/config_real.json and code/config_dry.json for CL259 from the CL253 configs (paths on 241)."""
import json, os, sys
root = os.path.dirname(os.path.abspath(__file__))
src = r'D:\Codex\2026-10-23\task-5\cl253_swap_information_final_and_cg_f1\code'
dst = os.path.join(root, 'code')
S = ('20261006', '20261007', '20261008')
BOUND = {
 'cl248_run.py': 'c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9',
 'cl248_core.py': '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de',
 'cl245_run.py': '8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096',
 'cl245_core.py': 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb',
 'cl244_run.py': '667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702',
 'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
 'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
 'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
 'cl240_run.py': '59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad',
 'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db',
 'cl253_run.py': 'd3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f',
 'cl253_core.py': 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'}
P253 = '/home/thsxw/cl131/cl253_swapinfo'
REF = {False: (P253 + '/real/out', {'20261006': '35b1b62cdfb1065e54a7b6aa35f12636e790c6e401099261cf488d890b0cad70',
                                    '20261007': '67ff6b9febddb8ce27f33381422b7814e11b61b432b4e38d7499f7298fd46e29',
                                    '20261008': 'af20a942d81cf2eb111d532b6e87175f190fa47888c47ac1534b6d5f7f90f8d9'}),
       True: (P253 + '/v1/dry_out', {'20261006': '40808c85790c3ba5877e11a235c2e4e00ecc2ae5f6542fd002635182f25b9844',
                                     '20261007': '30b0fe5b0087b5846cc0621ea2278f9fa1d6ce06a9eeccda3a15d6fe83601471',
                                     '20261008': '6292a77bc51c96d753101271e12520494bc89a29335b94e98b4dd605f5dd0be0'})}
KEEP = ('cache', 'cl244_per_window', 'delta', 'features', 'h5', 'label_unlock', 'seeds', 'stat_inference', 'table', 'tools_sha256',
        'v12_code', 'dryrun')
KEEP_FILES = ('_ledger_header', '_unlock', 'cl244_PER_WINDOW', 'core.py', 'features_v1.py', 'label_unlock', 'labels.py', 'report.py',
              'table_HEADER.json')
for name, isdry in (('config_real.json', False), ('config_dry.json', True)):
    base = json.load(open(os.path.join(src, name), encoding='utf-8'))
    c = {k: base[k] for k in KEEP if k in base}
    assert ('dryrun' in c) == isdry
    for s in c['seeds']:
        s.pop('wq')
    c['spec_sha256'] = 'bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254'
    c['bound_code_sha256'] = BOUND
    p, sh = REF[isdry]
    c['cl253_per_window'] = {s: '%s/PER_WINDOW_s%s.csv' % (p, s) for s in S}
    f = {k: v for k, v in base['files'].items() if any(t in k for t in KEEP_FILES) or k == 'stat_inference.py'}
    for s in S:
        f['cl253_%s_PER_WINDOW_s%s.csv' % ('dry' if isdry else 'real', s)] = [c['cl253_per_window'][s], sh[s]]
    c['files'] = f
    with open(os.path.join(dst, name), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(c, fh, indent=1, sort_keys=True); fh.write('\n')
    print(name, sorted(k for k in c if k != 'files'))
    for k in sorted(f):
        print('   ', k, f[k][0])
