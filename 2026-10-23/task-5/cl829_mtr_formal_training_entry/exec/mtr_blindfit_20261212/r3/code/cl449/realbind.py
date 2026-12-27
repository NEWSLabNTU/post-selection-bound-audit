"""Fixed identities of the real MTR nuPlan blind fit.  Standard library only.  A system whose formal ledger is not yet bound holds None
and refuses every real binding, as does a missing group map."""
CANONICAL_ROOT = '/home/thsxw/cl829_mtr_policy/blindfit_real/s%d'

COMMON = {
    'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267',
    'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf',
    'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d',
    'input_list_sha256': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931',
    'split': 'dev',
}
H5_SHA256 = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
GROUPS_SHA256 = None
EXPECTED_FOLD_COUNTS = [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]]
PER_SYSTEM = ('run_id', 'checkpoint_sha256', 'ledger_header_sha256', 'ledger_index_sha256')
SYSTEMS = {s: dict.fromkeys(PER_SYSTEM + ('unlock_sha256',)) for s in (20261006, 20261007, 20261008)}


def real_binding_ok(b, run_root):
    """True only when a real binding names this system's canonical root and every fixed identity, all of them filled."""
    try:
        s = int(b['system'])
        inp, lab = b['inputs'], b['labels']
        if s not in SYSTEMS or run_root != CANONICAL_ROOT % s or b.get('run_root') != run_root:
            return False
        want = dict(COMMON, **{k: SYSTEMS[s][k] for k in PER_SYSTEM})
        labels = {'h5_sha256': H5_SHA256, 'groups_sha256': GROUPS_SHA256, 'unlock_sha256': SYSTEMS[s]['unlock_sha256']}
        if any(v is None for v in list(want.values()) + list(labels.values())):
            return False
        return (all(inp[k] == v for k, v in want.items()) and all(lab[k] == v for k, v in labels.items())
                and lab['kind'] == 'real' and b['expected_fold_counts'] == EXPECTED_FOLD_COUNTS and b.get('fixture') is None)
    except (KeyError, TypeError, ValueError):
        return False
