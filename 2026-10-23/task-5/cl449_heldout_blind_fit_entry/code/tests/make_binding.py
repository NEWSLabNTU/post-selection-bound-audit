"""Write the binding of one formal system for the CL449 blind-fit entry (label-free preparation tool).

usage: python -B tests/make_binding.py CODE_ROOT SYSTEM OUT_JSON standin FAMILY LABEL_SEED DELAY_S PERIOD_S MAX_RUNTIME_S
       python -B tests/make_binding.py CODE_ROOT SYSTEM OUT_JSON real RELEASE_PATH DELAY_S PERIOD_S MAX_RUNTIME_S  (template;
       the run root is the canonical cl449.realbind root of the system)

Hashes every bound label-free input and refuses (exit 3, nothing written) unless each digest equals the spec v0.2
section-1 value.  The dev H5 is never opened here; in real mode its path and digest are copied from the spec and the
per-seed unlock file is hashed (it is a small JSON gate file, not truth).
"""
import hashlib
import json
import os
import subprocess
import sys

B = '/home/thsxw/cl131'
SPEC = {   # system: (checkpoint filename, checkpoint SHA, ledger HEADER.json SHA, LEDGER.jsonl SHA, unlock path, unlock SHA)
    20261006: ('epoch=100-b067089d59cd14d7d.ckpt', '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70',
               '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491',
               'f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14',
               B + '/formal_s20261006/cl182/unlock_scoring.json',
               'a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0'),
    20261007: ('epoch=100-b32f9d9371c094e85.ckpt', 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645',
               '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
               'c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d',
               B + '/cl151_scoring/unlock_scoring.json',
               'b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653'),
    20261008: ('epoch=100-b64f61b32ff894cdf.ckpt', '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381',
               '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42',
               'be8b9ed2244d82e9284d888c8d67a50c1d2c0a72658f07a8f668ca8b21765da2',
               B + '/formal_s20261008/cl167/unlock_scoring.json',
               '861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510'),
}
FEATURES = B + '/policy_pipeline_v1_0/features'
FEATURES_MANIFEST = '9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed'
FOLDS = B + '/policy_pipeline_v1_2_cl224/supp01/code/inputs/folds.csv'
FOLDS_SHA = '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf'
CACHE = B + '/formal_s20261007/cache_v2'
CACHE_HEADER = 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'
CACHE_WINDOWS = '0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57'
CACHE_CANON = '91c191dc78ac30a13d6c0774d49b27d819495e6ea20ede17090971c6a514f859'
TOOLS = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
H5 = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5'
H5_SHA = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'
COUNTS = [[10, 47, 940, 685], [9, 34, 680, 592], [9, 27, 540, 475], [7, 23, 455, 441], [5, 15, 300, 262]]
OPENED = ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy', 'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def need(c, what):
    if not c:
        print('REFUSED: %s' % what)
        sys.exit(3)


def main(a):
    code, system, out, mode = a[1], int(a[2]), a[3], a[4]
    ck, cksha, lh, li, unlock, unlock_sha = SPEC[system]
    led = '%s/formal_s%d/ledger' % (B, system)
    need(sha(os.path.join(FEATURES, 'MANIFEST.json')) == FEATURES_MANIFEST, 'features manifest')
    man = json.load(open(os.path.join(FEATURES, 'MANIFEST.json'), encoding='utf-8'))
    for nm in OPENED:
        need(sha(os.path.join(FEATURES, nm)) == man[nm]['sha256'], nm)
    need(sha(FOLDS) == FOLDS_SHA, 'folds')
    need(sha(os.path.join(CACHE, 'HEADER.json')) == CACHE_HEADER, 'cache header')
    need(sha(os.path.join(CACHE, 'WINDOWS.jsonl')) == CACHE_WINDOWS, 'cache windows')
    need(sha(os.path.join(led, 'HEADER.json')) == lh, 'ledger header')
    need(sha(os.path.join(led, 'LEDGER.jsonl')) == li, 'ledger index')
    sys.path.insert(0, code)
    from cl449 import codefiles
    _, table = codefiles.manifest(code)
    q = subprocess.run([PY, '-I', '-B', '-c', 'import torch,numpy;print(torch.__version__);print(torch.version.cuda);'
                        'print(numpy.__version__);print(torch.cuda.get_device_name(0))'], capture_output=True,
                       env={'PATH': '/usr/bin:/bin', 'CUDA_VISIBLE_DEVICES': '0'}).stdout.decode().split('\n')
    b = {'schema': 'cl449-blindfit-binding-v1', 'system': system, 'mode': mode, 'fixture': None,
         'code': table,
         'runtime': {'threads': 4, 'device': 'cuda:0', 'device_name': q[3], 'cuda_visible_devices': '0',
                     'cublas_workspace_config': ':4096:8', 'torch': q[0], 'cuda': q[1], 'numpy': q[2]},
         'expected_fold_counts': COUNTS,
         'inputs': {'features_dir': FEATURES, 'features_manifest_sha256': FEATURES_MANIFEST,
                    'features_files': {nm: man[nm]['sha256'] for nm in OPENED},
                    'folds_csv': FOLDS, 'folds_csv_sha256': FOLDS_SHA, 'split': 'dev',
                    'cache_dir': CACHE, 'cache_header_sha256': CACHE_HEADER, 'cache_windows_sha256': CACHE_WINDOWS,
                    'cache_header_canonical_sha256': CACHE_CANON, 'ledger_dir': led, 'ledger_header_sha256': lh,
                    'ledger_index_sha256': li, 'ledger_batch_size': 128, 'checkpoint_filename': ck,
                    'checkpoint_sha256': cksha, 'tools_sha256': TOOLS}}
    if mode == 'standin':
        b['labels'] = {'kind': 'standin', 'family': a[5], 'label_seed': int(a[6])}
        b['publish_delay_s'], b['publish_period_s'], b['max_runtime_s'] = int(a[7]), int(a[8]), int(a[9])
    else:
        from cl449 import realbind
        need(sha(unlock) == unlock_sha, 'unlock')
        b['labels'] = {'kind': 'real', 'release_path': a[5], 'unlock_path': unlock, 'unlock_sha256': unlock_sha,
                       'h5_path': H5, 'h5_sha256': H5_SHA}
        b['publish_delay_s'], b['publish_period_s'], b['max_runtime_s'] = int(a[6]), int(a[7]), int(a[8])
        b['run_root'] = realbind.CANONICAL_ROOT % system
        need(realbind.real_binding_ok(b, b['run_root']), 'real binding against cl449.realbind')
    raw = (json.dumps(b, indent=1, sort_keys=True) + '\n').encode('utf-8')
    with open(out, 'wb') as f:
        f.write(raw)
    print('binding %s %s' % (hashlib.sha256(raw).hexdigest(), out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
