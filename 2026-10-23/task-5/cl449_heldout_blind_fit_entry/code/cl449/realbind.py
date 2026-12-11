"""Fixed identities of the real blind fit (spec v0.2 section 1; CL449 review finding 1 and 4).  Standard library only.

In real mode the supervisor checks the binding against these values before it follows any input path, and the run root
must be the one canonical root of the system.  Stand-in bindings are not subject to this table (their inputs are synthetic)
but can never be real: a real binding whose identities differ from this table is refused.
"""
CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'

COMMON = {
    'features_manifest_sha256': '9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed',
    'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf',
    'cache_header_sha256': 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002',
    'cache_windows_sha256': '0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57',
    'cache_header_canonical_sha256': '91c191dc78ac30a13d6c0774d49b27d819495e6ea20ede17090971c6a514f859',
    'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26',
    'split': 'dev',
}
H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'
EXPECTED_FOLD_COUNTS = [[10, 47, 940, 685], [9, 34, 680, 592], [9, 27, 540, 475], [7, 23, 455, 441], [5, 15, 300, 262]]
SYSTEMS = {
    20261006: {'checkpoint_filename': 'epoch=100-b067089d59cd14d7d.ckpt',
               'checkpoint_sha256': '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70',
               'ledger_header_sha256': '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491',
               'ledger_index_sha256': 'f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14',
               'unlock_sha256': 'a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0'},
    20261007: {'checkpoint_filename': 'epoch=100-b32f9d9371c094e85.ckpt',
               'checkpoint_sha256': 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645',
               'ledger_header_sha256': '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
               'ledger_index_sha256': 'c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d',
               'unlock_sha256': 'b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653'},
    20261008: {'checkpoint_filename': 'epoch=100-b64f61b32ff894cdf.ckpt',
               'checkpoint_sha256': '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381',
               'ledger_header_sha256': '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42',
               'ledger_index_sha256': 'be8b9ed2244d82e9284d888c8d67a50c1d2c0a72658f07a8f668ca8b21765da2',
               'unlock_sha256': '861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510'},
}


def real_binding_ok(b, run_root):
    """True only when a real binding names this system's canonical root and every fixed identity."""
    try:
        s = int(b['system'])
        inp, lab = b['inputs'], b['labels']
        if s not in SYSTEMS or run_root != CANONICAL_ROOT % s or b.get('run_root') != run_root:
            return False
        for k, v in COMMON.items():
            if inp[k] != v:
                return False
        for k in ('checkpoint_filename', 'checkpoint_sha256', 'ledger_header_sha256', 'ledger_index_sha256'):
            if inp[k] != SYSTEMS[s][k]:
                return False
        return (lab['kind'] == 'real' and lab['h5_sha256'] == H5_SHA256 and lab['unlock_sha256'] == SYSTEMS[s]['unlock_sha256']
                and b['expected_fold_counts'] == EXPECTED_FOLD_COUNTS and b.get('fixture') is None)
    except (KeyError, TypeError, ValueError):
        return False
