exec env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 ionice -c 3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B -u - <<'S07_PYTHON'
"""Export the exact anchor fields from CL286's bound label-free AutoBot cache."""

import base64
from collections import Counter
from datetime import datetime
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import sys
import tarfile
import time
import zipfile

import numpy as np


ROOT = Path('/home/thsxw/cl131')
CACHE_PATH = '/home/thsxw/cl131/formal_s20261007/cache_v2'
CACHE = Path(CACHE_PATH)
CACHE_HEADER = 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'
LEDGER_HEADERS = {
    '20261006': '7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491',
    '20261007': '26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e',
    '20261008': '9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42',
}
EXPECTED = dict(windows=2915, replaceable=2455, L_ge_32=1445, sum_L=117714,
                sum_k=38011, sum_kL=1647996, aligned_rows_per_method=647360, actions=1688922)
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
HISTORY = {prefix + name for prefix in ('s0_', 'cand_') for name in AGENT_FIELDS}
CONTEXT = {'w_' + name for name in ('map_polylines', 'map_polylines_mask', 'map_polylines_center',
           'track_index_to_predict', 'center_objects_world', 'map_center', 'center_objects_type')}
FEATURES = {'feat_' + name for name in ('dist_t0_m', 'cur_valid', 'hist_valid_frames', 'type_code')}
K, PAST = 14, 21


def check(label, observed, expected):
    if observed != expected:
        raise ValueError(f'{label}: observed={observed!r}, expected={expected!r}')


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')


def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def verified(label, raw, expected):
    check(label, sha256(raw).hexdigest(), expected)
    return raw


def index(raw):
    # CL131 cache and ledger indexes select the last committed row for a window.
    rows = (json.loads(line) for line in raw.splitlines() if line.strip())
    return {row['window_id']: row for row in rows}


def cache_path(cache, name, suffix):
    if re.fullmatch(r'w/[a-f0-9]+\.' + suffix, name) is None:
        raise ValueError(f'invalid cache member {name!r}')
    path = cache / name
    if cache.resolve() not in path.resolve().parents:
        raise ValueError(f'cache member resolves outside its bound root: {name!r}')
    return path


def history_fields(names):
    check('history cache member schema', names, {key + '.npy' for key in HISTORY | CONTEXT | FEATURES})


def project(z, k, outside):
    fields = {}
    for prefix, count in (('s0_', k + 1), ('cand_', outside)):
        mask = z[prefix + 'obj_trajs_mask']
        check(prefix + ' history mask', (mask.shape, mask.dtype), ((count, PAST), np.dtype(bool)))
        fields[prefix + 'obj_trajs_mask'] = mask[:, -1:].copy()
        for name in ('obj_trajs', 'obj_trajs_pos'):
            key = prefix + name
            arr = z[key]
            check(key + ' history shape and floating dtype',
                  (arr.ndim, arr.shape[:2], arr.shape[-1] >= 2, arr.dtype.kind), (3, (count, PAST), True, 'f'))
            fields[key] = arr[:, -1:, :2].copy()
        key = prefix + 'obj_trajs_last_pos'
        arr = z[key]
        check(key + ' last valid history position shape and dtype',
              (arr.ndim, arr.shape[0], arr.shape[-1] >= 2, arr.dtype.kind), (2, count, True, 'f'))
        fields[key] = arr[:, :2].copy()
    return fields


def add(archive, name, raw):
    member = tarfile.TarInfo(name)
    member.size = len(raw)
    archive.addfile(member, io.BytesIO(raw))


def capture():
    started = now()
    header_bytes = verified('frozen CL286 cache HEADER.json', (CACHE / 'HEADER.json').read_bytes(), CACHE_HEADER)
    header = json.loads(header_bytes)
    check('cache split', header['split'], 'dev')
    canonical_header = sha256(canonical(header)).hexdigest()
    cache_index_bytes = (CACHE / 'WINDOWS.jsonl').read_bytes()
    rows = index(cache_index_bytes)
    cached = {wid: row['npz_sha256'] for wid, row in rows.items() if row['status'] == 'cached'}
    check('distinct total/cached windows', (len(rows), len(cached)), (EXPECTED['windows'], EXPECTED['windows']))
    ledgers = {}
    for seed, expected in LEDGER_HEADERS.items():
        ledger = ROOT / ('formal_s' + seed) / 'ledger'
        bound = json.loads(verified(seed + ' formal ledger HEADER.json', (ledger / 'HEADER.json').read_bytes(), expected))
        check(seed + ' ledger canonical cache header', bound['cache_header_sha256'], canonical_header)
        raw = (ledger / 'LEDGER.jsonl').read_bytes()
        entries = index(raw)
        check(seed + ' window ID set', (len(entries), len(set(entries).symmetric_difference(cached))), (len(cached), 0))
        mismatches = sum(entries[wid]['cache_npz_sha256'] != digest for wid, digest in cached.items())
        check(seed + ' per-window input SHA mismatches', mismatches, 0)
        check(seed + ' action count', sum(row['n_actions'] for row in entries.values()), EXPECTED['actions'])
        ledgers[seed] = dict(path=str(ledger), header_file_sha256=expected, index_file_sha256=sha256(raw).hexdigest(),
                             matched_cache_shards=len(entries), mismatches=mismatches)
    print('S07_SOURCE_IDENTITY', json.dumps(dict(cache=str(CACHE), header_file_sha256=CACHE_HEADER,
          index_file_sha256=sha256(cache_index_bytes).hexdigest(), ledgers=ledgers), sort_keys=True), file=sys.stderr, flush=True)

    payload = io.BytesIO()
    counts = Counter()
    projected_index = []
    size = 0
    with tarfile.open(fileobj=payload, mode='w:gz', compresslevel=1) as archive:
        add(archive, 'CACHE_HEADER.json', header_bytes)
        add(archive, 'CACHE_WINDOWS.jsonl', cache_index_bytes)
        for ordinal, wid in enumerate(sorted(cached, key=lambda key: key.encode('utf-8'))):
            row = rows[wid]
            meta_file = cache_path(CACHE, row['meta_file'], 'json')
            meta = json.loads(verified(wid + ' original metadata SHA', meta_file.read_bytes(), row['meta_sha256']))
            check('original window ID and status', (meta['window_id'], meta['status']), (wid, 'cached'))
            slots, candidates = meta['slot_ids'], meta['cand_ids']
            k, L = meta['n_occ'], meta['L_w']
            check('metadata occupancy and L', (len(slots), sum(slot is not None for slot in slots), len(candidates)),
                  (K + 1, k + 1, L))
            shard_path = cache_path(CACHE, row['npz_file'], 'npz')
            read_start = time.monotonic()
            with shard_path.open('rb') as stream:
                with zipfile.ZipFile(stream) as zip_file:
                    names = zip_file.namelist()
                    check('archive member names unique', len(names), len(set(names)))
                    history_fields(set(names))
                stream.seek(0)
                raw = verified(wid + ' original shard SHA', stream.read(), row['npz_sha256'])
            with np.load(io.BytesIO(raw), allow_pickle=False) as z:
                fields = project(z, K, L)
            size += len(raw)
            time.sleep(max(0., len(raw) / (24 << 20) - (time.monotonic() - read_start)))
            projected = io.BytesIO()
            np.savez(projected, **fields)
            data = projected.getvalue()
            name = f'{ordinal:04d}.npz'
            add(archive, name, data)
            projected_index.append(dict(window_id=wid, coverage='cached', slot_ids=slots, candidate_ids=candidates,
                                        name=name, shard_sha256=sha256(data).hexdigest(),
                                        original_meta_sha256=row['meta_sha256'], original_npz_sha256=row['npz_sha256']))
            counts.update(windows=1, replaceable=int(L > 0), L_ge_32=int(L >= 32), sum_L=L, sum_k=k, sum_kL=k * L,
                          aligned_rows_per_method=k * 32 if L >= 32 else 0, actions=1 + k + k * L)
        check('frozen CL286 gate K input counts', dict(counts), EXPECTED)
        manifest = dict(schema='cl788-s07-autobot-anchor-v1', K=K, slots=K + 1, cache=str(CACHE), ledgers=ledgers,
                        header_file_sha256=CACHE_HEADER, canonical_header_sha256=canonical_header,
                        index_file_sha256=sha256(cache_index_bytes).hexdigest(), windows=projected_index,
                        counts=dict(counts), original_shard_bytes=size, observed_start=started, observed_end=now(),
                        native_base_dataset_sha256=header['native_base_dataset_sha256'])
        add(archive, 'INDEX.json', canonical(manifest))
    data = payload.getvalue()
    receipt = dict(bytes=len(data), sha256=sha256(data).hexdigest(), host=241, counts=dict(counts),
                   started=started, finished=now(), archive='autobot_anchor_history.tar.gz', source_bytes=size)
    print('S07_PAYLOAD ' + base64.b64encode(data).decode('ascii'), flush=True)
    print('S07_REMOTE_DONE ' + json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    capture()
S07_PYTHON
