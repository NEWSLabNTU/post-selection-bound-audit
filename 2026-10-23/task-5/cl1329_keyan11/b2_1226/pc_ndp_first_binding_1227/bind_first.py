"""NDPNet first seed only. No file, command, authority or receipt implementation.

The calling custodian must authenticate Review, resolve_origin and its bound
original codecs independently of the two payloads. A Python object does not
authenticate a signer. read_sealed(path, sha) is a restricted capability.
"""
from dataclasses import dataclass
import hashlib
import io
import json
import re

BASE = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/'
FIRST = (BASE + 'seed.json', BASE + 'actions.jsonl')
IDENTITY = ('NDPNet', 'T1', 20261006)
SIZE = 5858


class Refuse(ValueError):
    """Only a fixed, non-payload category may escape this boundary."""


def require(predicate, category):
    if not predicate:
        raise Refuse(category)


def is_pin(value):
    return (type(value) is str and value != '0' * 64
            and re.fullmatch('[0-9a-f]{64}', value) is not None)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def entry_digest(keys, folds):
    # run_fb.enc + sha. Do not substitute ordered_ids_sha256 or fold_sha.
    pairs = list(zip(keys, folds))
    return sha(json.dumps(pairs, sort_keys=True, separators=(',', ':'),
                          allow_nan=False).encode('ascii') + b'\n')


@dataclass(frozen=True, repr=False)
class Binding:
    model: str
    scope: str
    seed: int
    names: tuple
    receipt_sha: str      # original receipt for this seed and binding
    config_pin: str       # original binding, not an arbitrary JSON file digest
    writer_sha: str       # approved formal writer in its verified deployment
    seed_sha: str         # raw seed.json committed by that receipt
    order_source_sha: str # independent, prior ordered-key reference
    ids_sha: str          # common.ids_digest of those original keys
    fold_source_sha: str  # reviewed S4 module, resolved by its original loader
    previous_row_pin: object  # None only if seed -> rows is explicitly approved
    previous_pair_pin: object # None only if independent derivation is approved


@dataclass(frozen=True, repr=False)
class Origin:
    # Produced only by the custodian after checking the original release.
    # None of these capabilities takes seed.json or the row file as a source.
    binding: Binding
    keys: tuple
    ids_digest: object    # original common.ids_digest(list_of_keys)
    fold_of: object       # original S4.fold_of(key)
    identity: object      # original writer identity(list_of_lists)


@dataclass(frozen=True, repr=False)
class Bound:
    buffers: tuple
    keys: tuple
    folds: tuple
    order_folds_sha: str


def checked_binding(x):
    require(type(x) is Binding, 'binding')
    require(type(x.model) is str and type(x.scope) is str and type(x.seed) is int
            and (x.model, x.scope, x.seed) == IDENTITY, 'identity')
    require(type(x.names) is tuple and all(type(k) is str for k in x.names)
            and x.names == FIRST, 'paths')
    for k in ('receipt_sha', 'config_pin', 'writer_sha', 'seed_sha',
              'order_source_sha', 'ids_sha', 'fold_source_sha'):
        require(is_pin(getattr(x, k)), k)
    for pin in (x.previous_row_pin, x.previous_pair_pin):
        require(pin is None or is_pin(pin), 'prior-pin')


def unique(pairs):
    obj = {}
    for name, value in pairs:
        require(name not in obj, 'duplicate-key')
        obj[name] = value
    return obj


def parse(data):
    value = json.loads(data, object_pairs_hook=unique)
    require(type(value) is dict, 'object')
    return value


def read_once(reader, path, pin, tag):
    data = reader(path, pin)
    require(type(data) is bytes and sha(data) == pin, tag)
    return data


def _bind(expected, resolve_origin, read_sealed, inputs, entry_pin):
    checked_binding(expected)
    require(callable(resolve_origin) and callable(read_sealed), 'capability')
    origin = resolve_origin()
    require(type(origin) is Origin, 'origin')
    checked_binding(origin.binding)
    require(origin.binding is not expected and origin.binding == expected, 'release')
    require(type(inputs) is dict and set(inputs) in ({FIRST[0]}, set(FIRST))
            and inputs[FIRST[0]] == expected.seed_sha, 'file-list')
    # Snapshot the optional, previously approved row pin before any callback.
    has_row_pin = FIRST[1] in inputs
    fixed = inputs.get(FIRST[1])
    require(has_row_pin == (expected.previous_row_pin is not None)
            and fixed == expected.previous_row_pin, 'row-pin')
    require(entry_pin == expected.previous_pair_pin, 'entry-pin')
    keys = origin.keys
    require(type(keys) is tuple and len(keys) == SIZE
            and all(type(w) is str and w for w in keys)
            and len(set(keys)) == SIZE, 'original-keys')
    require(all(callable(fn) for fn in (origin.ids_digest, origin.fold_of,
                                       origin.identity)), 'codec')
    require(origin.ids_digest(list(keys)) == expected.ids_sha, 'original-order')
    folds = tuple(origin.fold_of(k) for k in keys)
    require(all(type(f) is int and 0 <= f < 5 for f in folds)
            and set(folds) == set(range(5)), 'original-fold')
    fold_pin = origin.identity([[k, f] for k, f in zip(keys, folds)])
    require(is_pin(fold_pin), 'fold-codec')
    pair_pin = entry_digest(keys, folds)
    require(entry_pin is None or entry_pin == pair_pin, 'approved-pairs')

    seed = read_once(read_sealed, FIRST[0], expected.seed_sha, 'seed-bytes')
    meta = parse(seed)
    require(type(meta.get('seed')) is int and
            (meta.get('model'), meta.get('scope'), meta['seed']) == IDENTITY, 'seed-id')
    require(meta.get('binding') == expected.config_pin, 'seed-config')
    require(meta.get('ordered_ids_sha256') == expected.ids_sha, 'seed-order')
    require(meta.get('fold_sha') == fold_pin, 'seed-fold')
    row_pin = meta.get('rows')
    require(is_pin(row_pin) and (not has_row_pin or row_pin == fixed), 'seed-rows')

    rows = read_once(read_sealed, FIRST[1], row_pin, 'row-bytes')
    count = 0
    for line in io.BytesIO(rows):
        if not line.strip():
            continue
        require(count < SIZE, 'row-count')
        rec = parse(line)
        require(rec.get('id') == keys[count], 'row-order')
        f = rec.get('fold')
        require(type(f) is int and f == folds[count], 'row-fold')
        count += 1
    require(count == SIZE, 'row-count')
    return Bound((seed, rows), keys, folds, pair_pin)


def bind_first(*, expected, resolve_origin, read_sealed, inputs, entry_pin):
    """entry_pin=None only for an independently approved derivation path.

    For an existing entry the caller must supply doc['order_folds_sha'].
    The independently authenticated key sequence and fold function remain
    mandatory even with a previous pair pin. No retry or fallback.
    """
    try:
        return _bind(expected, resolve_origin, read_sealed, inputs, entry_pin)
    except Refuse:
        raise
    except Exception:
        raise Refuse('boundary') from None
