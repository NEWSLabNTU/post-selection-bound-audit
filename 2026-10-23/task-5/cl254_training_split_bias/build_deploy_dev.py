"""Deterministic deploy tar for the dev machine (241).  usage: build_deploy_dev.py VERSION"""
import hashlib
import io
import json
import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
ver = sys.argv[1]
N = '/home/thsxw/cl131/cl254_trainbias'
V = '%s/%s' % (N, ver)
SPEC = 'a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb'


def sha(b):
    return hashlib.sha256(b).hexdigest()


files = {}
for n in ('cl240_core.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py'):
    files['code/' + n] = open(os.path.join(T5, 'cl248_forward_information', 'code', n), 'rb').read()
files['code/cl247_core.py'] = open(os.path.join(T5, 'cl247_bias_audit_native_rerank', 'code', 'cl247_core.py'), 'rb').read()
for n in ('cl254_core.py', 'cl254_dev.py', 'cl254_pack.py', 'tests/test_cl254.py'):
    files['code/' + n] = open(os.path.join(HERE, 'code', n), 'rb').read().replace(b'\r\n', b'\n')
files['code/tests/__init__.py'] = b''
files['a3_783.csv'] = open(os.path.join(T5, 'cl133_dev_to_241_and_783', 'evidence', 'step2', 'a3_783.csv'), 'rb').read()
cfg = json.load(open(os.path.join(T5, 'cl248_forward_information', 'code', 'config_real.json'), encoding='utf-8'))
for k in ('amendment_sha256', 'cl245_summary', 'cl245_summary_dry', 'cl244_summary'):
    cfg.pop(k, None)
for k in ('cl245_SUMMARY.json', 'cl245_dry_SUMMARY.json', 'cl244_SUMMARY.json'):
    cfg['files'].pop(k, None)
cfg['spec_sha256'] = SPEC
cfg['a3_783'] = V + '/a3_783.csv'
cfg['a3_783_sha256'] = sha(files['a3_783.csv'])
files['config_real.json'] = (json.dumps(cfg, indent=1, sort_keys=True) + '\n').encode()
files['config_dry.json'] = (json.dumps(dict(cfg, dryrun={'note': 'synthetic stand-in truth; H5Truth is not constructed'}),
                                       indent=1, sort_keys=True) + '\n').encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in sorted(files):
        ti = tarfile.TarInfo(n); ti.size = len(files[n]); ti.mtime = 1793000000; ti.mode = 0o644
        t.addfile(ti, io.BytesIO(files[n]))
out = os.path.join(HERE, 'deploy_cl254_dev_%s.tar' % ver)
open(out, 'wb').write(buf.getvalue())
lines = ['%s  deploy_cl254_dev_%s.tar' % (sha(buf.getvalue()), ver)] + ['%s  %s' % (sha(files[n]), n) for n in sorted(files)]
open(os.path.join(HERE, 'deploy_cl254_dev_%s.sha256' % ver), 'w', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
