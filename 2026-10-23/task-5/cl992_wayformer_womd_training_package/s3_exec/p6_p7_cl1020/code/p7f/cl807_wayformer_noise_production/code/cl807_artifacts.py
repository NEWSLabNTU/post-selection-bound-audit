"""Version-bound shard storage and rehearsal/production receipts."""

import io
import os
from pathlib import Path
import re
import shutil

import numpy as np

from cl807_forward import METHODS, PREDICTION_FIELDS, VERSIONS, predict_window
from cl807_frozen import AMPS
from wfledger.history import FUTURE, MODES
from wfledger.ledger import batch_slices
from wfledger.storage import canonical, digest, file_sha, json_new, json_read


REMOTE_ROOT = Path('/tmp3/thsxw_wf/cl807')
DISK_RESERVE = 10**12
HEX = re.compile(r'[a-f0-9]{64}')


def disk_guard(path, pending=0):
    free = shutil.disk_usage(path).free
    if free - pending < DISK_RESERVE:
        raise RuntimeError(f'disk stop: available={free}, pending={pending}, reserve={DISK_RESERVE}, path={path}')
    return free


def require_remote_root(work):
    root = Path(work).resolve()
    if root.parent != REMOTE_ROOT or root == REMOTE_ROOT:
        raise ValueError('CL807 work must be one standalone run below the approved /tmp3 root')
    if root.stat().st_dev != Path('/tmp3').stat().st_dev:
        raise ValueError('CL807 WORK and DATA must be on /tmp3')
    disk_guard(root)
    return root


def prediction_shape(method):
    return (MODES, FUTURE, 5) if method == 'N2' else (MODES, 30, 2)


def verify_arrays(method, arrays, n):
    if set(arrays) != set(PREDICTION_FIELDS):
        raise ValueError('prediction array fields differ')
    t, p, m = (arrays[key] for key in PREDICTION_FIELDS)
    if (t.shape != (n, *prediction_shape(method)) or p.shape != (n, MODES) or m.shape != (n,)
            or t.dtype != np.float32 or p.dtype != np.float32 or m.dtype != np.int16
            or not np.isfinite(t).all() or not np.isfinite(p).all()
            or not np.array_equal(np.argmax(p, axis=-1), m)):
        raise ValueError('prediction shape, dtype, order or Top-1 differs')


def encode_predictions(header, meta, arrays):
    verify_arrays(header['method'], arrays, len(meta['keys']))
    wire = dict(identity=header, window=meta)
    buffer = io.BytesIO()
    np.savez(buffer, side_json=np.frombuffer(canonical(wire), dtype=np.uint8), **arrays)
    return buffer.getvalue()


def decode_predictions(raw, header, meta):
    with np.load(io.BytesIO(raw), allow_pickle=False) as data:
        if set(data.files) != {'side_json', *PREDICTION_FIELDS}:
            raise ValueError('prediction file contains unexpected members')
        if data['side_json'].tobytes() != canonical(dict(identity=header, window=meta)):
            raise ValueError('embedded seed, method, ordinal, version or window differs')
        arrays = {name: data[name] for name in PREDICTION_FIELDS}
    verify_arrays(header['method'], arrays, len(meta['keys']))
    return arrays


def share_identity(binding, method, a, version, *, scope, windows_sha, zero=False):
    if (method not in METHODS or a not in range(len(AMPS[method])) or version not in VERSIONS
            or scope not in ('rehearsal', 'production', 'gate', 'fixture') or not HEX.fullmatch(windows_sha)):
        raise ValueError('invalid registered share identity')
    return {**binding, 'schema': 'cl807-noise-v1', 'method': method, 'amplitude_index': a,
            'amplitude_m': 0.0 if zero else AMPS[method][a], 'version': version, 'scope': scope,
            'window_set_sha256': windows_sha, 'packing': 'formal', 'batch_size': 128,
            'store': 'full' if method == 'N2' else 'xy30'}


def action_expectation(prepared, version):
    """Reconstruct the same requested keys and input digests before accepting resume."""
    from cl807_forward import batch_input_hashes
    from wfledger.storage import array_sha

    keys, hashes = [], []
    for batch in prepared.batches('formal', version):
        keys.extend(batch.keys)
        hashes.extend(batch_input_hashes(prepared.window, batch, array_sha(prepared.window.maps)))
    return keys, hashes


def save_exclusive(path, data, verify_space):
    if verify_space:
        disk_guard(path.parent, len(data))
    with path.open('xb') as file:
        file.write(data)
        file.flush()
        os.fsync(file.fileno())


class Share:
    """One method/ordinal/version. An orphan or mismatched committed pair stops."""

    def __init__(self, directory, header, *, verify_space=True):
        self.path, self.header, self.verify_space = Path(directory), header, verify_space
        identity = self.path / 'HEADER.json'
        if self.path.exists():
            if json_read(identity) != header:
                raise ValueError(f'existing share header differs: {self.path}')
        else:
            if verify_space:
                disk_guard(self.path.parent)
            self.path.mkdir()
            json_new(identity, header)
        self.header_sha = file_sha(identity)

    def existing(self, wid):
        if not HEX.fullmatch(wid):
            raise ValueError('non-canonical requested window id')
        index = self.path / (wid + '.json')
        shard = self.path / (wid + '.npz')
        if index.exists() != shard.exists():
            raise ValueError(f'incomplete shard/index pair: {wid}')
        if not index.exists():
            return None
        record = json_read(index)
        if (record['window_id'] != wid or record['header_sha256'] != self.header_sha
                or record['version'] != self.header['version'] or record['file'] != shard.name):
            raise ValueError('readback version, header or window key differs')
        raw = shard.read_bytes()
        if digest(raw) != record['sha256']:
            raise ValueError('prediction bytes differ from committed index')
        return record, decode_predictions(raw, self.header, record['meta'])

    def commit(self, meta, arrays):
        wid = meta['window_id']
        if not HEX.fullmatch(wid):
            raise ValueError('non-canonical window id')
        raw = encode_predictions(self.header, meta, arrays)
        path = self.path / (wid + '.npz')
        result = dict(window_id=wid, version=self.header['version'], header_sha256=self.header_sha,
                      file=path.name, bytes=len(raw), sha256=digest(raw), meta=meta)
        if self.verify_space:
            disk_guard(self.path, len(raw) + len(canonical(result)) + 1)
        save_exclusive(path, raw, self.verify_space)
        json_new(self.path / (wid + '.json'), result)
        return result

    def produce(self, prepared, adapter, *, mark=None, observe=None):
        if not prepared.count:
            if self.existing(prepared.window.identity) is not None:
                raise ValueError('a zero-candidate search window has a committed shard')
            return None, False
        version = self.header['version']
        saved = self.existing(prepared.window.identity)
        if saved is not None:
            record, _ = saved
            if mark is not None:
                raise ValueError('each K fixture must have a fresh destination')
            keys, hashes = action_expectation(prepared, version)
            if (record['meta']['keys'] != keys or record['meta']['input_sha256'] != hashes
                    or record['meta']['batches'] != [list(x) for x in batch_slices(len(keys), 'formal')]):
                raise ValueError('committed prediction row order, inputs or batch offsets differ')
            return record, True
        meta, arrays = predict_window(prepared, 'formal', version, adapter, marker=mark, observe=observe)
        committed = self.commit(meta, arrays)
        record, _ = self.existing(meta['window_id'])
        if committed != record:
            raise ValueError('newly committed index changed')
        return record, False

    def finish(self, keys):
        rows = []
        for wid in keys:
            record = self.existing(wid)
            if record is None:
                raise ValueError(f'missing planned window prediction: {wid}')
            item = record[0]
            rows.append({name: item[name] for name in ('window_id', 'version', 'header_sha256', 'file', 'bytes', 'sha256')})
        doc = dict(identity=self.header, header_sha256=self.header_sha, windows=rows)
        path = self.path / 'INDEX.json'
        if path.exists():
            if json_read(path) != doc:
                raise ValueError('final index differs from the exact planned rows')
        else:
            if self.verify_space:
                disk_guard(self.path, len(canonical(doc)) + 1)
            json_new(path, doc)
        expected = {'HEADER.json', 'INDEX.json', *(r['file'] for r in rows),
                    *(r['window_id'] + '.json' for r in rows)}
        if {child.name for child in self.path.iterdir()} != expected:
            raise ValueError('extra or missing files in the share')
        return sorted(expected)


def prediction_manifest(root, planned):
    """Hashes actual files. The complete set is derived from the wave's declared keys."""
    manifest = []
    if {child.name for child in root.iterdir()} != {share.path.name for share, _ in planned}:
        raise ValueError('wave share directory identities differ from the exact plan')
    for share, window_ids in planned:
        for name in share.finish(window_ids):
            path = share.path / name
            manifest.append(dict(path=path.relative_to(root).as_posix(), sha256=file_sha(path),
                                 bytes=path.stat().st_size, identity=share.header))
    return manifest
