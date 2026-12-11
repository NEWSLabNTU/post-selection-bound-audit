import hashlib
import json
from pathlib import Path
import re


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def digest(value):
    # Compatible with the frozen confirmation manifest.
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()


def signed(value):
    require('signature' not in value, 'Cannot sign an already signed object')
    return dict(value, signature=digest(value))


def checked(value):
    require(value.get('signature') == digest({k: v for k, v in value.items()
                                            if k != 'signature'}), 'Manifest signature mismatch')
    return value


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def save(path, value):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    temp = p.with_suffix(p.suffix + '.tmp')
    temp.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False),
                    encoding='utf-8')
    temp.replace(p)


def token(value):
    if isinstance(value, (bytes, bytearray, memoryview)):
        value = bytes(value).hex()
    require(isinstance(value, str) and re.fullmatch(r'[0-9a-fA-F]{16}', value),
            'Expected a 16-digit nuPlan token')
    return value.lower()


def parent(value):
    require(isinstance(value, str), 'Logfile is not text')
    name = value.replace('\\', '/').rsplit('/', 1)[-1]
    name = name[:-3] if name.endswith('.db') else name
    match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?', name)
    require(match is not None, 'Unrecognized parent recording: ' + name)
    return match.group(1)


def integer(value, name, positive=False):
    import numbers
    require(isinstance(value, numbers.Integral) and not isinstance(value, bool),
            name + ' must be an integer; it cannot be inferred')
    require(value > 0 if positive else value >= 0, 'Invalid ' + name)
    return int(value)


def array_record(value):
    import numpy as np
    a = np.asarray(value)
    require(a.dtype.kind == 'f' and a.dtype.itemsize in (4, 8), 'Expected float32/float64 numeric array')
    require(np.isfinite(a).all(), 'NaN/Inf in cached numeric array')
    a = np.ascontiguousarray(a)
    header = {'shape': list(a.shape), 'dtype': a.dtype.str}
    return dict(header, sha256=hashlib.sha256(digest(header).encode() + a.tobytes()).hexdigest())


def exclusion_contract():
    contract = checked(load(Path(__file__).with_name('exclusions.json')))
    expected = Path(__file__).with_name('reference.json')
    ref = load(expected)
    require(contract['panel_signature'] == ref['confirmation_panel_signature'], 'Exclusion panel binding changed')
    require(contract['signature'] == ref['exclusion_contract_signature'], 'Exclusion parent set changed')
    require(len(contract['excluded_parents']) == len(set(contract['excluded_parents'])) == 100,
            'Expected the entire 100-parent confirmation exclusion set')
    require(all(parent(p) == p for p in contract['excluded_parents']), 'Invalid parent group')
    return contract, ref


def check_panel(path):
    panel = checked(load(path))
    contract, ref = exclusion_contract()
    require(panel['signature'] == ref['confirmation_panel_signature'], 'Not the frozen confirmation100 panel')
    groups = sorted(x['group'] for x in panel['entries'])
    require(groups == contract['excluded_parents'], 'Server confirmation parents differ')
    return panel


def create_output(path, protected=()):
    p = Path(path).expanduser().resolve()
    for source in protected:
        source = Path(source).expanduser().resolve()
        require(p != source and p not in source.parents and source not in p.parents,
                'Output must not overlap input: ' + str(source))
    require(not p.exists(), 'Output already exists; use a new version: ' + str(p))
    p.mkdir(parents=True)
    return p
