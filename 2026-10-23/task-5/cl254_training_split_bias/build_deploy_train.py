"""Deterministic deploy tar for the training-split machine (243).  usage: build_deploy_train.py VERSION [fake]"""
import hashlib
import io
import json
import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
ver = sys.argv[1]
N = '/mnt/disk1/thsxw/cl254_trainbias'
V = '%s/%s' % (N, ver)
B = '/mnt/disk1/thsxw/unitraj_av2_v1'
SPEC = 'a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb'
TOOLS = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'


def sha(b):
    return hashlib.sha256(b).hexdigest()


files = {}
for n in ('cl240_core.py', 'cl243_core.py', 'cl244_core.py'):
    files['code/' + n] = open(os.path.join(T5, 'cl248_forward_information', 'code', n), 'rb').read()
files['code/cl247_core.py'] = open(os.path.join(T5, 'cl247_bias_audit_native_rerank', 'code', 'cl247_core.py'), 'rb').read()
for n in ('cl254_core.py', 'cl254_train.py', 'tests/test_cl254.py'):
    p = os.path.join(HERE, 'code', n)
    if os.path.exists(p):
        files['code/' + n] = open(p, 'rb').read()
files['code/tests/__init__.py'] = b''
cdir = os.path.join(T5, 'cl131_post_seed2_tools', 'tools', 'cl131')
for n in sorted(os.listdir(cdir)):
    if n.endswith('.py'):
        files['cl131/' + n] = open(os.path.join(cdir, n), 'rb').read()
files['bound_seed2.json'] = open(os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'bound_seed2.json'), 'rb').read()
for f in list(files):
    if b'\r\n' in files[f] and f.startswith('code/cl254'):
        files[f] = files[f].replace(b'\r\n', b'\n')
roots = json.load(open(os.path.join(T5, 'cl128_seed2_launch_241', 'formal_241_corun', 'out', 'formal-s20261007-v1',
                                    'job_payload.00000000_04_00.0.json'), encoding='utf-8'))['roots']
CK = B + '/backup/nuplan_formal_ckpt_2026-11-17'
cfg = {
    'spec_sha256': SPEC, 'tools_sha256': TOOLS, 'ego_id': 'ego',
    'roots': [{'root_id': r['root_id'], 'h_count': r['h_count'], 'h5': '%s/data/h5_trainorder/%s/0.h5' % (B, r['root_id'])} for r in roots],
    'unitraj_root': B + '/repos/UniTraj', 'bound_json': V + '/bound_seed2.json',
    'seeds': [{'system': 20261006, 'ckpt': CK + '/s20261006/epoch=100-b067089d59cd14d7d.ckpt',
               'ckpt_sha256': '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70'},
              {'system': 20261007, 'ckpt': CK + '/s20261007/epoch=100-b32f9d9371c094e85.ckpt',
               'ckpt_sha256': 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'},
              {'system': 20261008, 'ckpt': CK + '/s20261008/epoch=100-b64f61b32ff894cdf.ckpt',
               'ckpt_sha256': '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381'}],
    'device': 'cuda:0', 'matmul_precision': 'highest', 'batch_size': 128, 'min_free_gib': 8, 'wait_dev_table_hours': 12,
    'recording_source': 'none',
    'files': {n: [V + '/' + n, sha(files[n])] for n in ('code/cl240_core.py', 'code/cl243_core.py', 'code/cl244_core.py',
                                                        'code/cl247_core.py', 'code/cl254_core.py', 'bound_seed2.json')},
}
files['config_train.json'] = (json.dumps(cfg, indent=1, sort_keys=True) + '\n').encode()
dry = dict(cfg, fake_model=True, wait_dev_table_hours=3,
           roots=[{'root_id': 'synth-a', 'h_count': 600, 'h5': V + '/dry/synth_a.h5'}, {'root_id': 'synth-b', 'h_count': 450, 'h5': V + '/dry/synth_b.h5'}])
files['config_dry.json'] = (json.dumps(dry, indent=1, sort_keys=True) + '\n').encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in sorted(files):
        ti = tarfile.TarInfo(n); ti.size = len(files[n]); ti.mtime = 1795392000 if ver == 'v1' else 1793000000; ti.mode = 0o644
        t.addfile(ti, io.BytesIO(files[n]))
out = os.path.join(HERE, 'deploy_cl254_train_%s.tar' % ver)
open(out, 'wb').write(buf.getvalue())
lines = ['%s  deploy_cl254_train_%s.tar' % (sha(buf.getvalue()), ver)] + ['%s  %s' % (sha(files[n]), n) for n in sorted(files)]
open(os.path.join(HERE, 'deploy_cl254_train_%s.sha256' % ver), 'w', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
