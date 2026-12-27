"""P7 segment 1: the formal xy30 reference, i.e. the zero-amplitude forward of the unchanged scene S0 (CL1020-30a 1.1).
usage: ref_xy30.py PARAMS_JSON PARAMS_SHA256        (started once by waiter.py; a second start refuses)

Every registered window (5,858) from the P5 cache, in the raw UTF-8 byte order of scenario_id (ordinal 0 first, before
any later eligibility filter), batch 128, float32, deterministic.  Stored per window: six modes x 60 steps x 5 values,
the first 30 xy, six probabilities, Top-1.  Two more passes are compared and reported, not gated: the same batches
again (are the bytes identical) and one window per batch (size of the batch-shape effect).
No future value is read: the P5 cache holds none, and the adapter hands the model typed zeros.
"""
import datetime
import hashlib
import importlib
import json
import os
import sys
import time
import traceback
import types
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask', 'track_index_to_predict')
NEED = {'segment', 'seed', 'device', 'output', 'cache', 'cache_sha256', 'windows', 'batch', 'landing',
        'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256', 'min_free_disk_bytes'}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha_file(path):
    value = hashlib.sha256()
    with open(str(path), 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            value.update(block)
    return value.hexdigest()


def need(ok, why):
    if not ok:
        raise ValueError(why)


def write_new(path, data):
    with Path(path).open('xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def dump(path, value):
    write_new(path, json.dumps(value, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False).encode() + b'\n')


def landing(p):
    """The P6 folder: every file again against the manifest the release names."""
    root = Path(p['landing'])
    raw = (root / 'MANIFEST.json').read_bytes()
    need(hashlib.sha256(raw).hexdigest() == p['landing_manifest_sha256'], 'P6 manifest digest differs')
    manifest = json.loads(raw)
    need(manifest['seed'] == p['seed'], 'P6 manifest is of another seed')
    rows = {row['name']: row['sha256'] for row in manifest['files']}
    for name, want in rows.items():
        need(sha_file(root / 'files' / name) == want, 'P6 file differs: ' + name)
    need(rows.get(p['checkpoint']) == p['checkpoint_sha256'] and rows.get(p['config']) == p['config_sha256'],
         'checkpoint or config of the release is not the one P6 moved')
    return root / 'files', rows


def model_factory(files, rows):
    """Wayformer from the moved source: the two bound yaml files, flat, as the upstream entry merges them."""
    import yaml
    source = files / 'source'
    for name in ('unitraj', 'unitraj.models', 'unitraj.models.base_model', 'unitraj.models.wayformer',
                 'unitraj.datasets', 'unitraj.utils'):     # the package __init__ files pull in unrelated models
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(source / name.replace('.', '/'))], name
        sys.modules[name] = module
    cfg = yaml.safe_load((source / 'unitraj/configs/config.yaml').read_bytes())
    cfg.update(yaml.safe_load((source / 'unitraj/configs/method/wayformer.yaml').read_bytes()))
    from omegaconf import OmegaConf
    cfg = OmegaConf.create(cfg)
    wayformer = importlib.import_module('unitraj.models.wayformer.wayformer')
    for name, module in sorted(sys.modules.items()):
        if name.startswith('unitraj') and getattr(module, '__file__', None):
            relative = Path(module.__file__).resolve().relative_to(source.resolve()).as_posix()
            need('source/' + relative in rows, 'a model file is not in the P6 manifest: ' + relative)
    return lambda: wayformer.Wayformer(config=cfg)


def run(p, out):
    sys.path.insert(0, str(HERE))
    from wfledger import adapter as A
    import h5py
    import torch
    files, rows = landing(p)
    need(sha_file(p['cache']) == p['cache_sha256'], 'P5 cache digest differs')
    status = os.statvfs(str(out))
    need(status.f_bavail * status.f_frsize >= p['min_free_disk_bytes'], 'free disk below the floor')
    source_sha = hashlib.sha256(json.dumps({k: v for k, v in rows.items() if k.startswith('source/')},
                                           sort_keys=True).encode()).hexdigest()
    model = A.load_wayformer_checkpoint(model_factory(files, rows), files / p['checkpoint'], p['checkpoint_sha256'],
                                        config_sha256=p['config_sha256'], source_sha256=source_sha, device=p['device'])
    with h5py.File(p['cache'], 'r') as cache:
        ids = sorted(cache.keys(), key=lambda s: s.encode('utf-8'))
        need(len(ids) == p['windows'], 'window count differs: %d' % len(ids))

        def load(names):
            held = {f: [] for f in FIELDS}
            for name in names:
                group = cache[name]
                need(group['scenario_id'][()].decode() == name, 'scenario_id differs from its key: ' + name)
                need(not any('future' in k or '_gt_' in k for k in group.keys()), 'a future field is present: ' + name)
                for f in FIELDS:
                    held[f].append(group[f][()])
            return {f: np.stack(v) for f, v in held.items()}

        def sweep(size, digests=None, store=None, compare=None):
            for start in range(0, len(ids), size):
                fields = load(ids[start:start + size])
                if digests is not None:
                    for i in range(len(fields['obj_trajs'])):
                        digests.append(hashlib.sha256(b''.join(fields[f][i].tobytes() for f in FIELDS)).hexdigest())
                got = model.forward(fields)
                stop = start + len(got[2])
                if store is not None:
                    for part, value in zip(store, got):
                        part[start:stop] = value
                if compare is not None:
                    ref, info = compare
                    for name, part, value in zip(('trajectory', 'probability', 'top1'), ref, got):
                        info['identical_' + name] &= part[start:stop].tobytes() == value.tobytes()
                    info['max_abs_xy30_m'] = max(info['max_abs_xy30_m'], float(
                        np.abs(ref[0][start:stop, :, :30, :2].astype(np.float64) - got[0][:, :, :30, :2]).max()))
                    info['max_abs_probability'] = max(info['max_abs_probability'], float(
                        np.abs(ref[1][start:stop].astype(np.float64) - got[1]).max()))
                    info['top1_changes'] += int((ref[2][start:stop] != got[2]).sum())
                    info['windows'] += len(got[2])

        n, digests = len(ids), []
        store = (np.full((n, 6, 60, 5), np.nan, np.float32), np.full((n, 6), np.nan, np.float32), np.full(n, -1, np.int16))
        t0 = time.monotonic()
        sweep(p['batch'], digests, store)
        seconds = {'reference': time.monotonic() - t0}
        need(np.isfinite(store[0]).all() and np.isfinite(store[1]).all() and (store[2] >= 0).all(), 'a window has no prediction')
        blank = lambda: dict(identical_trajectory=True, identical_probability=True, identical_top1=True,
                             max_abs_xy30_m=0., max_abs_probability=0., top1_changes=0, windows=0)
        passes = {'same_batches_again': blank(), 'one_window_per_batch': blank()}
        for name, size in (('same_batches_again', p['batch']), ('one_window_per_batch', 1)):
            t0 = time.monotonic()
            sweep(size, compare=(store, passes[name]))
            seconds[name] = time.monotonic() - t0
    for name, value in zip(('trajectory_full.npy', 'probability.npy', 'top1.npy'), store):
        with (out / name).open('xb') as handle:
            np.save(handle, value, allow_pickle=False)
    with (out / 'xy30.npy').open('xb') as handle:
        np.save(handle, np.ascontiguousarray(store[0][:, :, :30, :2]), allow_pickle=False)
    write_new(out / 'WINDOWS.jsonl', b''.join(json.dumps(
        dict(ordinal=i, scenario_id=k, input_sha256=d), sort_keys=True).encode() + b'\n' for i, (k, d) in enumerate(zip(ids, digests))))
    cuda = p['device'].startswith('cuda')
    dump(out / 'HEADER.json', dict(
        kind='formal xy30 reference: zero-amplitude S0 forward', seed=p['seed'], model=model.identity, batch=p['batch'],
        order='raw UTF-8 bytes of scenario_id', windows=n, cache_sha256=p['cache_sha256'], comparisons=passes, seconds=seconds,
        params_sha256=sys.argv[2], code={f.relative_to(HERE).as_posix(): sha_file(f) for f in sorted(HERE.rglob('*.py'))},
        numpy=np.__version__, python=sys.version.split()[0], device_name=torch.cuda.get_device_name(0) if cuda else 'cpu',
        peak_allocated_bytes=torch.cuda.max_memory_allocated() if cuda else None,
        peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None, finished=now()))
    return store


def seal(out, store):
    """Read every file back from disk, list it once, then make the set read-only."""
    for name, value in (('trajectory_full.npy', store[0]), ('probability.npy', store[1]), ('top1.npy', store[2]),
                        ('xy30.npy', np.ascontiguousarray(store[0][:, :, :30, :2]))):
        back = np.load(str(out / name), allow_pickle=False)
        need((back.dtype, back.shape, back.tobytes()) == (value.dtype, value.shape, value.tobytes()), 'readback differs: ' + name)
    want = {'trajectory_full.npy', 'probability.npy', 'top1.npy', 'xy30.npy', 'WINDOWS.jsonl', 'HEADER.json', 'START.json'}
    need({f.name for f in out.iterdir()} == want, 'missing or unexpected file before the seal')
    rows = {name: dict(bytes=(out / name).stat().st_size, sha256=sha_file(out / name)) for name in sorted(want)}
    for name in want:
        os.chmod(str(out / name), 0o444)
    dump(out / 'SEAL.json', dict(status='sealed', files=rows, time=now()))
    os.chmod(str(out / 'SEAL.json'), 0o444)
    print('SEALED ' + sha_file(out / 'SEAL.json'), flush=True)


def main():
    raw = Path(sys.argv[1]).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == sys.argv[2], 'parameter file digest differs')
    p = json.loads(raw)
    need(set(p) == NEED and p['segment'] == 'reference', 'parameter names differ')
    out = Path(p['output'])
    out.mkdir(parents=True, mode=0o700)          # an existing folder refuses: one attempt only
    dump(out / 'START.json', dict(pid=os.getpid(), time=now(), params=p, params_sha256=sys.argv[2]))
    try:
        seal(out, run(p, out))
    except BaseException as error:
        dump(out / 'FAILED.json', dict(time=now(), type=type(error).__name__, message=str(error)[:2000],
                                       trace=traceback.format_exc()[-6000:]))
        raise


if __name__ == '__main__':
    main()
