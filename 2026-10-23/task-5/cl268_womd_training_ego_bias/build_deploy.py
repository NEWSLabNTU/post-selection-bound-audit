"""Deterministic CL268 deploy tar + stage-1 launch script.  usage: python build_deploy.py VERSION"""
import base64
import hashlib
import io
import json
import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
ver = sys.argv[1]
H = '/home/thsxw/cl131/cl268_trbias'
E = '/mnt/evo/thsxw/womd_train/cl268_trbias'
V = '%s/%s' % (H, ver)
R2 = '/home/thsxw/womd_training/cl213/restart_v2'
BOUND = {}
for line in open(os.path.join(HERE, 'SHA256SUMS_BOUND.txt'), encoding='utf-8'):
    d, p = line.split()
    BOUND[p] = d

files = {}
for n in ('cl254_train.py', 'cl254_core.py', 'cl240_core.py', 'cl243_core.py', 'cl244_core.py', 'cl247_core.py'):
    b = open(os.path.join(T5, 'cl254_training_split_bias', 'code', n), 'rb').read()
    assert hashlib.sha256(b).hexdigest() == BOUND['cl254_training_split_bias/code/' + n], n
    files['code/' + n] = b
for n in ('cl268_train_womd.py', 'test_cl268.py'):
    b = open(os.path.join(HERE, 'code', n), 'rb').read()
    assert b'\r\n' not in b, n
    files['code/' + n] = b
cfg = {
    'spec_sha256': 'c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc',
    'train_configs': [{'path': '%s/womd-s%d-v2/configs/womd-s%d-v2.json' % (R2, s, s), 'sha256': h} for s, h in (
        (20261006, '9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa'),
        (20261007, '78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4'),
        (20261008, '2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61'))],
    'n_roots': 100, 'h_count_total': 486484,
    'identity_root': '/mnt/evo/thsxw/womd_train/converted_v2',
    'tools_dir': '/home/thsxw/cl131/formal_s20261008/code',
    'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26',
    'bound_code_sha256': {n: BOUND['cl254_training_split_bias/code/' + n] for n in
                          ('cl254_train.py', 'cl254_core.py', 'cl240_core.py', 'cl243_core.py', 'cl244_core.py', 'cl247_core.py')},
    'min_free_bytes': 70 * (1 << 30),
    'batch_size': 128, 'min_free_gib': 8, 'matmul_precision': 'highest', 'device': None,
    'seeds': [{'system': 20261006, 'run_dir': R2 + '/womd-s20261006-v2',
               'expect_ckpt_sha256': '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567'},
              {'system': 20261007, 'run_dir': R2 + '/womd-s20261007-v2',
               'expect_ckpt_sha256': '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d'},
              {'system': 20261008, 'run_dir': R2 + '/womd-s20261008-v2'}],
}
files['config_cl268.json'] = (json.dumps(cfg, indent=1, sort_keys=True) + '\n').encode()

buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as tf:
    for n in sorted(files):
        ti = tarfile.TarInfo(n)
        ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(files[n]), 0, 0o644, 0, 0, '', ''
        tf.addfile(ti, io.BytesIO(files[n]))
tar = buf.getvalue()
tsha = hashlib.sha256(tar).hexdigest()
open(os.path.join(HERE, 'deploy_cl268_%s.tar' % ver), 'wb').write(tar)
lines = ['%s  %s' % (hashlib.sha256(files[n]).hexdigest(), n) for n in sorted(files)] + ['%s  deploy_cl268_%s.tar' % (tsha, ver)]
open(os.path.join(HERE, 'deploy_cl268_%s.sha256' % ver), 'w', newline='\n').write('\n'.join(lines) + '\n')
tpl = open(os.path.join(HERE, 'remote', 's2_stage1.template.sh'), encoding='utf-8').read()
out = tpl.replace('__VER__', ver).replace('__TARSHA__', tsha).replace('__B64__', base64.b64encode(tar).decode())
open(os.path.join(HERE, 'remote', 's2_stage1_%s.sh' % ver), 'w', newline='\n').write(out)
print(tsha)
print('\n'.join(lines))
