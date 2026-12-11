"""CL999A held-out label-free apply driver, version r3: chains the bound modules, by digest, up to the sealed package.

Supersedes apply_heldout_r2.py 61dab67d... (kept unchanged as delivered). Changes per supplement 03 (8b1afd4d...) P1
and supplement 04 (e8e7bce0...): in real mode a public receipt must be one of the three published blind-final-fit
receipts (file digest equal to the value embedded below, from the 7b approval draft line 26) and its h5_sha256 must
equal the dev H5 digest bound in cl449 realbind.py; stand-in modes keep the r2 rule (h5_sha256 empty). The driver
file name changes to apply_heldout_r3.py. Nothing else differs from r2.

r2 superseded apply_heldout.py ea55d505... (kept unchanged as delivered). r2 changes per supplement 01 (66e8f4ee...):
the held-out loader load_heldout.py (ruling 1) is bound by digest; code is verified first and the configuration
stage checks every declared file by digest (handoffs hashed, not parsed), the signed approval record and its draft
in real mode, and the loader spec, before any input is parsed (ruling 2); inside the system loop the loader runs
before the handoff is opened; protected-receipt fields are read by the names the run configuration gives (ruling 3).

Derived from the CL965 rehearsal entry apply_dev_retry.py (c66dd89c...). Bound modules are never edited. Every
module this driver imports is first byte-checked against the digest tables below; imports come only from CODE,
the directory that holds this file (python must run with -I, so no PYTHONPATH, user site or working directory).

usage: python -I -B CODE/apply_heldout_r3.py CONFIG CONFIG_SHA256 PRIVATE_DIR
exit: 0 joint pre-label bit passed, 2 bit failed, 3 refused or failed (traceback only in PRIVATE_DIR).
Nothing is printed. PRIVATE_DIR/PUBLIC.json is the only file meant to be read before the label join.
The driver ends at the seal; it contains no label-join path.
"""

import hashlib
import json
import os
import sys
import traceback
from pathlib import Path

CODE = Path(__file__).resolve().parent
SYSTEMS = (20261006, 20261007, 20261008)

# ---- digest tables -------------------------------------------------------------------------------------------
# Stage 1 list SHA256SUMS_CL965.txt d1cb1eb5...: the files this driver imports from it.
STAGE1 = {
    'actions.py': '32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4',
    'handoff.py': '0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978',
    'prejoin.py': '48fb4c1fbadd5172b0792796f4836a63ce814f29bbf1de6821ace1dafdfa68d4',
    'first_round_refs.py': 'a70bbb59888034f92080c986fdea61a15240790fdce65c0dfd51397224c8155b',
    'read_isolation_retry.py': '3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e',
}
# Stage 2 list SOURCE_BINDINGS_CL965_STAGE2.txt f87f5b0c...: key serializer and coverage comparator.
STAGE2 = {
    'anchor_keys_v1.py': '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e',
    'coverage_v1.py': '926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156',
}
# CL949 displacement-share modules loaded before the seal (M1 and M2/M3).
CL949_LOADED = {
    'displacement.py': '7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6',
    'prelabel.py': '0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1',
}
# CL949 post-join modules (M4, M5): bound into the seal for the later join, never staged or imported here.
CL949_POST_JOIN = {
    'bands.py': '9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e',
    'postlabel.py': '1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66',
}
# CL449 v5 code manifest 8bc12a07..., in cl449/codefiles.py CODE_FILES order (the receipts carry this digest).
V5_MANIFEST_SHA256 = '8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2'
V5_CODE_FILES = (
    ('cl449/__init__.py', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),
    ('cl449/codefiles.py', 'b7900950e8967e7904c798902d6b6525c27b254246f365f4ebf6ca2b91a6b9d3'),
    ('cl449/receipt.py', '1f476d97ff168bb1d562ad7039e8742bb00a57635651b523fa0c0ddcc0ce8227'),
    ('cl449/wire.py', '47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913'),
    ('cl449/supervisor.py', 'a5378a53e65a32209589e6c06780ee39b1816bc81e1f167cf59dd3ebd8caf8d8'),
    ('cl449/worker.py', '303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522'),
    ('cl449/realbind.py', 'f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9'),
    ('cl449/inputs.py', '14c2502820994812c5d12ec948f116c9485344597e5fb7b897f1cbc7667aa3e0'),
    ('cl449/truth.py', '9f299c6b90c64e32a30b214ba3d9dee363ed6eb6008a8d897680264632b0cee0'),
    ('cl449/fitcore.py', '90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5'),
    ('cl449/pdiff.py', 'c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957'),
    ('cl449/seal.py', '2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f'),
    ('frozen/cl259/cl240_core.py', '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'),
    ('frozen/cl259/cl243_core.py', '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8'),
    ('frozen/cl259/cl244_core.py', '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c'),
    ('frozen/cl259/cl245_core.py', 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb'),
    ('frozen/cl259/cl247_core.py', '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db'),
    ('frozen/cl259/cl248_core.py', '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de'),
    ('frozen/cl259/cl253_core.py', 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'),
    ('frozen/cl259/cl259_core.py', '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'),
    ('frozen/cl162v12/cl162/__init__.py', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),
    ('frozen/cl162v12/cl162/core.py', '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60'),
    ('frozen/cl162v12/cl162/features_v1.py', 'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5'),
    ('frozen/cl131/cl131/__init__.py', '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126'),
    ('frozen/cl131/cl131/cache_build.py', 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3'),
    ('frozen/cl131/cl131/common.py', '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'),
    ('frozen/cl131/cl131/invariants.py', 'd63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0'),
    ('frozen/cl131/cl131/ledger.py', '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5'),
    ('frozen/cl131/cl131/lw_report.py', 'a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4'),
    ('frozen/cl131/cl131/model_adapter.py', '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb'),
    ('frozen/cl131/cl131/native_rows.py', 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'),
    ('frozen/cl131/cl131/predictor_quality.py', 'e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e'),
    ('frozen/cl131/cl131/scoring.py', '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231'),
    ('frozen/cl131/cl131/semantics.py', 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289'),
    ('frozen/cl131/cl131/speed.py', '795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2'),
    ('frozen/scorer/ego_scorer.py', '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
    ('frozen/scorer/reference_predictors.py', 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'),
    ('launch/blindfit_launch.sh', 'e0107b32b508696d4bbf84fa35b68c45d9548a0900c0a6ca5288a3f9ffda7ed1'),
)
# Staged path under CODE -> path in the v5 manifest. The whole cl131 package is staged because
# cl131.common.tools_sha256() hashes every .py file in its own directory.
V5_STAGED = {
    'cl449/__init__.py': 'cl449/__init__.py',
    'cl449/inputs.py': 'cl449/inputs.py',
    **{f'{name}.py': f'frozen/cl259/{name}.py' for name in
       ('cl240_core', 'cl243_core', 'cl244_core', 'cl247_core', 'cl248_core', 'cl253_core', 'cl259_core')},
    **{f'cl162/{name}': f'frozen/cl162v12/cl162/{name}' for name in ('__init__.py', 'core.py', 'features_v1.py')},
    **{f'cl131/{name}': f'frozen/cl131/cl131/{name}' for name in
       ('__init__.py', 'cache_build.py', 'common.py', 'invariants.py', 'ledger.py', 'lw_report.py', 'model_adapter.py',
        'native_rows.py', 'predictor_quality.py', 'scoring.py', 'semantics.py', 'speed.py')},
}
# CL999A supplement 01 ruling 1: the held-out label-free loader (new module, written before the protected build).
CL999A_LOADER = {'load_heldout.py': '04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300'}
DRIVER_NAME = 'apply_heldout_r3.py'
# Supplement 03 P1: the real run accepts only the three published blind-final-fit receipts (file digests from the 7b
# approval draft line 26), each with h5_sha256 equal to cl449 realbind.py H5_SHA256 (the dev H5 the fit read).
REAL_RECEIPT_SHA256 = {20261006: 'bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317',
                       20261007: '2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7',
                       20261008: '1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4'}
REAL_RECEIPT_H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'
# Ruling 2 / spec 6.2 item 2: the real run is the explicitly authorized 7b entry (signed record and the signed draft).
APPROVAL_SHA256 = {'draft': '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f',
                   'signed': '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'}
OPEN_SPLITS = ('dev', 'train', 'synthetic')
# Ruling 3: roles the driver reads from the protected receipt; the field name of each role comes from the run config.
PROTECTED_RECEIPT_ROLES = ('safe_keys_sha256', 'coverage', 'source')
BINDING_LISTS = {
    'SHA256SUMS_CL965.txt': 'd1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f',
    'SOURCE_BINDINGS_CL965_STAGE2.txt': 'f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721',
    'cl449_v5_code_manifest': V5_MANIFEST_SHA256,
}
# Module names whose presence in sys.modules would mean a label-side path was loaded.
FORBIDDEN_MODULES = ('bands', 'postlabel', 'postlabel_analysis', 'day_bands', 'stat_inference', 'h5py',
                     'cl162.labels', 'cl162.label_variants', 'cl449.truth', 'cl449.worker', 'cl449.supervisor',
                     'cl131.scoring', 'apply_synthetic')
# Path fragments a declared input may never contain.
FORBIDDEN_INPUT_TOKENS = ('.h5', 'truth', 'unlock', 'label', 'sealed', 'confirmation', 'judgement', 'scenario',
                          'real_fit', 'cl149_seed2_usability_gate', '真值', '封存')
CONFIG_SCHEMA = 'cl999a-apply-config-v2'
MODES = {('dev_rehearsal', 'standin'), ('dev_heldout_loader', 'standin'), ('heldout', 'real')}
LOADER_MODES = ('dev_heldout_loader', 'heldout')
PUBLIC_FIELDS = ('exit_status', 'merged_bit', 'decision_coverage')


class Refused(Exception):
    """A binding, digest, schema or boundary refusal before or during the run."""


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    with open(path, 'rb') as handle:
        return sha_bytes(handle.read())


# ---- code identity ---------------------------------------------------------------------------------------------
def v5_manifest_digest():
    lines = ''.join(f'{sha}  {rel}\n' for rel, sha in V5_CODE_FILES)
    return sha_bytes(lines.encode('ascii'))


def expected_code():
    if v5_manifest_digest() != V5_MANIFEST_SHA256:
        raise Refused('embedded v5 table does not reproduce the bound code manifest')
    v5 = dict(V5_CODE_FILES)
    table = {**STAGE1, **STAGE2, **CL949_LOADED, **CL999A_LOADER,
             **{staged: v5[rel] for staged, rel in V5_STAGED.items()}}
    if len(table) != len(STAGE1) + len(STAGE2) + len(CL949_LOADED) + len(CL999A_LOADER) + len(V5_STAGED):
        raise Refused('duplicate staged module name')
    return table


def verify_code(root):
    """Byte-check every staged module; refuse any other file or directory under the code root."""
    table = expected_code()
    allowed_dirs = {'', 'cl449', 'cl131', 'cl162'}
    seen = set()
    for directory, dirs, files in os.walk(root):
        rel_dir = os.path.relpath(directory, root).replace(os.sep, '/')
        rel_dir = '' if rel_dir == '.' else rel_dir
        if rel_dir not in allowed_dirs:
            raise Refused(f'unexpected directory in code root: {rel_dir}')
        for name in files:
            rel = f'{rel_dir}/{name}' if rel_dir else name
            if rel == DRIVER_NAME:
                continue
            if rel not in table:
                raise Refused(f'unexpected file in code root: {rel}')
            seen.add(rel)
    missing = sorted(set(table) - seen)
    if missing:
        raise Refused(f'missing staged modules: {missing}')
    observed = {}
    for rel, want in sorted(table.items()):
        got = sha_file(Path(root) / rel)
        if got != want:
            raise Refused(f'{rel}: observed {got}, bound {want}')
        observed[rel] = got
    observed[DRIVER_NAME] = sha_file(Path(root) / DRIVER_NAME)
    return observed


REQUIRED_FROM_CODE = ('actions', 'handoff', 'prejoin', 'first_round_refs', 'read_isolation_retry', 'displacement',
                      'prelabel', 'anchor_keys_v1', 'coverage_v1', 'cl240_core', 'cl244_core', 'cl259_core',
                      'cl131', 'cl131.cache_build', 'cl131.common', 'cl131.ledger', 'cl131.semantics', 'cl162',
                      'cl162.core', 'cl162.features_v1', 'cl449', 'cl449.inputs', 'load_heldout')


def fix_import_path():
    """Imports resolve from CODE first, then only the interpreter's own library directories."""
    if not sys.flags.isolated or not sys.flags.dont_write_bytecode:
        raise Refused('the driver must run under python -I -B')
    prefixes = tuple(str(Path(p).resolve()) for p in {sys.prefix, sys.base_prefix, sys.exec_prefix})
    kept, dropped = [], []
    for entry in sys.path:
        resolved = str(Path(entry).resolve()) if entry else ''
        (kept if resolved and resolved.startswith(prefixes) else dropped).append(entry)
    sys.path[:] = [str(CODE), *kept]
    return dropped


def check_loaded_modules(required=()):
    names = {}
    for name, module in list(sys.modules.items()):
        if name in FORBIDDEN_MODULES:
            raise Refused(f'label-side module loaded: {name}')
        path = getattr(module, '__file__', None)
        if path and str(Path(path).resolve()).startswith(str(CODE) + os.sep):
            names[name] = str(Path(path).resolve().relative_to(CODE))
    missing = [name for name in required if name not in names]
    if missing:
        raise Refused(f'bound modules not loaded from the code root: {missing}')
    return dict(sorted(names.items()))


# ---- configuration and inputs ------------------------------------------------------------------------------------
def entry_path(entry):
    if not isinstance(entry, dict) or set(entry) - {'path', 'sha256', 'select'} or not entry.get('path'):
        raise Refused('malformed input entry')
    if not isinstance(entry.get('sha256'), str) or len(entry['sha256']) != 64:
        raise Refused('input entry without a full digest')
    return Path(entry['path'])


def forbidden_path(path):
    text = str(path).lower()
    return any(token in text for token in FORBIDDEN_INPUT_TOKENS)


def declared_entries(config):
    """Every file the run reads by entry, named; real mode adds the approval record and its signed draft."""
    mode = config['input_mode']
    named = [(name, config[name]) for name in ('references', 'safe_keys', 'protected_receipt', 'exposure')]
    if mode in LOADER_MODES:
        named.append(('window_attributes', config['window_attributes']))
    if mode == 'heldout':
        named += [(f'approval_{k}', config['approval'][k]) for k in ('draft', 'signed')]
    for sid in sorted(config['systems']):
        named += [(f'{sid}.{n}', config['systems'][sid][n]) for n in ('binding', 'handoff', 'receipt')]
    return named


def load_config(path, expected_sha, LH):
    """Configuration stage (ruling 2): everything below runs before any input is parsed; handoffs are only hashed."""
    raw = Path(path).read_bytes()
    if sha_bytes(raw) != expected_sha:
        raise Refused('configuration digest differs from the run dispatch')
    config = json.loads(raw)
    if config.get('schema') != CONFIG_SCHEMA or (config.get('input_mode'), config.get('handoff_mode')) not in MODES:
        raise Refused('configuration schema or mode pair')
    if sorted(config['systems']) != [str(s) for s in SYSTEMS]:
        raise Refused('configuration systems')
    mode = config['input_mode']
    try:
        named = declared_entries(config)
    except (KeyError, TypeError) as exc:
        raise Refused(f'configuration lacks a declared input: {exc}') from None
    declared = [entry_path(entry) for _, entry in named]
    roots = [Path(p) for p in config['read_roots']] + [Path(config['reference_assets_dir'])]
    for item in [*declared, *roots]:
        if not item.is_absolute() or forbidden_path(item):
            raise Refused(f'declared input path not allowed: {item}')
    probe = Path(config['denied_probe'])
    if not probe.is_absolute() or inside(probe, [*declared, *roots]):
        raise Refused('the denied probe must be an absolute path outside every declared input')
    # the explicitly authorized 7b entry (real mode only): approval digests and the split it authorizes
    if mode == 'heldout':
        for key, want in APPROVAL_SHA256.items():
            if config['approval'][key]['sha256'] != want:
                raise Refused(f'approval {key} digest is not the signed {want[:8]}')
        split = config.get('authorized_split')
        if not isinstance(split, str) or not split or split in OPEN_SPLITS:
            raise Refused('real mode needs an authorized held-out split name')
        allowed_splits = (split,)
    elif 'approval' in config or 'authorized_split' in config:
        raise Refused('approval entries belong to the real mode only')
    else:
        allowed_splits = ('dev',)
    # the loader spec of every system (pure check, no I/O), its paths inside the read roots
    if mode in LOADER_MODES:
        for sid in sorted(config['systems']):
            spec = config['systems'][sid].get('heldout_inputs')
            try:
                LH.check_spec(spec)
            except LH.HeldoutRefused as exc:
                raise Refused(f'{sid}: {exc}') from None
            if spec['window_attributes_sha256'] != config['window_attributes']['sha256'] or spec['split'] not in allowed_splits:
                raise Refused(f'{sid}: loader spec attributes digest or split')
            for key in ('cache_dir', 'ledger_dir'):
                if forbidden_path(spec[key]) or not inside(spec[key], roots):
                    raise Refused(f'{sid}: loader spec {key} outside the declared read roots')
    elif any('heldout_inputs' in config['systems'][sid] for sid in config['systems']):
        raise Refused('loader specs belong to the loader modes only')
    # every declared file by digest (read and hashed; nothing parsed except the public and protected receipts)
    for name, entry in named:
        item = entry_path(entry)
        if not item.is_file() or sha_file(item) != entry['sha256']:
            raise Refused(f'{name}: missing or digest differs from the configuration')
    for sid in sorted(config['systems']):
        entry = config['systems'][sid]
        receipt = load_receipt(entry['receipt'], int(sid), config['handoff_mode'] == 'real')
        if entry['handoff']['sha256'] != receipt['handoff_sha256'] or entry['binding']['sha256'] != receipt['binding_sha256']:
            raise Refused(f'{sid}: handoff or binding digest differs from its public receipt')
    fields = config.get('protected_receipt_fields')
    if not isinstance(fields, dict) or sorted(fields) != sorted(PROTECTED_RECEIPT_ROLES) or \
            not all(isinstance(v, str) and v for v in fields.values()):
        raise Refused('protected receipt field names must be given for every role')
    protected = json.loads(read_entry(config['protected_receipt']))
    missing = [role for role in PROTECTED_RECEIPT_ROLES if fields[role] not in protected]
    if missing:
        raise Refused(f'protected receipt lacks the fields for {missing}')
    if protected[fields['safe_keys_sha256']] != config['safe_keys']['sha256']:
        raise Refused('protected receipt does not bind the configured safe keys')
    return config, declared, roots, allowed_splits


def read_entry(entry):
    data = entry_path(entry).read_bytes()
    if sha_bytes(data) != entry['sha256']:
        raise Refused(f'{entry["path"]}: digest differs from the configuration')
    return data


def inside(path, roots):
    resolved = Path(path).resolve()
    return any(resolved == Path(r).resolve() or Path(r).resolve() in resolved.parents for r in roots)


def load_receipt(entry, system, real):
    """Public receipt. Real mode: the published file by digest, h5 equal to the bound dev H5; stand-in: h5 empty."""
    if real and entry['sha256'] != REAL_RECEIPT_SHA256[system]:
        raise Refused(f'{system}: real-mode receipt is not the published receipt {REAL_RECEIPT_SHA256[system][:8]}')
    receipt = json.loads(read_entry(entry))
    if entry.get('select') is not None:
        receipt = receipt[entry['select']]
    h5_ok = receipt.get('h5_sha256') == REAL_RECEIPT_H5_SHA256 if real else receipt.get('h5_sha256') is None
    if (receipt.get('status') != 'SUCCESS' or receipt.get('exit_status') != 0 or not h5_ok
            or receipt.get('system') != system or receipt.get('code_manifest_sha256') != V5_MANIFEST_SHA256):
        raise Refused(f'{system}: public receipt status, h5, system or code manifest')
    return receipt


def load_handoff(entry, receipt, system, mode, load):
    """Real handoffs only through the configured path plus the receipt's handoff digest."""
    data = read_entry(entry)
    if entry['sha256'] != receipt['handoff_sha256']:
        raise Refused(f'{system}: handoff digest differs from its receipt')
    arrays, identity, _ = load(data, receipt['handoff_sha256'])
    if identity['system'] != system or identity['mode'] != mode:
        raise Refused(f'{system}: handoff identity system or mode')
    if identity['code_manifest_sha256'] != receipt['code_manifest_sha256'] or identity['binding_sha256'] != receipt['binding_sha256']:
        raise Refused(f'{system}: handoff identity differs from its receipt')
    return arrays, identity


def eligibility_from_safe_keys(config, batch_keys, window_id, anchor_key, coverage):
    """Protected-build safe keys at decision ingress: canonical keys, both-direction coverage, same order."""
    raw = read_entry(config['safe_keys'])
    receipt_raw = read_entry(config['protected_receipt'])
    receipt = json.loads(receipt_raw)
    fields = config['protected_receipt_fields']
    if any(fields[role] not in receipt for role in PROTECTED_RECEIPT_ROLES):
        raise Refused('protected receipt lacks a configured field')
    if receipt[fields['safe_keys_sha256']] != sha_bytes(raw):
        raise Refused('protected receipt does not bind these safe keys')
    rows = json.loads(raw)
    if not isinstance(rows, list) or any(set(row) != {'key', 'qualified'} or type(row['qualified']) is not bool
                                         for row in rows):
        raise Refused('safe keys must carry only key and qualified')
    keys = [row['key'] for row in rows]
    if keys != sorted(keys, key=lambda k: k.encode('utf-8')) or len(set(keys)) != len(keys):
        raise Refused('safe keys order or duplicates')
    qualified = []
    for row in rows:
        recording, timestamp, track = json.loads(row['key'])
        if anchor_key(recording, timestamp, track) != row['key']:
            raise Refused('safe key is not in canonical serialization')
        if row['qualified']:
            qualified.append(window_id(recording, timestamp, track))
    counts = coverage.compare(qualified, batch_keys)
    if not coverage.complete(counts) or sorted(qualified, key=lambda k: k.encode('utf-8')) != list(batch_keys):
        raise Refused('qualified safe keys and the label-free window set differ')
    return {'source': receipt[fields['source']], 'keys': tuple(batch_keys), 'coverage_digest': sha_bytes(receipt_raw),
            'safe_keys_sha256': sha_bytes(raw), 'decision_coverage': counts,
            'protected_coverage': receipt[fields['coverage']]}, counts


# ---- dev rehearsal loader (the CL965 adapter, unchanged in substance) ------------------------------------------------
def windows(features_dir, dev, batch_type):
    import csv
    import re

    with (Path(features_dir) / 'eval_windows.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    recs = tuple(row['recording_id'] for row in rows)
    days = tuple(row['vehicle_day'] for row in rows)
    cities = tuple(row['city_stratum'] for row in rows)
    vehicles, dates = [], []
    for recording in recs:
        match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', recording)
        if match is None:
            raise ValueError('invalid recording date and vehicle identity')
        date, vehicle = match.groups()
        dates.append(date.replace('.', '-'))
        vehicles.append(vehicle)
    return batch_type(tuple(dev.window_id), recs, days, cities, tuple(vehicles), tuple(dates), dev.v0, dev.L)


def reference_features(dev, inputs, tools):
    import numpy as np

    for name, shape in (('x_o', (dev.n_o, 43)), ('x_oi', (dev.n_oi, 111))):
        filename = name + '.npy'
        path = Path(inputs['features_dir']) / filename
        tools.check_file(path, dev.manifest[filename]['sha256'])
        features = np.load(path, mmap_mode='r', allow_pickle=False)
        if features.shape != shape or not np.isfinite(features).all():
            raise ValueError('invalid bound action-feature table')
        setattr(dev, name, features)


def load_dev_system(system, binding_raw, receipt, roots, mods):
    """The bound CL449 dev loader. It needs the dev folds file, so it cannot load held-out days (spec 6.2)."""
    if sha_bytes(binding_raw) != receipt['binding_sha256']:
        raise Refused(f'{system}: binding differs from its receipt')
    binding = json.loads(binding_raw)
    inputs = binding['inputs']
    if binding.get('system') != system or inputs.get('split') != 'dev':
        raise Refused(f'{system}: dev rehearsal binding system or split')
    for key in ('features_dir', 'cache_dir', 'ledger_dir', 'folds_csv'):
        if not inside(inputs[key], roots):
            raise Refused(f'{system}: binding input {key} outside the declared read roots')
    model = mods.tools.LabelFree(mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.common, binding, system)
    batch = windows(inputs['features_dir'], model.dev, mods.Batch)
    reference_features(model.dev, inputs, mods.tools)
    rows = mods.ledger._ledger_rows(inputs['ledger_dir'])

    def ledger(i):
        shard, _ = mods.ledger.load_shard(inputs['ledger_dir'], rows[batch.keys[i]])
        return shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']

    identification = {key: {'sha256': rows[key]['sha256'], 'n_actions': rows[key]['n_actions'],
                            'cache_npz_sha256': rows[key]['cache_npz_sha256']} for key in batch.keys}
    return batch, model, ledger, identification


def batch_from_rows(rows, dev, batch_type):
    """The same batch as windows(), from the loader's per-window rows (grouping from the cache, city from the rows)."""
    import re

    recs = tuple(row['recording_id'] for row in rows)
    days = tuple(row['vehicle_day'] for row in rows)
    cities = tuple(row['city'] for row in rows)
    vehicles, dates = [], []
    for recording in recs:
        match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_(veh-[A-Za-z0-9-]+)', recording)
        if match is None:
            raise ValueError('invalid recording date and vehicle identity')
        date, vehicle = match.groups()
        dates.append(date.replace('.', '-'))
        vehicles.append(vehicle)
    if tuple(row['window_id'] for row in rows) != tuple(dev.window_id):
        raise Refused('loader rows and window order differ')
    return batch_type(tuple(dev.window_id), recs, days, cities, tuple(vehicles), tuple(dates), dev.v0, dev.L)


def load_heldout_system(system, binding_raw, receipt, roots, mods, config, allowed_splits):
    """Ruling 1: the held-out loader on the configured spec; the fit binding only supplies the checkpoint identity."""
    if sha_bytes(binding_raw) != receipt['binding_sha256']:
        raise Refused(f'{system}: binding differs from its receipt')
    binding = json.loads(binding_raw)
    if binding.get('system') != system:
        raise Refused(f'{system}: binding system')
    spec = config['systems'][str(system)]['heldout_inputs']
    if spec['checkpoint_sha256'] != binding['inputs']['checkpoint_sha256']:
        raise Refused(f'{system}: loader spec checkpoint differs from the fit binding')
    attributes_raw = read_entry(config['window_attributes'])
    try:
        model = mods.LH.HeldoutInputs(mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.semantics, mods.C,
                                      mods.Q, mods.common, spec, attributes_raw, allowed_splits)
    except mods.LH.HeldoutRefused as exc:
        raise Refused(f'{system}: {exc}') from None
    batch = batch_from_rows(model.rows, model.dev, mods.Batch)
    rows = model.lrows

    def ledger(i):
        shard, _ = mods.ledger.load_shard(spec['ledger_dir'], rows[batch.keys[i]])
        return shard['a_type'], shard['traj'][:, :, :30, :2], shard['probs']

    identification = {key: {'sha256': rows[key]['sha256'], 'n_actions': rows[key]['n_actions'],
                            'cache_npz_sha256': rows[key]['cache_npz_sha256']} for key in batch.keys}
    return batch, model, ledger, identification


# ---- policy checks carried over from the rehearsal entry ----------------------------------------------------------
def parameter_digests(arrays):
    return {name: sha_bytes(value.tobytes()) for name, value in arrays.items()}


def verify_policy_gates(arrays, actions, np):
    for action, tau in (('N6', 'n6.tau'), ('M2', 'm2.ref_n6_tau'), ('S', 's.tau')):
        row = actions[action]
        want = np.isfinite(row['score']) & (row['score'] > arrays[tau][0])
        if not np.array_equal(row['acted'], want):
            raise Refused(f'{action} gate differs from the bound handoff')
    if not np.array_equal(actions['M1']['acted'], actions['N6']['acted']):
        raise Refused('M1 gate differs from the inherited N6 gate')


def seal_manifest(private_root):
    """Per-system and shared digests of every sealed file (spec section 8 plus the v1.1 list)."""
    def digest_of(rel):
        return sha_file(private_root / rel)

    manifest = {'shared': {rel: digest_of(rel) for rel in ('common.npz', 'displacement/sha256.json', 'package.json',
                                                           'driver_evidence.json')},
                'systems': {str(s): {'system_npz': digest_of(f'system_{s}.npz'),
                                     'displacement_json': digest_of(f'displacement/{s}.json')} for s in SYSTEMS}}
    with (private_root / 'seal_manifest.json').open('x', encoding='utf-8') as handle:
        json.dump(manifest, handle, sort_keys=True, separators=(',', ':'))
    return sha_file(private_root / 'seal_manifest.json')


def write_public(private_root, exit_status, merged_bit, counts):
    body = {'exit_status': exit_status, 'merged_bit': merged_bit, 'decision_coverage': counts}
    if tuple(sorted(body)) != tuple(sorted(PUBLIC_FIELDS)):
        raise Refused('public summary fields')
    with (private_root / 'PUBLIC.json').open('x', encoding='utf-8') as handle:
        json.dump(body, handle, sort_keys=True, separators=(',', ':'))


# ---- the run ------------------------------------------------------------------------------------------------------
class Modules:
    pass


def run(config_path, config_sha, private_root):
    fds = {name: os.readlink(f'/proc/self/fd/{name}') for name in ('0', '1', '2') if os.path.exists(f'/proc/self/fd/{name}')}
    if any(target != '/dev/null' for target in fds.values()):
        raise Refused('the driver requires private standard streams')
    code_digests = verify_code(CODE)
    dropped_paths = fix_import_path()
    import load_heldout as LH
    config, declared, roots, allowed_splits = load_config(config_path, config_sha, LH)

    import numpy as np
    import torch  # noqa: F401  (loaded before the read boundary, as in the rehearsal entry)
    import cl240_core
    import cl244_core
    import cl259_core as core
    import displacement
    import prelabel
    from actions import Batch, apply_system
    from anchor_keys_v1 import key as anchor_key
    import coverage_v1 as coverage
    from cl131 import cache_build, common, ledger, semantics
    from cl162 import core as pc, features_v1
    from cl449 import inputs as tools
    from first_round_refs import apply as apply_references
    from handoff import load
    from prejoin import stage
    from read_isolation_retry import restrict

    mods = Modules()
    mods.pc, mods.features_v1, mods.ledger, mods.cache_build, mods.common, mods.tools, mods.Batch = (
        pc, features_v1, ledger, cache_build, common, tools, Batch)
    mods.semantics, mods.C, mods.Q, mods.LH = semantics, cl240_core, cl244_core, LH
    loaded_before = check_loaded_modules(REQUIRED_FROM_CODE)

    runtime = [Path(sys.prefix), Path(sys.base_prefix), Path('/usr/lib'), Path('/lib'), Path('/dev/urandom'),
               Path('/etc/ld.so.cache')]
    abi = restrict([CODE, Path(config_path), *declared, *roots, *runtime], private_root, private_root / 'runtime')
    pc.setup_torch(pc.Config(device='cpu', threads=4))
    opened = set()

    def read_audit(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes)):
            opened.add(str(args[0]))

    sys.addaudithook(read_audit)
    try:
        Path(config['denied_probe']).read_bytes()
    except PermissionError:
        pass
    else:
        raise Refused('the denied probe path was readable')

    mode = config['handoff_mode']
    loader_mode = config['input_mode'] in LOADER_MODES
    refs_raw = read_entry(config['references'])
    refs = json.loads(refs_raw)
    exposure = json.loads(read_entry(config['exposure']))
    result, verified_parameters = {}, {}
    common_batch, common_actions, eligibility, counts = None, None, None, None
    for system in SYSTEMS:
        sid = str(system)
        entry = config['systems'][sid]
        receipt = load_receipt(entry['receipt'], system, mode == 'real')
        binding_raw = read_entry(entry['binding'])
        # label-free inputs first; the handoff is opened only after this system's loader has passed
        if loader_mode:
            batch, model, accessor, action_id = load_heldout_system(system, binding_raw, receipt, roots, mods, config,
                                                                    allowed_splits)
            ledger_binding = {'ledger_header': entry['heldout_inputs']['ledger_header_sha256'],
                              'ledger_index': entry['heldout_inputs']['ledger_index_sha256']}
        else:
            batch, model, accessor, action_id = load_dev_system(system, binding_raw, receipt, roots, mods)
            ledger_binding = {k: receipt['input_sha256'][k] for k in ('ledger_header', 'ledger_index')}
        arrays, identity = load_handoff(entry['handoff'], receipt, system, mode, load)
        if (identity['f0_columns'] != model.f0_names
                or identity['checkpoint']['sha256'] != json.loads(binding_raw)['inputs']['checkpoint_sha256']):
            raise Refused(f'{system}: handoff feature order or checkpoint')
        if common_batch is None:
            eligibility, counts = eligibility_from_safe_keys(config, batch.keys, common.window_id, anchor_key, coverage)
        elif (batch.keys, batch.recording, batch.day, batch.city, batch.vehicle, batch.date) != (
                common_batch.keys, common_batch.recording, common_batch.day, common_batch.city,
                common_batch.vehicle, common_batch.date):
            raise Refused('system grouping or common window identities differ')
        common_batch = batch
        identities = {k: (row['n_actions'], row['cache_npz_sha256']) for k, row in action_id.items()}
        if common_actions is not None and identities != common_actions:
            raise Refused('cross-system action identities differ')
        common_actions = identities
        expected_params = parameter_digests(arrays)
        policies, displacements = apply_system(batch, arrays, model.F0, model.Y0, accessor, core, pc)
        if parameter_digests(arrays) != expected_params:
            raise Refused('decoded parameters changed during apply')
        verify_policy_gates(arrays, policies, np)
        verified_parameters[sid] = expected_params
        policies['references'] = apply_references(model.dev, system, refs[sid], pc,
                                                  asset_root=Path(config['reference_assets_dir']))
        result[system] = {'actions': policies, 'action_identity': action_id, 'displacement': displacements,
                          'bindings': {'ledger': ledger_binding,
                                       'references': refs[sid], 'fit_handoff': receipt['handoff_sha256'],
                                       'inputs': receipt['input_sha256']}}

    passed = stage(common_batch, eligibility, exposure, result, private_root, code_digests, prelabel,
                   displacement.Windows)
    loaded_after = check_loaded_modules(REQUIRED_FROM_CODE)
    if verify_code(CODE) != code_digests:
        raise Refused('code root changed during the run')
    evidence = {'schema': 'cl999a-driver-evidence-v2', 'config_sha256': config_sha,
                'input_mode': config['input_mode'], 'handoff_mode': mode, 'landlock_abi': abi,
                'loader': 'load_heldout.HeldoutInputs' if loader_mode else 'cl449.inputs.LabelFree',
                'allowed_splits': list(allowed_splits), 'approval_sha256': APPROVAL_SHA256 if mode == 'real' else None,
                'protected_receipt_fields': config['protected_receipt_fields'],
                'denied_probe': 'EACCES', 'code_sha256': code_digests, 'binding_lists': BINDING_LISTS,
                'post_join_modules_not_loaded': CL949_POST_JOIN, 'modules_from_code_root': loaded_after,
                'modules_before_boundary': loaded_before, 'import_paths_dropped': dropped_paths,
                'parameter_sha256': verified_parameters,
                'references_sha256': sha_bytes(refs_raw), 'python_open_attempts': sorted(opened),
                'label_join_count': 0}
    with (private_root / 'driver_evidence.json').open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    seal_manifest(private_root)
    status = 0 if passed else 2
    write_public(private_root, status, int(bool(passed)), counts)
    return status


def main(argv):
    private = Path(argv[3])
    try:
        return run(Path(argv[1]), argv[2], private)
    except Exception:
        with (private / 'apply_error.txt').open('x', encoding='utf-8') as handle:
            traceback.print_exc(file=handle)
        try:
            write_public(private, 3, 0, None)
        except Exception:
            pass
        return 3


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
