"""CL999G supplement 04: the held-out label-join entry (dispatch CL999G 99b886da section 1, supplements 04 and 05).

usage: python -I -B join_entry.py CONFIG CONFIG_SHA256 PRIVATE_ROOT
v03 supersedes v02 f25f10a3 (run at #6531/#6538): handoff.load returns (arrays, identity, layout); the arrays are
unpacked, validate_binding_values is applied and the identity system must match.
v02 supersedes v01 4382a1b7 (run once in rehearsal at #6526, refused at load): CODE_R3 binds the whole code_r3 tree
of record #6519; CONFIG and PRIVATE_ROOT must be absolute paths (exit 2, nothing written, otherwise).
Order (nothing skipped):
  1. PRIVATE_ROOT is created (must not exist); file descriptors 1 and 2 are redirected into it, so the process prints
     nothing; the config must hash to CONFIG_SHA256.
  2. every module is loaded from the bound roots and checked by digest; identity.json (module digests, a1 and v0/L
     seal digests) is written into PRIVATE_ROOT.
  3. a1 seal, three ways: seal_manifest.json against the bound digest; every listed file against the manifest;
     PUBLIC.json and read.trace against their bound digests.
  4. v0/L seal: v0L_manifest.json against the bound digest; its listed files; schema, the a1 manifest it names, its
     keys equal to the a1 keys key by key, and its L band equal to every system's sealed cells.L_band.
  5. pass P0 (label-free): ledgers against the sealed bindings, every action identity, the pre-label rows; the
     requested key count equal to the sealed coverage counts.  Any refusal in 3-5 exits 2 before the reader exists.
  6. the reader (ho7b_join_reader.py, held-out mode) checks approval, release and cache, writes the first half of
     the access record, checks the H5 digest, opens once, reads every eligible window once (30 frames), closes.
  7. read count against the coverage; 30-frame masks reconciled (a mismatch keeps population and denominators; the
     window's losses become NaN so the affected outputs are NA with reasons).
  8. pass P1 losses; the registered outputs (join_registered), each written to registered/ and sealed by
     registered_manifest.json; only then the supplementary analysis (join_supp), which needs the seal receipt.
  9. PUBLIC.json {windows_read, a1_seal_manifest_sha256, registered_manifest_sha256, supplementary_skipped};
     the second half of the access record with the final exit code.
exit: 0 done; 2 refused or failed before the H5 was opened (no label read); 3 failed after the H5 was opened
(details only in PRIVATE_ROOT/failure.json).
Real mode binds the constants below and ignores no check; rehearsal mode takes stand-in digests from the config,
requires a stand-in reader binding and refuses the real held-out H5 digest.
"""

import hashlib
import importlib.util
import json
import math
import os
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEMS = (20261006, 20261007, 20261008)
REAL_A1 = {'seal_manifest_sha256': '5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf',
           'public_sha256': '3d3ca7b52ce417ad2e765f8de4f628ec2f9badd328792d575a480ef8a6fd6f33',
           'trace_sha256': '294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8'}
REAL_V0L_MANIFEST = '3b6b5bcdb8adfcbd96da1dddc602a8475dbfa0ee8f7d279fb536faa383eb6b59'
REAL_SPLIT_DAYS = 243
V0L_SCHEMA = 'cl999g-v0-L-v1'
PUBLIC_FIELDS = ('a1_seal_manifest_sha256', 'registered_manifest_sha256', 'supplementary_skipped', 'windows_read')
CODE_R3 = {
    'displacement.py': '7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6',
    'prelabel.py': '0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1',
    'handoff.py': '0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978',
    'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
    'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
    'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
    'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db',
    'cl248_core.py': '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de',
    'cl253_core.py': 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2',
    'cl131/__init__.py': '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
    'cl131/common.py': '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
    'cl131/cache_build.py': 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3',
    'cl131/invariants.py': 'd63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0',
    'cl131/ledger.py': '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5',
    'cl131/semantics.py': 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289',
    'cl131/speed.py': '795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2',
    'cl131/scoring.py': '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231',
    # v02: the rest of the code_r3 tree exactly as listed by sha256sum at record #6519 (12-08, before any run).  v01
    # bound only the files named above and refused at load (cl131.native_rows, imported by the bound ledger).
    'actions.py': '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4',
    'anchor_keys_v1.py': '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e',
    'apply_heldout_r3.py': '93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824',
    'cl131/lw_report.py': 'a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4',
    'cl131/model_adapter.py': '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb',
    'cl131/native_rows.py': 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa',
    'cl131/predictor_quality.py': 'e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e',
    'cl162/core.py': '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60',
    'cl162/features_v1.py': 'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5',
    'cl162/__init__.py': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    'cl259_core.py': '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
    'cl449/__init__.py': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    'cl449/inputs.py': '14c2502820994812c5d12ec948f116c9485344597e5fb7b897f1cbc7667aa3e0',
    'coverage_v1.py': '926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156',
    'first_round_refs.py': 'a70bbb59888034f92080c986fdea61a15240790fdce65c0dfd51397224c8155b',
    'load_heldout.py': '04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300',
    'prejoin.py': '48fb4c1fbadd5172b0792796f4836a63ce814f29bbf1de6821ace1dafdfa68d4',
    'read_isolation_retry.py': '3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e',
}
BOUND = {
    'postlabel_analysis.py': '37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e',
    'day_bands.py': '6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4',
    'bands.py': '9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e',
    'postlabel.py': '1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66',
    'cl485_core.py': '67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685',
    'cl474_core.py': '5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945',
}
INPUTS = {
    'stat_inference.py': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
    'cl162/__init__.py': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
    'cl162/core.py': '44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca',
    'cl162/report.py': '96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa',
}
READER = {'ho7b_join_reader.py': 'e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5'}
OWN = ('join_entry.py', 'join_labels.py', 'join_registered.py', 'join_stats.py', 'join_supp.py')


class Refused(Exception):
    """Refusal before any label read."""


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def need(cond, why):
    if not cond:
        raise Refused(why)


# ---------------------------------------------------------------------------------------------------- private files
class Private:
    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir(mode=0o700)
        self.events = (self.root / 'events.jsonl').open('x', encoding='utf-8')

    def event(self, step, **detail):
        self.events.write(json.dumps({'t': time.monotonic(), 'step': step, **detail}, sort_keys=True) + '\n')
        self.events.flush()

    def write_json(self, rel, value):
        path = self.root / rel
        path.parent.mkdir(mode=0o700, exist_ok=True)
        data = (json.dumps(strict(value), ensure_ascii=False, sort_keys=True, separators=(',', ':'),
                           allow_nan=False) + '\n').encode('utf-8')
        with path.open('xb') as out:
            out.write(data)
        return sha_bytes(data)


def strict(v):
    import numpy as np
    if isinstance(v, dict):
        return {str(k): strict(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [strict(x) for x in v]
    if isinstance(v, (set, frozenset)):
        return sorted(strict(x) for x in v)
    if isinstance(v, np.ndarray):
        return strict(v.tolist())
    if isinstance(v, np.generic):
        return strict(v.item())
    if isinstance(v, float) and not math.isfinite(v):
        return 'NaN' if math.isnan(v) else ('Infinity' if v > 0 else '-Infinity')
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    return repr(v)


# ---------------------------------------------------------------------------------------------------- step 2
def load_bound_modules(cfg):
    """Import every module from the bound roots and check each file by digest; returns (namespace, identity)."""
    roots = {'code_r3': (Path(cfg['code_r3']), CODE_R3), 'bound': (Path(cfg['bound_dir']), BOUND),
             'inputs': (Path(cfg['inputs_dir']), INPUTS), 'code_g4': (HERE, READER)}
    digests = {}
    for label, (root, table) in roots.items():
        for rel, want in table.items():
            got = sha_file(root / rel)
            need(got == want, 'bound module digest differs: %s/%s' % (label, rel))
            digests['%s/%s' % (label, rel)] = got
    for rel in OWN:
        digests['code_g4/' + rel] = sha_file(HERE / rel)
    sys.path[:0] = [str(HERE), str(roots['bound'][0]), str(roots['code_r3'][0])]
    ns = type('Modules', (), {})()
    import numpy  # noqa: F401
    import displacement, prelabel, bands, postlabel, day_bands, postlabel_analysis  # noqa: E401
    import cl240_core, cl247_core, cl253_core, cl485_core, handoff  # noqa: E401
    from cl131 import ledger
    import ho7b_join_reader
    import join_labels, join_registered, join_stats, join_supp  # noqa: E401,F401
    inputs = roots['inputs'][0]
    spec = importlib.util.spec_from_file_location('cl162reg', inputs / 'cl162' / '__init__.py',
                                                  submodule_search_locations=[str(inputs / 'cl162')])
    pkg = importlib.util.module_from_spec(spec)
    sys.modules['cl162reg'] = pkg
    spec.loader.exec_module(pkg)
    import importlib as il
    report = il.import_module('cl162reg.report')
    core = il.import_module('cl162reg.core')
    stat = report.load_stat_inference(str(inputs / 'stat_inference.py'))
    allowed = {}
    for label, (root, table) in roots.items():
        for rel in table:
            allowed[os.path.realpath(str(root / rel))] = table[rel]
    for rel in OWN:
        allowed[os.path.realpath(str(HERE / rel))] = digests['code_g4/' + rel]
    loaded = {}
    watched = [os.path.realpath(str(r[0])) for r in roots.values()]
    for name, mod in list(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if not f:
            continue
        real = os.path.realpath(f)
        if name == '__main__':
            loaded['__main__'] = {'file': os.path.basename(real), 'sha256': sha_file(real)}
            continue
        if any(real.startswith(w + os.sep) for w in watched):
            need(real in allowed and sha_file(real) == allowed[real], 'a loaded module is not a bound file: %s' % name)
            loaded[name] = allowed[real]
    for name, mod in (('DISP', displacement), ('PRE', prelabel), ('BANDS', bands), ('POST', postlabel),
                      ('DB', day_bands), ('PA', postlabel_analysis), ('C240', cl240_core), ('C247', cl247_core),
                      ('C253', cl253_core), ('CL485', cl485_core), ('HO', handoff), ('LEDGER', ledger),
                      ('READER', ho7b_join_reader), ('RP', report), ('PC', core), ('SI', stat)):
        setattr(ns, name, mod)
    need(postlabel_analysis.day is day_bands and bands.SYSTEMS == SYSTEMS, 'bound module wiring')
    return ns, {'files': digests, 'loaded_modules': loaded}


# ---------------------------------------------------------------------------------------------------- steps 3-4
def check_a1_seal(root, expected):
    """Three-way check; returns (manifest digest, file table)."""
    root = Path(root)
    raw = (root / 'seal_manifest.json').read_bytes()
    need(sha_bytes(raw) == expected['seal_manifest_sha256'], 'a1 seal manifest digest differs from the bound value')
    manifest = json.loads(raw)
    table = dict(manifest['shared'])
    for system, entry in manifest['systems'].items():
        table['system_%s.npz' % system] = entry['system_npz']
        table['displacement/%s.json' % system] = entry['displacement_json']
    need(len(table) == 10 and sorted(manifest['systems']) == sorted(str(s) for s in SYSTEMS), 'a1 manifest file list')
    for rel, want in sorted(table.items()):
        need(sha_file(root / rel) == want, 'a1 sealed file differs from the manifest')
    need(sha_file(root / 'PUBLIC.json') == expected['public_sha256'], 'a1 PUBLIC.json differs from the bound record')
    need(sha_file(root / 'read.trace') == expected['trace_sha256'], 'a1 read.trace differs from the bound record')
    return sha_bytes(raw), table


def check_v0L_seal(root, manifest_sha, a1_manifest_sha, keys, bands_by_system, jl):
    import numpy as np
    root = Path(root)
    raw = (root / 'v0L_manifest.json').read_bytes()
    need(sha_bytes(raw) == manifest_sha, 'v0/L manifest digest differs from the bound value')
    listed = json.loads(raw)
    need(set(listed) == {'v0_L.npz', 'evidence.json'}, 'v0/L manifest file list')
    for rel, want in listed.items():
        need(sha_file(root / rel) == want, 'v0/L sealed file differs from its manifest')
    body = jl.read_package(root / 'v0_L.npz')
    need(body['schema'] == V0L_SCHEMA and body['a1_seal_manifest_sha256'] == a1_manifest_sha, 'v0/L schema or a1 binding')
    need(list(body['keys']) == list(keys), 'v0/L keys differ from the a1 keys (missing, extra or reordered window)')
    L = np.asarray(body['L'], dtype=np.int64)
    band = np.where(L > 0, np.searchsorted([26, 52], L, side='left'), -1)
    for sid, sealed in bands_by_system.items():
        need(np.array_equal(band, np.asarray(sealed, dtype=np.int64)), 'v0/L band differs from sealed cells.L_band')
    return np.asarray(body['v0_mps'], dtype=np.float64), L


# ---------------------------------------------------------------------------------------------------- seal / supp
class SealReceipt:
    __slots__ = ('manifest_path', 'sha256', 'files', '_token')


_ISSUED = set()


def seal_registered(priv, outputs, fail_after=None):
    """Write every registered output, then registered_manifest.json; return the receipt."""
    files = {}
    for i, (name, value) in enumerate(outputs):
        files['registered/%s.json' % name] = priv.write_json('registered/%s.json' % name, value)
        if fail_after is not None and i + 1 >= fail_after:
            raise RuntimeError('partial write fault (test hook)')
    sha = priv.write_json('registered_manifest.json', files)
    receipt = SealReceipt()
    receipt.manifest_path, receipt.sha256, receipt.files = priv.root / 'registered_manifest.json', sha, dict(files)
    receipt._token = os.urandom(16)
    _ISSUED.add(receipt._token)
    priv.event('registered_sealed', files=len(files))
    return receipt


def verify_receipt(priv, receipt):
    if not isinstance(receipt, SealReceipt) or getattr(receipt, '_token', None) not in _ISSUED:
        raise Refused('supplementary analysis refused: registered outputs are not sealed')
    if sha_file(receipt.manifest_path) != receipt.sha256:
        raise Refused('registered manifest changed after the seal')
    for rel, want in receipt.files.items():
        if sha_file(priv.root / rel) != want:
            raise Refused('a sealed registered file changed')


def run_supplementary(priv, receipt, ctx, supp):
    verify_receipt(priv, receipt)
    priv.event('supplementary_start')
    results, skipped = supp.run(ctx)
    files = {}
    for item, value in results.items():
        files['supplementary/%s.json' % item] = priv.write_json('supplementary/%s.json' % item, value)
    priv.write_json('supplementary_manifest.json', files)
    verify_receipt(priv, receipt)
    priv.event('supplementary_done', skipped=skipped)
    return skipped


def write_public(priv, windows_read, a1_sha, reg_sha, skipped):
    body = {'windows_read': windows_read, 'a1_seal_manifest_sha256': a1_sha,
            'registered_manifest_sha256': reg_sha, 'supplementary_skipped': skipped}
    need(tuple(sorted(body)) == PUBLIC_FIELDS, 'public fields')
    with (priv.root / 'PUBLIC.json').open('x', encoding='utf-8') as out:
        json.dump(body, out, sort_keys=True, separators=(',', ':'))


# ---------------------------------------------------------------------------------------------------- main
REGISTERED = (('coverage', 'coverage_table'), ('contrasts_theta', 'contrasts_and_theta'), ('o3_pairs', 'o3_pairs'),
              ('o11_totals', 'o11_totals'), ('theta_descriptors', 'theta_descriptors'), ('policy', 'policy_tables'),
              ('action_rates', 'action_rates'), ('matching_rates', 'matching_rates'), ('o3_selection', 'o3_selection'),
              ('o16', 'o16_table'), ('m2_diagnostics', 'm2_diagnostics'), ('difficulty', 'difficulty_tables'),
              ('speed', 'speed_table'), ('o10', 'o10_spearman'), ('b1_adjusted', 'b1_adjusted'),
              ('b1_cells', 'b1_cells'), ('b2_auc', 'b2_auc'), ('b3_marginal', 'b3_marginal'),
              ('o18_marginal', 'o18_marginal'), ('o18_joint', 'o18_joint'), ('q9', 'q9_exclusion'),
              ('displacement_v11', 'displacement_v11'))
HOOKS = {'partial_write_after': None}


def main(argv, audit_stream=None):
    if len(argv) != 4 or not all(Path(a).is_absolute() for a in (argv[1], argv[3])):
        return 2                     # v02: nothing is written unless CONFIG and PRIVATE_ROOT are absolute paths
    cfg_path, cfg_sha, root = Path(argv[1]), argv[2], Path(argv[3])
    priv = Private(root)
    out_fd = os.open(str(root / 'stdout.txt'), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    err_fd = os.open(str(root / 'stderr.txt'), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    sys.stdout.flush()
    sys.stderr.flush()
    os.dup2(out_fd, 1)
    os.dup2(err_fd, 2)
    state = {'reader': None, 'opened': False, 'log': None, 'windows_read': 0, 'a1': None, 'reg': None,
             'skipped': None}
    state['audit_stream'] = audit_stream
    code = 3
    try:
        code = run(cfg_path, cfg_sha, priv, state)
    except Exception as exc:                                              # noqa: BLE001
        code = 3 if state['opened'] else 2
        priv.write_json('failure.json', {'class': type(exc).__name__, 'reason': str(exc),
                                         'trace': traceback.format_exc()})
    finally:
        if state['reader'] is not None:
            try:
                state['reader'].close()
            except Exception:                                             # noqa: BLE001
                pass
        try:
            write_public(priv, state['windows_read'], state['a1'], state['reg'], state['skipped'])
        except Exception:                                                 # noqa: BLE001
            code = 3
        if state['log'] is not None and state['log'].entry is not None:
            state['log'].finish(state['windows_read'], code)
        priv.event('exit', code=code)
        priv.events.close()
    return code


def run(cfg_path, cfg_sha, priv, state):
    need(sha_file(cfg_path) == cfg_sha, 'config digest differs')
    cfg = json.loads(cfg_path.read_bytes())
    mode = cfg['mode']
    need(mode in ('real', 'rehearsal'), 'mode')
    m, identity = load_bound_modules(cfg)
    import numpy as np
    import join_labels as jl
    import join_registered as jr
    import join_supp as js
    state['jl'] = jl
    if mode == 'real':
        need('standin' not in cfg and 'expected_a1' not in cfg and 'v0L_manifest_sha256' not in cfg, 'real mode overrides')
        a1_expected, v0l_sha, binding, split_days = REAL_A1, REAL_V0L_MANIFEST, m.READER.REAL, REAL_SPLIT_DAYS
    else:
        a1_expected, v0l_sha, split_days = cfg['expected_a1'], cfg['v0L_manifest_sha256'], int(cfg['split_days'])
        b = json.loads(Path(cfg['standin']['binding_path']).read_bytes())
        need(b.get('standin_root') and b['heldout_h5_sha256'] != m.READER.REAL.heldout_h5_sha256 and
             a1_expected['seal_manifest_sha256'] != REAL_A1['seal_manifest_sha256'], 'rehearsal must use stand-ins')
        binding = m.READER.Binding(**b)
    identity.update(mode=mode, a1_seal_manifest_sha256=a1_expected['seal_manifest_sha256'], v0L_manifest_sha256=v0l_sha)
    priv.write_json('identity.json', identity)
    priv.event('identity_written')
    a1_root = Path(cfg['a1_root'])
    a1_sha, _ = check_a1_seal(a1_root, a1_expected)
    state['a1'] = a1_sha
    priv.event('a1_seal_checked')
    common = jl.read_package(a1_root / 'common.npz')
    systems = {sid: jl.read_package(a1_root / ('system_%d.npz' % sid)) for sid in SYSTEMS}
    v0, L = check_v0L_seal(cfg['v0L_root'], v0l_sha, a1_sha, common['keys'],
                           {sid: systems[sid]['actions']['cells']['L_band'] for sid in SYSTEMS}, jl)
    priv.event('v0L_seal_checked')
    pop = jl.Pop(common, v0, L)
    ctx = type('Ctx', (), {})()
    for name in ('DISP', 'PRE', 'BANDS', 'POST', 'DB', 'PA', 'C240', 'C247', 'C253', 'CL485', 'HO', 'RP', 'PC', 'SI'):
        setattr(ctx, name, getattr(m, name))
    ctx.pop, ctx.common, ctx.sids, ctx.split_days, ctx.a1_root = pop, common, SYSTEMS, split_days, a1_root
    ctx.actions = [systems[sid]['actions'] for sid in SYSTEMS]
    ctx.bindings = [systems[sid]['bindings'] for sid in SYSTEMS]
    ctx.reporter = None
    ctx.reporter_fn = jr.reporter
    ctx.ledgers, ctx.rows, ctx.unavail, ctx.meta, ctx.handoffs, ctx.o3_status = [], [], [], [], [], []
    for s, sid in enumerate(SYSTEMS):
        led = jl.Ledger(m.LEDGER, cfg['ledgers'][str(sid)], ctx.bindings[s]['ledger'], systems[sid]['action_identity'],
                        pop.keys)
        rows, unavailable, meta = jl.prelabel_system(pop, sid, ctx.actions[s], led)
        for name, kind in (('H_cv', 'swap'), ('H_cv_tau0', 'swap'), ('G_direct', 'swap'), ('G_direct_forced', 'swap'),
                           ('P_del', 'del')):
            jl.Acts(pop, ctx.actions[s]['references'][name], kind)
        data = Path(cfg['handoffs'][str(sid)]).read_bytes()
        h, h_identity, _ = m.HO.load(data, ctx.bindings[s]['fit_handoff'])     # v03: load returns a 3-tuple
        m.HO.validate_binding_values(h)
        need(h_identity['system'] == sid, 'handoff identity names another system')
        ctx.ledgers.append(led)
        ctx.rows.append(rows)
        ctx.unavail.append(unavailable)
        ctx.meta.append(meta)
        ctx.handoffs.append(h)
        ctx.o3_status.append({'defined': int(h['n6_1se.defined'][0]), 'm': int(h['n6_1se.m'][0])})
        priv.event('prelabel_system', system=sid)
    e = common['eligibility']
    if mode == 'real':
        # The frozen a1 value is the receipt's coverage identity, not its counts.
        receipt_raw = Path('/home/thsxw/cl999_ho7b_decision/inputs/build_receipt_cl999b.json').read_bytes()
        need(sha_bytes(receipt_raw) == e['coverage_digest'], 'protected build receipt differs from the a1 binding')
        receipt = json.loads(receipt_raw)
        need(receipt['coverage_receipt_sha256'] == e['protected_coverage']
             and receipt['safe_keys_sha256'] == e['safe_keys_sha256'], 'protected receipt coverage/key binding differs')
        # The successful protected build emitted safe keys only after its exact expected/observed comparison passed.
        counts = dict(expected=receipt['safe_keys_rows'], observed=receipt['safe_keys_rows'],
                      partial_excluded=receipt['partial_excluded'], qualified=receipt['qualified'])
        common['eligibility'] = e = dict(e, protected_coverage=counts)
    n = pop.n
    need(n == int(e['decision_coverage']['observed_rows']) == int(e['decision_coverage']['expected_rows'])
         == int(e['protected_coverage']['qualified']) == len(e['keys']), 'requested windows differ from the sealed coverage')
    priv.event('prelabel_done', windows=n)
    # ---- the one label read
    rc = cfg['reader']
    if mode == 'real':
        need(state['audit_stream'] is not None, 'PC audit stream missing')
        from pc_audit_relay_candidate import RemoteAccessLog
        log = RemoteAccessLog(rc['access_log'], state['audit_stream'], sys.stdin, m.READER.AccessLog.now_241)
    else:
        log = m.READER.AccessLog(rc['access_log'])
    state['log'] = log
    reader = m.READER.LabelReader.heldout(
        h5_path=rc['h5'], cache_dir=rc['cache_dir'], cache_windows_sha256=rc['cache_windows_sha256'], keys=pop.keys,
        approval_path=rc['approval_path'], approval_sha256=rc['approval_sha256'], release_path=rc['release_path'],
        release_sha256=rc['release_sha256'], access_log=log, pc_time=rc['pc_time'], binding=binding)
    state['reader'] = reader
    priv.event('reader_checked')
    state['opened'] = True
    reader.open()
    try:
        traj, mask = reader.read(pop.keys)
    finally:
        state['windows_read'] = reader.windows_read
    reader.close()
    priv.event('labels_read', windows=state['windows_read'])
    if not (state['windows_read'] == n and len(traj) == n and len(mask) == n):
        raise RuntimeError('read count differs from the sealed coverage')
    y = np.asarray(traj[:, :30, :2], dtype=np.float64)
    valid = np.asarray(mask, dtype=bool).all(axis=1) & np.isfinite(y).all(axis=(1, 2))
    ctx.y, ctx.valid, ctx.windows_read = y, valid, state['windows_read']
    priv.write_json('mask_reconciliation.json', {'windows': n, 'mismatch': int((~valid).sum()),
                                                 'mismatch_keys': [pop.keys[i] for i in np.flatnonzero(~valid)]})
    priv.event('masks_reconciled', mismatch=int((~valid).sum()))
    ctx.labels, ctx.arms, ctx.lab = [], [], []
    for s, sid in enumerate(SYSTEMS):
        labels, arms, lab = jl.label_system(pop, s, ctx.actions[s], ctx.ledgers[s], ctx.meta[s], ctx.rows[s], y, valid)
        ctx.labels.append(labels)
        ctx.arms.append(arms)
        ctx.lab.append(lab)
        priv.event('losses', system=sid)
    outputs = []
    ctx.registered_contrasts = None
    for name, fn in REGISTERED:
        try:
            value = getattr(jr, fn)(ctx)
            if name == 'contrasts_theta':
                ctx.registered_contrasts = value
        except Exception as exc:                                          # noqa: BLE001
            tb = traceback.extract_tb(exc.__traceback__)
            value = {'status': 'NA', 'reason': '%s: %s' % (type(exc).__name__, str(exc)[:300]),
                     'at': '%s:%d' % (Path(tb[-1].filename).name, tb[-1].lineno) if tb else None,
                     'where': ['%s:%d' % (Path(f.filename).name, f.lineno) for f in tb[-4:]]}
        outputs.append((name, value))
        priv.event('registered_output', name=name, na=isinstance(value, dict) and value.get('status') == 'NA')
    receipt = seal_registered(priv, outputs, HOOKS['partial_write_after'])
    state['reg'] = receipt.sha256
    state['skipped'] = run_supplementary(priv, receipt, ctx, js)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
