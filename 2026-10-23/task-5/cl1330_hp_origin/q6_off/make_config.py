"""Configs of the two programs, on the server.  Digests of code and sealed packages are measured or copied from bound files, never typed twice.
usage: python -I -B make_config.py prelabel OUT
       python -I -B make_config.py label OUT MODE PRELABEL_ROOT PRELABEL_MANIFEST_SHA256 REGISTERED_JSON [EXTRA_JSON]
EXTRA_JSON (stand-in only): {'standin_binding': .., 'reader': .., 'test': .., 'write_all_action_errors': ..}"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ho_common as U  # noqa: E402
import join_labels as JL  # noqa: E402

W, B, HR = '/home/thsxw/cl999_ho7b_decision', '/home/thsxw/cl131', '/home/thsxw/cl131/cl1005_multiobj/heldout'
APPLY = [W + '/inputs/config_ho7b_real.json', 'APPLY_SHA']
a_raw = open(APPLY[0], 'rb').read()
APPLY[1] = open(W + '/inputs/config_ho7b_real.sha256').read().split()[0]
assert hashlib.sha256(a_raw).hexdigest() == APPLY[1]
ap = json.loads(a_raw)
hi = {s: ap['systems'][str(s)]['heldout_inputs'] for s in U.SYSTEMS}
keys = JL.read_package(W + '/private_ho7b_a1/common.npz')['keys']
x = hi[U.SYSTEMS[0]]
cfg = {
    'numpy': '2.2.6', 'python': '3.10.22', 'windows': 4817, 'design_sha256': '20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e', 'code_r3': W + '/code_r3',
    'a1': {'root': W + '/private_ho7b_a1', 'seal_manifest_sha256': '5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf',
           'public_sha256': '3d3ca7b52ce417ad2e765f8de4f628ec2f9badd328792d575a480ef8a6fd6f33', 'trace_sha256': '294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8'},
    'v0L': {'root': W + '/private_ho7b_v0L_a1', 'manifest_sha256': '3b6b5bcdb8adfcbd96da1dddc602a8475dbfa0ee8f7d279fb536faa383eb6b59'},
    'child': {'tools': W + '/code_r3', 'tools_sha256': x['tools_sha256'], 'cache': W + '/cache', 'cache_index_sha256': x['cache_windows_sha256'], 'keys_sha256': U.keys_sha(keys),
              'batch_size': 128, 'unitraj_root': '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch',
              'bound_json': [B + '/formal_s20261006/code/bound_seed2.json', 'f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'],
              'seeds': {str(s): ['%s/formal_s%d/ckpt/%s' % (B, s, hi[s]['checkpoint_filename']), hi[s]['checkpoint_sha256']] for s in U.SYSTEMS}},
    'deny': ['/home/thsxw/cl999_heldout_build', W + '/inputs', W + '/private_ho7b_a1', W + '/private_ho7b_v0L_a1', W + '/label_join_7b_release_20261209', W + '/label_join_7b_release_20261209_coverage_r2']
    + [W + '/ledger_s%d' % s for s in U.SYSTEMS] + [HR + '/' + d for d in ('prelabel', 'standin', 'reh', 'formal', 'cfg', 'release')]}
kind, out = sys.argv[1:3]
files = U.PRELABEL_FILES if kind == 'prelabel' else U.LABEL_FILES
cfg['code'] = {f: U.sha_file(os.path.join(HERE, f)) for f in files}
if kind == 'prelabel':
    cfg.update(apply_config=APPLY, allowed_splits=['ho7b'], miswire_windows=10)
else:
    mode, root, sha, reg = sys.argv[3:7]
    assert U.sha_file(root + '/MANIFEST.json') == sha and mode in ('standin', 'real')
    cfg.update(mode=mode, bound_dir='/home/thsxw/cl999_glue_rehearsal/join_build/bound', inputs_dir=W + '/code_g1/inputs', prelabel={'root': root, 'manifest_sha256': sha},
               registered=json.load(open(reg, encoding='utf-8')), ledgers={str(s): hi[s]['ledger_dir'] for s in U.SYSTEMS}, max_restarts=0, backoff_seconds=20, warmup_stride=500,
               write_all_action_errors=False)
    if mode == 'real':
        assert len(sys.argv) == 8 and sys.argv[7] in ('A','C','OFF')
        cfg['disclosure']=sys.argv[7]
        cfg['reader'] = {'h5': '/home/thsxw/cl999_heldout_build/h5/0.h5', 'cache_dir': W + '/cache', 'cache_windows_sha256': x['cache_windows_sha256'],
                         'approval_path': HR + '/release/APPROVAL_RECORD_7B_SIGNED.md', 'approval_sha256': ap['approval']['signed']['sha256']}
    else:
        cfg.update(json.load(open(sys.argv[7], encoding='utf-8')))
        assert cfg['reader']['h5'].startswith(HR + '/standin/')
U.put_json(out, cfg)
print(kind, out, U.sha_file(out))
