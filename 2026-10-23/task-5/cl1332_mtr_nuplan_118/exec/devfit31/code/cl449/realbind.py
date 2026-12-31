"""MTR dev only. Resolve development inputs at the original site against each accepted request."""
from pathlib import Path
import hashlib
import json

from cl449 import codefiles

CANONICAL_ROOT = '/home/thsxw/cl829_mtr_policy/blindfit_real/s%d'

COMMON = {
    'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267',
    'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf',
    'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d',
    'input_list_sha256': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931',
    'split': 'dev',
}
H5_SHA256 = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
EXPECTED_FOLD_COUNTS = [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]]
SYSTEMS = {
    20261006: {'checkpoint_sha256': 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb', 'ledger_index_sha256': 'dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed'},
    20261007: {'run_id': '15404687ffde446a8234d0bc8a30dbfa', 'checkpoint_sha256': '298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b', 'ledger_index_sha256': 'cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0'},
    20261008: {'run_id': '6ed211df6bff4deaab0585426490e088', 'checkpoint_sha256': '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db', 'ledger_index_sha256': 'cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb'},
}

APPROVAL = '01a2cb57-d794-7092-84fc-5c098d2d9319'
FIT_PURPOSE = 'mtr_final_fit'
PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
SCORE = Path('/home/thsxw/cl829_mtr_scoring')
FEATURE = Path('/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211')
CACHE = '/home/thsxw/cl788/full01_20261130_s05/full/cache'
WINDOWS = '/home/thsxw/cl829_mtr_dev_input_20261212/all_01/WINDOWS.jsonl'
FEATURE_FILES_OPENED = ('MANIFEST.json', 'eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy',
                        'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')


def _paths(system):
    seed = system - 20261000
    parent = SCORE / ('dev08_c5_20261231_01' if seed == 8 else 'ledgers_20261225')
    return dict(features_dir=str(FEATURE / 'features'), folds_csv=str(FEATURE / 'folds.csv'),
                cache_dir=CACHE, input_list=WINDOWS, ledger_dir=str(parent / ('prod_formal_s%02d' % seed) / 'index'))


def _checked(path, sha):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError('development input digest: ' + Path(path).name)
    return json.loads(data)


def _wire(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')


def development_inputs(system, score_request, request_sha256):
    """In the development domain, use the accepted score request bytes and its reconciled pin.
    Return only the formal input binding and the existing groups reference. No H5 or prediction reads.
    """
    fixed = SYSTEMS[system]
    if hashlib.sha256(score_request).hexdigest() != request_sha256:
        raise ValueError('development request digest')
    q = json.loads(score_request)
    paths = _paths(system)
    if (q['split'] != 'dev' or q['formal'] != dict(path=paths['ledger_dir'], sha256=fixed['ledger_index_sha256'])
            or q['cache'] != CACHE or q['h5_sha256'] != H5_SHA256 or 'scoring' not in q['unlocks']):
        raise ValueError('wrong development score source')
    idx = Path(paths['ledger_dir'])
    manifest = _checked(FEATURE / 'features' / 'MANIFEST.json', COMMON['features_manifest_sha256'])
    if codefiles.sha256_file(paths['folds_csv']) != COMMON['folds_csv_sha256']:
        raise ValueError('fold table digest')
    index = _checked(idx / 'INDEX.json', fixed['ledger_index_sha256'])
    header = _checked(idx / 'HEADER.json', index['header_sha256'])
    model = header['model']
    if (header['packing'] != 'formal' or header['batch_size'] != 128 or len(index['windows']) != 2915
            or header['cache_sha256'] != COMMON['cache_index_sha256']
            or header['input_list_sha256'] != COMMON['input_list_sha256']
            or int(model['seed']) != system or model['checkpoint_sha256'] != fixed['checkpoint_sha256']
            or not model['run_id'] or model['run_id'] != fixed.get('run_id', model['run_id'])):
        raise ValueError('development formal identity')
    groups = q['groups']
    if system != 20261008 and groups['path'] != str(SCORE / ('rehearsal_s%02d' % (system % 100)) / 'r3_full/groups.json'):
        raise ValueError('development group alias')
    if codefiles.sha256_file(groups['path']) != groups['sha256']:
        raise ValueError('development group digest')
    inputs = dict(COMMON, **paths, **fixed)
    inputs.update(run_id=model['run_id'], ledger_header_sha256=index['header_sha256'],
                  ledger_batch_size=header['batch_size'],
                  features_files={k: manifest[k]['sha256'] for k in FEATURE_FILES_OPENED[1:]})
    return inputs, dict(path=groups['path'], sha256=groups['sha256'])


def _fit_use(system, registration, request_sha256):
    return _wire(dict(purpose=FIT_PURPOSE, system=system, split='dev', owner_message=APPROVAL, section='4.1',
                      registration_path=str(registration), registration_sha256=PLAN,
                      phrase='DEV-UNBLIND:%s:%s' % (FIT_PURPOSE, PLAN), source_request_sha256=request_sha256))


def fit_materials(system, score_request, request_sha256, *, registration, runtime,
                  publish_delay_s, publish_period_s, max_runtime_s):
    """After scoring, delta lock and first round, return the three original r3 private inputs in memory."""
    inp, groups = development_inputs(system, score_request, request_sha256)
    if codefiles.sha256_file(registration) != PLAN:
        raise ValueError('registration digest')
    root = CANONICAL_ROOT % system
    code_sha, table = codefiles.manifest(Path(__file__).resolve().parents[1])
    use = _fit_use(system, registration, request_sha256)
    lab = dict(kind='real', groups_path=groups['path'], groups_sha256=groups['sha256'],
               h5_path=json.loads(score_request)['h5_path'], h5_sha256=H5_SHA256,
               unlock_path=root + '/FIT_USE.json', unlock_sha256=hashlib.sha256(use).hexdigest(),
               release_path=root + '/RELEASE.json', registration_path=str(registration))
    b = dict(schema='cl449-blindfit-binding-v1', mode='real', system=system, run_root=root,
             inputs=inp, code=table, labels=lab, fixture=None, expected_fold_counts=EXPECTED_FOLD_COUNTS,
             runtime=runtime, publish_delay_s=publish_delay_s, publish_period_s=publish_period_s,
             max_runtime_s=max_runtime_s, source_request_sha256=request_sha256)
    raw = _wire(b)
    bsha = hashlib.sha256(raw).hexdigest()
    release = _wire(dict(schema='cl449-release-v1', system=system, binding_sha256=bsha,
                         code_manifest_sha256=code_sha, phrase='RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha)))
    return {lab['unlock_path']: use, root + '/BINDING.json': raw, lab['release_path']: release}


def real_binding_ok(b, run_root):
    """No file access. LabelFree rechecks the pinned index and the header it authenticates."""
    try:
        s = int(b['system'])
        inp, lab = b['inputs'], b['labels']
        if s not in SYSTEMS or run_root != CANONICAL_ROOT % s or b.get('run_root') != run_root:
            return False
        want = dict(COMMON, **_paths(s), **SYSTEMS[s], ledger_batch_size=128)
        use = _fit_use(s, lab['registration_path'], b['source_request_sha256'])
        return (all(inp[k] == v for k, v in want.items()) and bool(inp['run_id'])
                and lab['h5_sha256'] == H5_SHA256 and lab['unlock_sha256'] == hashlib.sha256(use).hexdigest()
                and lab['unlock_path'] == run_root + '/FIT_USE.json' and lab['release_path'] == run_root + '/RELEASE.json'
                and all(len(h) == 64 and len(bytes.fromhex(h)) == 32 for h in
                        [inp['ledger_header_sha256'], lab['groups_sha256'], b['source_request_sha256']])
                and lab['kind'] == 'real' and b['expected_fold_counts'] == EXPECTED_FOLD_COUNTS and b.get('fixture') is None)
    except (KeyError, TypeError, ValueError):
        return False
