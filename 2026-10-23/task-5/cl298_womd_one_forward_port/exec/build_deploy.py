"""Deterministic deployment tar and configs for CL298 (pattern of CL259 / CL290 build_deploy.py)."""
import base64, hashlib, io, json, os, sys, tarfile
root = os.path.dirname(os.path.abspath(__file__))
code = os.path.join(root, 'code')
BOUND = ['cl240_core.py', 'cl240_run.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py', 'cl245_core.py', 'cl245_run.py',
         'cl247_core.py', 'cl248_core.py', 'cl253_core.py', 'cl253_run.py', 'cl259_core.py', 'cl290_core.py', 'cl290_run.py',
         'adapters.py', 'analysis_core.py', 'features.py', 'prepare_womd.py', 'stand_in.py']
OWN = ['cl298_core.py', 'cl298_b.py', 'cl298_c.py']
TESTS = ['tests/test_cl259.py', 'tests/test_cl298.py', 'tests/stub_real_b.py']
N = '/home/thsxw/cl131/cl298_womd_port'


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha_f(p):
    return sha_b(open(p, 'rb').read())


bound_sha = {f: sha_f(os.path.join(code, f)) for f in BOUND + OWN}
C2 = '/home/thsxw/cl131/formal_s20261007'
V12 = '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'
common = {
    'bound_code_sha256': bound_sha, 'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26',
    'v12_code': V12, 'features': '/home/thsxw/cl131/policy_pipeline_v1_0/features', 'cache': C2 + '/cache_v2',
    'h5': '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5', 'chunk': 64,
    'seeds': [{'system': 20261006, 'ledger': '/home/thsxw/cl131/formal_s20261006/ledger', 'unlock': '/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json'},
              {'system': 20261007, 'ledger': '/home/thsxw/cl131/formal_s20261007/ledger', 'unlock': '/home/thsxw/cl131/cl151_scoring/unlock_scoring.json'},
              {'system': 20261008, 'ledger': '/home/thsxw/cl131/formal_s20261008/ledger', 'unlock': '/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json'}],
    'files': {
        'cl162_core.py': [V12 + '/cl162/core.py', '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60'],
        'cl162_features_v1.py': [V12 + '/cl162/features_v1.py', 'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5'],
        'cache_v2_HEADER.json': [C2 + '/cache_v2/HEADER.json', 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'],
        '20261006_ledger_header': ['/home/thsxw/cl131/formal_s20261006/ledger/HEADER.json', '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491'],
        '20261007_ledger_header': ['/home/thsxw/cl131/formal_s20261007/ledger/HEADER.json', '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e'],
        '20261008_ledger_header': ['/home/thsxw/cl131/formal_s20261008/ledger/HEADER.json', '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42'],
        '20261006_unlock': ['/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json', 'a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0'],
        '20261007_unlock': ['/home/thsxw/cl131/cl151_scoring/unlock_scoring.json', 'b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653'],
        '20261008_unlock': ['/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json', '861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510'],
    },
}
cfg_b = dict(common, workers=4)
cfg_b_real = dict(cfg_b, access_entry_copy=N + '/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md', refs={
    'cl259_per_window': {s: ['/home/thsxw/cl131/cl259_dirprior/real/out/PER_WINDOW_s%s.csv' % s, h] for s, h in (
        ('20261006', 'c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15'),
        ('20261007', 'a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025'),
        ('20261008', '9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5'))},
    'cl259_summary': ['/home/thsxw/cl131/cl259_dirprior/real/out/SUMMARY.json', '937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b'],
    'cl290_per_window': {s: ['/home/thsxw/cl131/cl290_ownswap/real/out/PER_WINDOW_s%s.csv' % s, h] for s, h in (
        ('20261006', '0fe2a20c05a5507501b8d232ba8c157fdd999f0b045ccfa9d49dc622ff3464d6'),
        ('20261007', 'a646a76e8d72b8480e1b8add9119b4221c590ccb18c006afdb9b208fab73fcd6'),
        ('20261008', '4bdc91a9c3db8e0eddd0ac9f5242b56e2e8dc38b9b5a2c5a51ba6788c8f92d62'))},
    'cl290_summary': ['/home/thsxw/cl131/cl290_ownswap/real/out/SUMMARY.json', 'bd0b169b501afcd085a3eda7a275b7b9ad2c83fc8b638585d6101ea54c0f9dab']})
W = '/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port'
cfg_c = {'bound_code_sha256': bound_sha, 'tools_sha256': common['tools_sha256'], 'workers': 8, 'chunk': 64,
         'womd_feature_dir': W, 'womd_seeds': [20261006, 20261007],
         'womd_files': {'FOLDS_WOMD.csv': [W + '/FOLDS_WOMD.csv', '400fcf4769ed723feec129e0d8dc5e03de3024de320c1d0481bd93a2d104a064'],
                        'FEATURES_WOMD_HISTORY.csv': [W + '/FEATURES_WOMD_HISTORY.csv', '2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792'],
                        'FEATURES_WOMD_S0_s20261006.csv': [W + '/FEATURES_WOMD_S0_s20261006.csv', '7dfd7efe064b55ece4864206552e35d284a6c869a5c867acb48b6d407ce61276'],
                        'FEATURES_WOMD_S0_s20261007.csv': [W + '/FEATURES_WOMD_S0_s20261007.csv', '9e355d5ca2fd95a7497dec3b094ea36003a1fe608aed9966b66866ef0ea435ba']}}
cfgs = {'config_b_dry.json': cfg_b, 'config_b_real.json': cfg_b_real, 'config_c.json': cfg_c}
blobs = {}
for nm, c in cfgs.items():
    b = (json.dumps(c, indent=1, sort_keys=True) + '\n').encode()
    open(os.path.join(code, nm), 'wb').write(b)
    blobs[nm] = b
names = BOUND + OWN + TESTS + sorted(cfgs)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in names:
        data = blobs[n] if n in blobs else open(os.path.join(code, n), 'rb').read()
        ti = tarfile.TarInfo(n); ti.size = len(data); ti.mtime = 1795392000; ti.mode = 0o644
        t.addfile(ti, io.BytesIO(data))
tarname = sys.argv[1]
open(os.path.join(root, tarname), 'wb').write(buf.getvalue())
tsha = sha_b(buf.getvalue())
lines = [tsha + '  ' + tarname]
with tarfile.open(fileobj=io.BytesIO(buf.getvalue())) as t:
    for m in t.getmembers():
        lines.append(sha_b(t.extractfile(m).read()) + '  ' + m.name)
open(os.path.join(root, tarname + '.sha256'), 'w', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
if len(sys.argv) > 3:
    tpl = open(os.path.join(root, 'remote', sys.argv[2]), encoding='utf-8').read()
    out = tpl.replace('__B64__', base64.b64encode(buf.getvalue()).decode()).replace('__TARSHA__', tsha)
    open(os.path.join(root, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n').write(out)
