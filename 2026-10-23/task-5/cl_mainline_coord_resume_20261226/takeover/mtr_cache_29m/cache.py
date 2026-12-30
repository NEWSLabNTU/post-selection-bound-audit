"""Local development-format prototype. No station, data discovery or reader entry point.
Caller supplies the pinned wfledger package and an authenticated index reference.
Use one fresh directory per ledger. Only receipt-pinned local bytes serve later reads.
"""
from pathlib import Path
import hashlib
import os
import zlib
import numpy as np

from wfledger.ledger import Ledger, Prediction
from wfledger.storage import canonical, json_verified, file_sha

FLOATS = 64 * 30 * 2 + 64
UNIT = 4 * FLOATS + 7
VERSION = 'mtr-raw-cache-1'


def require(ok, why):
    if not ok:
        raise ValueError(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fields(row):
    return (*row, row.kept)


def same(left, right):
    for i, (x, y) in enumerate(zip(fields(left), fields(right))):
        require(x.shape == y.shape and x.dtype.str == y.dtype.str and
                x.tobytes() == y.tobytes(), f'prediction differs field {i}')


def body(pred):
    t, p, top, kept = fields(pred)
    require(t.dtype == p.dtype == np.float32 and
            top.min() >= 0 and kept.min() >= 0 and top.max() < 64 and kept.max() < 64,
            'unrepresentable')
    return b''.join((t.tobytes(), p.tobytes(), top.astype('u1').tobytes(),
                     kept.astype('u1').tobytes()))


def unpack(raw, count, types):
    require(len(raw) == count * UNIT, 'decoded length')
    start = count * 64 * 30 * 2 * 4
    boundary = count * FLOATS * 4
    t = np.frombuffer(raw, 'f4', count * 64 * 30 * 2).reshape(count, 64, 30, 2)
    p = np.frombuffer(raw, 'f4', count * 64, offset=start).reshape(count, 64)
    top = np.frombuffer(raw, 'u1', count, offset=boundary).astype(types[0])
    out = Prediction((t, p, top))
    out.kept = np.frombuffer(raw, 'u1', offset=boundary + count).reshape(count, 6).astype(types[1])
    return out


def encode(raw, base):
    # Formal byte planes use adjacent actions as predictors. Certificate uses the
    # matching formal local block. Fallback never exceeds the uncompressed payload.
    a = np.frombuffer(raw, 'u1').copy()
    if base is not None:
        a ^= np.frombuffer(base, 'u1')
    else:
        tr = a[:len(raw)//UNIT * 15360].reshape(-1, 15360)
        tr[1:] = tr[1:] ^ tr[:-1]
    n = len(raw)//UNIT * 4 * FLOATS
    packed = zlib.compress(a[:n].reshape(-1, 4).T.tobytes() + a[n:].tobytes(), 1)
    return ('xor', packed) if len(packed) < len(raw) else ('raw', raw)


def decode(codec, packed, base, count):
    if codec == 'raw':
        return packed
    require(codec == 'xor', 'codec')
    a = np.frombuffer(zlib.decompress(packed), 'u1').copy()
    require(len(a) == count * UNIT, 'decoded length')
    n = count * 4 * FLOATS
    a[:n] = a[:n].reshape(4, -1).T.flatten()
    if base is not None:
        a ^= np.frombuffer(base, 'u1')
    else:
        tr = a[:count * 15360].reshape(count, 15360)
        np.bitwise_xor.accumulate(tr, axis=0, out=tr)
    return a.tobytes()


def new_file(path, data):
    with path.open('xb') as f:
        require(f.write(data) == len(data), 'short write')
        f.flush()
        os.fsync(f.fileno())
    require(file_sha(path) == sha(data), 'file readback')


def bind(source, seed, packing, base):
    require(packing in ('formal', 'certificate') and source.header['packing'] == packing
            and seed == source.header['model']['seed'], 'ledger identity')
    require((base is None) == (packing == 'formal'), 'reference role')
    if base is not None:
        require(base.header['packing'] == 'formal' and source.header['model'] == base.header['model']
                and len(source.windows) == len(base.windows), 'formal identity')
        for a, b in zip(source.windows, base.windows):
            for key in ('window_id', 'actions', 'input_sha256', 'vehicle_day'):
                require(a[key] == b[key], 'formal mismatch ' + key)


def stage(index, digest, seed, packing, dest, limit, base=None, use_codec=True):
    """One verified source read per shard. limit bounds payload only. No remote fallback."""
    src = Ledger(index, digest)
    bind(src, seed, packing, base)
    dest = Path(dest)
    dest.mkdir(mode=0o700)
    for name, expected in [('HEADER.json', src.index['header_sha256']), ('INDEX.json', digest)]:
        buf = (src.directory / name).read_bytes()
        require(sha(buf) == expected, 'index changed')
        new_file(dest / name, buf)
        del buf
    rows = []
    with (dest / 'blocks.bin').open('xb+') as out:
        for meta in src.windows:
            prediction = src.read_predictions(meta)
            raw = body(prediction)
            ids = [v.dtype.str for v in fields(prediction)[2:]]
            count = len(meta['actions'])
            ref = None if base is None or not use_codec else body(base.by_key(meta['window_id']))
            codec, packed = encode(raw, ref) if use_codec else ('raw', raw)
            start = out.tell()
            require(start + len(packed) <= limit, 'payload budget')
            require(out.write(packed) == len(packed), 'short write')
            out.flush()
            out.seek(start)
            copied = out.read(len(packed))
            require(sha(copied) == sha(packed), 'physical readback')
            restored = decode(codec, copied, ref, count)
            same(prediction, unpack(restored, count, ids))
            rows.append(dict(window=meta['window_id'], start=start, size=len(packed),
                             codec=codec, types=ids, packed=sha(packed), body=sha(raw)))
        os.fsync(out.fileno())
    receipt = canonical(dict(schema=VERSION, index=digest, seed=seed, packing=packing,
                             base=None if base is None else base.digest,
                             byteorder=np.dtype('f4').str, rows=rows))
    new_file(dest / 'receipt.json', receipt)
    return sha(receipt)


class CachedLedger:
    """Drop-in prediction interface for an externally bound, prechecked ledger."""
    def __init__(self, dest, digest, index_digest, seed, packing, base=None):
        self.directory = Path(dest)
        info = json_verified(self.directory / 'receipt.json', digest)
        require(info['schema'] == VERSION and info['byteorder'] == np.dtype('f4').str and
                (info['seed'], info['packing'], info['index']) == (seed, packing, index_digest),
                'receipt identity')
        require(info['base'] == (None if base is None else base.digest), 'reference digest')
        local = Ledger(self.directory, index_digest)
        bind(local, seed, packing, base)
        self.header, self.windows, self.index = local.header, local.windows, local.index
        self.digest, self.sha256, self.base = digest, index_digest, base
        self.blocks = self.directory / 'blocks.bin'
        self.desc = {}
        pos = 0
        require(len(info['rows']) == len(self.windows), 'window count')
        for meta, row in zip(self.windows, info['rows']):
            wid = meta['window_id']
            require(row['window'] == wid and row['start'] == pos and
                    0 < row['size'] <= len(meta['actions']) * UNIT, 'block layout')
            self.desc[wid] = meta, row
            pos += row['size']
        require(self.blocks.stat().st_size == pos, 'payload size')
        for key in self.desc:
            self.by_key(key)

    def by_key(self, key):
        meta, row = self.desc[key]
        with self.blocks.open('rb') as f:
            f.seek(row['start'])
            buf = f.read(row['size'])
        require(sha(buf) == row['packed'], 'packed digest')
        ref = None if self.base is None or row['codec'] == 'raw' else body(self.base.by_key(key))
        count = len(meta['actions'])
        raw = decode(row['codec'], buf, ref, count)
        require(sha(raw) == row['body'], 'unpacked digest')
        return unpack(raw, count, row['types'])

    def read_predictions(self, meta):
        wid = meta['window_id']
        require(meta == self.desc[wid][0], 'metadata mismatch')
        return self.by_key(wid)


def budget(files, block, free, other, extra, margin, free_inodes, extra_inodes):
    """Per destination. extra includes other new objects, temporary space and directory blocks."""
    values = [*files, block, free, other, extra, margin, free_inodes, extra_inodes]
    require(all(type(x) is int and x >= 0 for x in values) and block > 0, 'invalid budget')
    allocated = sum(((x + block - 1) // block) * block for x in files)
    need = allocated + other + extra + margin
    inode_need = len(files) + extra_inodes
    require(free >= need, 'free bytes')
    require(free_inodes >= inode_need, 'free inodes')
    return need, inode_need
