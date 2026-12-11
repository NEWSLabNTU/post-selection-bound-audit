"""File identities, run-scoped bindings and counters for the CL286 truth entry."""
import csv
import hashlib
import importlib.util
import json
import os
import sys
from datetime import datetime
from pathlib import Path


def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2 ** 20), b''):
            h.update(block)
    return h.hexdigest()


def checked(path, expected):
    path = Path(path).resolve(strict=True)
    if path.suffix.lower() in ('.h5', '.hdf5') or digest(path) != expected:
        raise ValueError(f'identity mismatch or invalid metadata path: {path}')
    return path


def load(path):
    with Path(path).open(encoding='utf-8') as stream:
        return json.load(stream)


def save_new(path, body):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(body)
        stream.flush()
        os.fsync(stream.fileno())
    if path.name.endswith(('.draft.json', '.opened.json')):
        descriptor = os.open(str(path.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)


def write_json(path, value):
    save_new(path, json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n')


def csv_rows(path):
    with Path(path).open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f'invalid CSV schema at {path}')
        yield from reader


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def authenticated(freeze_path, freeze_sha, bindings_path, bindings_sha, root=None):
    """Both digests are supplied independently by the later authorized launch."""
    freeze = checked(freeze_path, freeze_sha).read_text(encoding='utf-8')
    mark = '\n\u0060\u0060\u0060json\n'
    if freeze.count(mark) != 1:
        raise ValueError('missing unique signed runtime identity block')
    identity = json.loads(freeze.split(mark)[1].split('\n\u0060\u0060\u0060')[0])
    root = Path(root) if root else Path(__file__).resolve().parent
    checked(root.parent / 'amendment04_deploy.tar', identity['package_sha256'])
    manifest = load(checked(root / 'manifest.json', identity['manifest_sha256']))
    if not {'cl286_runtime.py', 'cl286_truth.py', 'cl286_analysis.py', 'cl286_roles.py', 'config.json'} <= manifest.keys():
        raise ValueError('incomplete deployment manifest')
    for name, sha in manifest.items():
        if Path(name).is_absolute() or '..' in Path(name).parts:
            raise ValueError(f'invalid package member {name}')
        checked(root / name, sha)
    config = load(root / 'config.json')
    bindings = load(checked(bindings_path, bindings_sha))
    if bindings['freeze_sha256'] != freeze_sha:
        raise ValueError('runtime input bindings do not reference this freeze')
    for path, sha in config['dependencies'].items():
        checked(path, sha)
    for name, sha in config['documents'].items():
        checked(root / name, sha)
    modules = ['cl286_runtime', 'cl286_analysis', 'cl286_roles', 'cl286_truth']
    if 'cl286_preflight' in sys.modules:
        modules.append('cl286_preflight')
    for name in modules:
        module = sys.modules.get(name) or (sys.modules['__main__'] if name == 'cl286_truth' else None)
        if module is None:
            raise ValueError(f'missing production import {name}')
        checked(module.__file__, manifest[name + '.py'])
        if root.resolve() == Path(__file__).resolve().parent:
            resolved(module, root / (name + '.py'))
    return config, bindings, manifest


def resolved(module, expected):
    if Path(module.__file__).resolve() != Path(expected).resolve():
        raise ValueError(f'{module.__name__}: resolved import differs from {expected}')


def checked_spec(wrapper, spec, path):
    parts = spec.split('::')
    listing, entry = parts[-2:]
    with open(listing, encoding='utf-8') as stream:
        count = sum(line[65:].strip().lstrip('*') == entry for line in stream)
    if count != 1:
        raise ValueError(f'{listing}: expected one entry for {entry}, found {count}')
    expected, _ = wrapper.resolve_expected(spec)
    return checked(path, expected)


class Access:
    """One counted open per role. The H5 constructor does the original split/unlock check."""
    def __init__(self, factory, receipt, expected_ids, h5_sha=None, opened_path=None):
        self.factory = factory
        self.record = receipt
        self.expected = set(expected_ids)
        self.seen = set()
        self.underlying = None
        self.h5_sha = h5_sha
        self.opened_path = Path(opened_path) if opened_path else None

    def mark_opened(self):
        self.record['opened_at'] = now()
        if self.opened_path is not None:
            write_json(self.opened_path, {k: self.record.get(k) for k in
                       ('opens', 'opened_at', 'role', 'seed', 'epsilon', 'planned_windows')})

    def acquire(self, *args):
        if self.record['opens'] or self.underlying is not None:
            raise ValueError('second open in one role')
        # Retain the handle if the bound constructor fails while mapping cache keys after opening.
        instance = self.factory.__new__(self.factory)
        try:
            self.factory.__init__(instance, *args)
        except BaseException:
            if getattr(instance, 'f', None) is not None:
                self.underlying = instance
                self.record['opens'] += 1
                self.record['truth_gate'] = getattr(instance, 'gate', None)
                self.mark_opened()
            raise
        self.underlying = instance
        self.record['opens'] += 1
        self.gate = self.underlying.gate
        self.record['truth_gate'] = self.gate
        self.mark_opened()
        if self.h5_sha:
            observed = self.identity()
            self.record['observed_h5_sha256'] = observed
            if observed != self.h5_sha:
                raise ValueError('first-open H5 identity mismatch')
        return self

    def identity(self):
        if hasattr(self.underlying, 'synthetic_identity'):
            return self.underlying.synthetic_identity()
        fd = self.underlying.f.id.get_vfd_handle()
        size = os.fstat(fd).st_size
        h = hashlib.sha256()
        offset = 0
        while offset < size:
            data = os.pread(fd, min(8 << 20, size - offset), offset)
            if not data:
                raise ValueError('short read of first opened H5')
            h.update(data)
            offset += len(data)
        return h.hexdigest()

    def get(self, wid):
        if wid in self.seen or wid not in self.expected:
            raise ValueError(f'duplicate or unexpected get {wid}')
        self.record['last_window'] = wid
        self.record['gets'] += 1
        gtmask = self.underlying.get(wid)
        self.seen.add(wid)
        return gtmask

    def finish(self):
        if self.record['opens'] != 1 or self.seen != self.expected:
            raise ValueError('incomplete truth window coverage')

    def close(self):
        self.record['unique_windows'] = len(self.seen)
        if self.underlying is not None:
            self.underlying.f.close()
            self.record['closes'] += 1
