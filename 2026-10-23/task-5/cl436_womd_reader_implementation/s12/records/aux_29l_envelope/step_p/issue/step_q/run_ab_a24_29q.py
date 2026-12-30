"""Read-only original-custodian AutoBot A24 call for the frozen issued inputs."""
from __future__ import annotations

import csv
from dataclasses import dataclass
import hashlib
import io
import json
import os
from pathlib import PurePosixPath
import re
import stat

import numpy as np

import a24_m as a24
import autobot_a24_29p as adapter
import old_draw
from top1_ab_a24 import prepare_seed
from receipt_projection import pick

CONFIG_SHA = '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'
DRAW_SHA = 'c4c3ce043e6c2ebabf10fd417507b13d28128461973b08c9fc3f13d3f0cf4f9a'
RUN = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root'
AXIS = '/home/thsxw/cl1329_b2_01/AUX29L-ND01/receipt.json'
SEEDS = tuple(a24.entry29l.SEEDS)
DRAWS = 20000


@dataclass(frozen=True)
class Member:
    role: str
    path: str
    pin: str | None = None
    seed: str | None = None
    key: str | None = None


@dataclass(frozen=True)
class Ledger:
    seed: str
    root: str
    header_pin: str
    index_pin: str


@dataclass(frozen=True)
class Plan:
    config_pin: str
    cache: Member
    folds: Member
    ledgers: tuple
    run: str
    axis: str
    draw_pin: str
    n: int


@dataclass(frozen=True)
class SeedEvidence:
    keys: tuple
    ordered: str
    fold_pin: str
    passed: bool
    product_pin: str
    index: bytes
    store: Member


def _require(ok, label):
    if not ok:
        raise ValueError(label)


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _project(raw, *fields):
    return pick(raw, dict.fromkeys(fields, 1))


def _ordered(keys):
    return _sha(json.dumps(list(keys), ensure_ascii=False, separators=(',', ':')).encode())


def _absolute(path):
    p = PurePosixPath(path)
    _require(p.is_absolute() and p.as_posix() == path and '..' not in p.parts
             and p.anchor == '/', 'member-path')
    return p


def bind_issued_config(config_raw):
    """Resolve exact ordinary paths from the locally accepted configuration."""
    _require(type(config_raw) is bytes and _sha(config_raw) == CONFIG_SHA, 'issued-config')
    cfg = pick(config_raw, {'cache': {'dir': 1, 'index_sha256': 1}, 'folds': 1,
                           'ledgers': {s: {'dir': 1, 'header_sha256': 1, 'index_sha256': 1} for s in SEEDS}})
    cache = cfg['cache']
    folds_path, folds_pin = cfg['folds']
    ledgers = tuple(Ledger(seed, cfg['ledgers'][seed]['dir'],
                           cfg['ledgers'][seed]['header_sha256'],
                           cfg['ledgers'][seed]['index_sha256']) for seed in SEEDS)
    return Plan(CONFIG_SHA, Member('cache-index', cache['dir'] + '/WINDOWS.jsonl', cache['index_sha256']),
                Member('folds', folds_path, folds_pin), ledgers, RUN, AXIS, DRAW_SHA, 5858)


def read_regular(path):
    """Linux read-only open with a no-symlink walk and before/after byte identity."""
    pieces = _absolute(path).parts[1:]
    directory = os.O_PATH | os.O_DIRECTORY | os.O_CLOEXEC | os.O_NOFOLLOW
    parent = os.open('/', directory)
    try:
        for piece in pieces[:-1]:
            following = os.open(piece, directory, dir_fd=parent)
            os.close(parent)
            parent = following
        flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
        fd = os.open(pieces[-1], flags, dir_fd=parent)
        with os.fdopen(fd, 'rb') as stream:
            first = os.fstat(stream.fileno())
            _require(stat.S_ISREG(first.st_mode), 'member-type')
            buf = stream.read()
            last = os.fstat(stream.fileno())
            named = os.stat(pieces[-1], dir_fd=parent, follow_symlinks=False)
            def stamp(s):
                return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns
            _require(len(buf) == first.st_size and stamp(first) == stamp(last) == stamp(named),
                     'member-changed')
        return buf
    finally:
        os.close(parent)


class _Reader:
    def __init__(self, authorize, read):
        self.authorize = authorize
        self.read = read
        self.used = set()

    def admit(self, member):
        _absolute(member.path)
        pin = self.authorize(member)
        _require(type(pin) is str and re.fullmatch('[a-f0-9]{64}', pin) is not None,
                 'member-admission-' + member.role)
        _require(member.pin is None or pin == member.pin, 'member-pin-' + member.role)
        return member, pin

    def take(self, admitted):
        member, pin = admitted
        _require(member.path not in self.used, 'member-already-read')
        self.used.add(member.path)
        buf = self.read(member.path)
        _require(type(buf) is bytes and _sha(buf) == pin, 'member-bytes-' + member.role)
        return buf

    def get(self, member):
        return self.take(self.admit(member))


def _products(raw):
    out = {}
    for line in raw.decode('utf-8').splitlines():
        pin, delimiter, rel = line.partition('  ')
        _require(delimiter and rel and rel not in out and re.fullmatch('[a-f0-9]{64}', pin),
                 'product-manifest')
        out[rel] = pin
    return out


def _seed_admin(reader, plan, ledger, status):
    seed = ledger.seed
    seed_rel = 'seed/' + seed + '/'
    s = status['seeds'][seed]
    _require(s['state'] == 'complete' and type(s['products_sha256']) is str, 'seed-complete')
    product_pin = s['products_sha256']
    products = _products(reader.get(Member('products', plan.run + '/' + seed_rel + 'SHA256SUMS.txt',
                                          product_pin, seed)))

    def product(leaf, role):
        rel = seed_rel + leaf
        return Member(role, plan.run + '/' + rel, products[rel], seed)

    meta = _project(reader.get(product('INPUT_STATUS.json', 'input-status')),
                    'seed', 'state', 'gate_pass', 'n', 'ordered_ids_sha256')
    final = _project(reader.get(product('FINAL_IDS.json', 'final-ids')), 'ids', 'n',
                     'ordered_ids_sha256', 'fold_sha256')
    _require(type(final['ids']) is list and type(final.get('fold_sha256')) is str, 'final-schema')
    keys = tuple(final['ids'])
    ordered = _ordered(keys)
    _require(type(meta['seed']) is int and meta['seed'] == int(seed) and meta['state'] == 'complete'
             and type(meta['gate_pass']) is bool and type(meta['n']) is int and type(final['n']) is int
             and meta['n'] == final['n'] == len(keys) == plan.n and len(set(keys)) == len(keys)
             and all(type(k) is str and k for k in keys)
             and meta['ordered_ids_sha256'] == final['ordered_ids_sha256'] == ordered, 'seed-final-order')
    head = _project(reader.get(Member('ledger-header', ledger.root + '/HEADER.json', ledger.header_pin, seed)),
                    'seed', 'store', 'cache_index_sha256')
    _require(head['seed'] == int(seed) and head['store'] == 'xy30'
             and head['cache_index_sha256'] == plan.cache.pin, 'ledger-header')
    index = reader.get(Member('ledger-index', ledger.root + '/INDEX.json', ledger.index_pin, seed))
    return SeedEvidence(keys, ordered, final['fold_sha256'], meta['gate_pass'], product_pin, index,
                        product('store_' + seed + '.npz', 'mixed-error-store'))


def _support(reader, plan, keys, version):
    wanted = set(keys)
    layout, folds = {}, {}
    cache = reader.get(plan.cache)
    for line in cache.splitlines():
        if not line:
            continue
        row = _project(line, 'scenario_id', 'window_id', 'superset_index', 'status', 'native',
                       'deletion', 'replacement', 'order')
        k = row['scenario_id']
        if k not in wanted:
            continue
        n, count, index = row['deletion'], row['replacement'], row['superset_index']
        _require(k == row['window_id'] and k not in layout and row['status'] == 'cached' and row['native'] == 1
                 and row['order'] == n and all(type(x) is int and x >= 0 for x in (n, count, index))
                 and count % 14 == 0, 'cache-menu')
        layout[k] = n, count // 14, index
    for row in csv.DictReader(io.StringIO(reader.get(plan.folds).decode('utf-8-sig'), newline='')):
        k = row['scenario_id']
        if k in wanted:
            index, fold = int(row['superset_index']), int(row['fold'])
            _require(k not in folds and k in layout and index == layout[k][2]
                     and fold == a24.cell_k.fold_of(k), 'original-fold')
            folds[k] = fold
    _require(set(layout) == set(folds) == wanted, 'original-roster')
    out = []
    for k in keys:
        n, l, _ = layout[k]
        proof = _sha(json.dumps([version, k, folds[k], n, l], separators=(',', ':')).encode())
        window = a24.Window(k, folds[k], bool(l), n, l, 1 + n + n*l, proof)
        a24.physical('AutoBot', window)
        out.append(window)
    return a24.Scope(tuple(out), sum(w.eligible for w in out), 'top1'), {k: layout[k][2] for k in keys}


def _run(plan, authorize, read, build):
    reader = _Reader(authorize, read)
    status = pick(reader.get(Member('original-status', plan.run + '/run/STATUS.json')),
                  {'seeds': {s: {'state': 1, 'products_sha256': 1} for s in SEEDS}})
    shared = _project(reader.get(Member('original-draw-receipt', plan.run + '/shared/INDEX_RECEIPT.json')),
                      'ordered_ids_sha256', 'fold_sha256', 'shape', 'n', 'draw_ids', 'matrix_sha256_int64_le_c')
    axis = pick(reader.get(Member('original-common-axis', plan.axis)),
                {'axis': {'scheme': 1, 'rank': 1, 'ordered_sha': 1}})['axis']
    _require(tuple(ledger.seed for ledger in plan.ledgers) == SEEDS, 'seed-plan')
    admin = tuple(_seed_admin(reader, plan, ledger, status) for ledger in plan.ledgers)
    final, ordered, fold_pin = admin[0].keys, admin[0].ordered, admin[0].fold_pin
    passed = tuple(s.passed for s in admin)
    _require(any(passed) and all((s.keys, s.ordered, s.fold_pin) == (final, ordered, fold_pin)
                                 for s in admin), 'shared-seed-order')
    keys = a24.axis_nd.restore(final, axis)
    _require(keys == final and shared['ordered_ids_sha256'] == ordered
             and shared['fold_sha256'] == fold_pin
             and shared['shape'] == [DRAWS, plan.n] and shared['n'] == plan.n
             and shared['draw_ids'] == [0, DRAWS - 1]
             and shared['matrix_sha256_int64_le_c'] == plan.draw_pin, 'original-draw-alignment')
    version = _sha(('|'.join((plan.config_pin,) + tuple(s.product_pin for s in admin))).encode())
    scope, indices = _support(reader, plan, keys, version)
    # Settle the mixed-store authority on all three seeds before any of these bytes are read.
    stores = tuple(reader.admit(s.store) for s in admin)
    draws = build(plan.n)
    _require(type(draws) is np.ndarray and draws.shape == (DRAWS, plan.n)
             and draws.dtype == np.dtype('<i8') and draws.flags.c_contiguous
             and _sha(memoryview(draws).cast('B')) == plan.draw_pin, 'original-draw-bytes')
    draws.flags.writeable = False
    header = a24.entry29l.Header('CL436-A24-AutoBot', 'AutoBot', version, axis['ordered_sha'],
                                 plan.draw_pin, SEEDS, passed, tuple(range(DRAWS)), draws, keys)
    source = a24.entry29l.Header(header.batch, 'AutoBot', version, a24.axis_nd.ordered_sha(keys),
                                 plan.draw_pin, SEEDS, passed, header.draw_ids, draws, final)

    def seed_inputs():
        for ledger, record, store in zip(plan.ledgers, admin, stores):
            def take_forecast(seed, key, leaf, expected_sha):
                _require(seed == ledger.seed, 'forecast-seed')
                return reader.get(Member('label-free-forward', ledger.root + '/' + leaf,
                                         expected_sha, seed, key))
            yield prepare_seed(source, scope, ledger.seed,
                               index_raw=record.index, index_sha=ledger.index_pin,
                               error_raw=reader.take(store), error_sha=store[1],
                               error_ordered_sha=record.ordered, superset_by_key=indices,
                               take_admitted_shard=take_forecast)

    return adapter.evaluate(header, source, scope, seed_inputs())


def run_original(config_raw, authorize, *, read=read_regular):
    """Return one aggregate to the admitted holder. No send, write or CLI action."""
    return _run(bind_issued_config(config_raw), authorize, read, old_draw.build_matrix)
