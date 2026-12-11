#!/usr/bin/env python3
"""CL102 I/O diagnostic: read-only, CPU only, writes only into its own new --out-dir (the only argument).

Order: nvidia-smi first (stops if it fails); disk/CPU/memory facts; (b)/(c) 2,000 random samples of root 0007 through the formal
sample path, workers 0 then workers 2, the two passes on disjoint samples; last, (a) sequential read of the first 2 GiB of root 0012's 0.h5.
Sample path: rev10 config resolve, load_runtime (rt.build_dataset = load_autobot_route's build_dataset), check_bound_sources,
check_read_layout and resolve_model_config on root 0007 alone, IdentityTrackingDataset, build_loader.  Not reproduced:
entry_launcher's process start (-I -S, .pth), the frozen membership checks of build_data, Lightning's worker_init_fn.
"H5 read" is the time of __getitem__ (base_dataset lines 502-513: group read and bytes decode, nothing else);
"other" is collate (collate_fn plus the index list), both timed where they run, in the worker when workers > 0."""
import argparse
import json
import os
import random
import subprocess
import sys
import time

CHUNK = 16 << 20
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ENTRY_SRC = P + '/code/task_CL99_formal'  # the deployed rev10 code of the formal run
CONFIG = ENTRY_SRC + '/configs/formal-s20261006-main.json'
CONFIG_SHA256 = '280d7e401fe3bb2573c1089067217d90b4fc601fc0d9b113e3a8431df48b91d0'
SAMPLE_ROOT, READ_ROOT = 'train-s02-batch-0007-autobot-full', 'train-s02-batch-0012-autobot-full'
SAMPLES, WORKERS, READ_BYTES = 2000, (0, 2), 2 << 30


class Diag(RuntimeError):
    """Raised with the field or record that failed."""


def run_cmd(argv):
    try:
        p = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {'argv': argv, 'returncode': None, 'error': repr(exc)}
    return {'argv': argv, 'returncode': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr}


def cached_kib():
    try:
        with open('/proc/meminfo') as fh:  # read to the end: procfs reports size 0
            text = fh.read()
    except OSError:
        return None
    rows = [line.split() for line in text.splitlines() if line.startswith('Cached:')]
    return int(rows[0][1]) if rows else None


def sequential_read(path, limit):
    size = os.path.getsize(path)
    want, done = min(size, limit), 0
    fd = os.open(path, os.O_RDONLY | getattr(os, 'O_BINARY', 0))
    t0 = time.perf_counter()
    try:
        while done < want:
            block = os.read(fd, min(CHUNK, want - done))
            if not block:
                raise Diag('%s: file ended at %d of %d bytes' % (path, done, want))
            done += len(block)
    finally:
        os.close(fd)
    s = time.perf_counter() - t0
    return {'path': path, 'file_bytes': size, 'read_bytes': done, 'whole_file': size <= limit, 'seconds': s,
            'mb_per_s': done / 1e6 / s if s > 0 else None}


class Timed:
    """Wraps IdentityTrackingDataset; returns the batch unchanged plus the timings, so the worker-to-main transfer stays in the wall time."""

    def __init__(self, tracking):
        self.tracking = tracking  # only reached through Subset, which takes its length from the index list

    def __getitem__(self, idx):
        t0 = time.perf_counter()
        item = self.tracking[idx]
        return time.perf_counter() - t0, item

    def collate(self, items):
        t0 = time.perf_counter()
        batch = self.tracking.collate([item for _s, item in items])
        return {'batch': batch, 'getitem_s': [s for s, _item in items], 'collate_s': time.perf_counter() - t0, 'pid': os.getpid()}


def prepare(entry_src, config, config_sha, mode, sample_root, read_root):
    if entry_src not in sys.path:
        sys.path.insert(0, entry_src)
    import entry_config
    import entry_launcher
    import train_entry
    got = train_entry.sha256_file(config)
    if got != config_sha:
        raise Diag('config %s: SHA %s differs from %s' % (config, got, config_sha))
    with open(config, encoding='utf-8') as fh:
        values = entry_config.resolve(json.load(fh), mode)
    entry_launcher.check_code(entry_src, values['entry_code_sha256'])
    found = {}
    for root_id in (sample_root, read_root):
        found[root_id] = [r for r in values['train_roots'] if r['root_id'] == root_id]
        if len(found[root_id]) != 1:
            raise Diag('train_roots: %d entries with root_id %r' % (len(found[root_id]), root_id))
    roots = found[sample_root]
    os.environ.update(values['required_process_env'])
    os.environ['CUDA_VISIBLE_DEVICES'] = ''  # after the bound env: this tool never sees a GPU
    rt = train_entry.load_runtime(values)
    train_entry.check_bound_sources(values)
    one = dict(values, train_roots=roots)
    train_entry.check_read_layout(one)
    cfg = train_entry.resolve_model_config(rt, one)
    return rt, train_entry, one, cfg, found[read_root][0]


def sample_pass(rt, train_entry, values, cfg, workers, indices):
    import entry_determinism
    import entry_samples
    entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    t0 = time.perf_counter()
    dataset = rt.build_dataset(cfg, val=False)
    build_s = time.perf_counter() - t0
    if max(indices) >= len(dataset):
        raise Diag('index %d beyond the %d samples of %s' % (max(indices), len(dataset), values['train_roots'][0]['root_id']))
    generator = rt.torch.Generator()
    generator.manual_seed(values['seed'])
    timed = Timed(entry_samples.IdentityTrackingDataset(dataset))
    loader = train_entry.build_loader(rt, dict(values, load_num_workers=workers), timed, indices, generator)
    rows, seen = [], []
    start = last = time.perf_counter()
    for b, out in enumerate(loader):
        now = time.perf_counter()
        seen.extend(out['batch']['cl89_sample_indices'])
        rows.append({'batch': b, 'n': len(out['getitem_s']), 'wait_s': now - last, 'h5_sum_s': sum(out['getitem_s']),
                     'h5_max_s': max(out['getitem_s']), 'collate_s': out['collate_s'], 'pid': out['pid'], 'h5_each_s': out['getitem_s']})
        last = now
    wall = time.perf_counter() - start
    if sorted(seen) != sorted(indices):
        raise Diag('workers=%d: the loader returned %d indices, not the %d requested' % (workers, len(seen), len(indices)))
    dataset.close_files()
    getattr(type(dataset)._get_file, 'cache_clear', lambda: None)()  # no open handle is inherited by the next pass's workers
    each = sorted(s for r in rows for s in r['h5_each_s'])
    pick = lambda q: each[min(len(each) - 1, int(q * len(each)))]
    return {'workers': workers, 'samples': len(seen), 'batches': len(rows), 'in_request_order': seen == list(indices), 'dataset_build_s': build_s, 'dataset_len': len(dataset),
            'wall_s': wall, 'samples_per_s': len(seen) / wall if wall > 0 else None, 'h5_total_s': sum(each), 'h5_mean_s': sum(each) / len(each),
            'h5_p50_s': pick(0.5), 'h5_p95_s': pick(0.95), 'h5_max_s': each[-1], 'collate_total_s': sum(r['collate_s'] for r in rows),
            'main_wait_total_s': sum(r['wait_s'] for r in rows), 'sample_keys': [dataset.data_loaded_keys[i] for i in indices], 'rows': rows}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--out-dir', required=True, help='must not exist')
    args = p.parse_args(argv)
    os.mkdir(args.out_dir)  # FileExistsError: nothing else runs
    with open(os.path.join(args.out_dir, 'log.jsonl'), 'x', encoding='utf-8') as log:
        def emit(kind, value):
            log.write(json.dumps({'kind': kind, 't_unix': time.time(), 'value': value}, ensure_ascii=False) + '\n')
            log.flush()
            return value
        result = {'tool': 'cl102-io-diag-v2', 'argv': sys.argv if argv is None else argv, 'python': sys.version}
        result['nvidia_smi'] = emit('nvidia_smi', run_cmd(['nvidia-smi']))
        if result['nvidia_smi']['returncode'] != 0:
            raise Diag('nvidia-smi did not succeed; nothing else was run')
        rt, train_entry, values, cfg, read_root = prepare(ENTRY_SRC, CONFIG, CONFIG_SHA256, 'train', SAMPLE_ROOT, READ_ROOT)
        dirs = [values['train_roots'][0]['h5_dir'], read_root['h5_dir']]
        result['system'] = emit('system', {'lsblk': run_cmd(['lsblk', '-o', 'NAME,ROTA,SIZE,MOUNTPOINT']), 'df_h': run_cmd(['df', '-h'] + dirs),
                                           'nproc': run_cmd(['nproc']), 'free_g_before': run_cmd(['free', '-g'])})
        n = len(rt.build_dataset(cfg, val=False))
        if SAMPLES * len(WORKERS) > n:
            raise Diag('%d samples x %d passes > %d in %s' % (SAMPLES, len(WORKERS), n, SAMPLE_ROOT))
        pool = random.Random(values['seed']).sample(range(n), SAMPLES * len(WORKERS))  # passes never share a sample
        result['passes'] = []
        for k, w in enumerate(WORKERS):
            cached = cached_kib()
            part = pool[k * SAMPLES:(k + 1) * SAMPLES]
            result['passes'].append(emit('pass', dict(sample_pass(rt, train_entry, values, cfg, w, part), cached_kib_before=cached)))
        result['cached_kib_before_a'] = cached_kib()
        result['a_sequential'] = emit('a_sequential', sequential_read(os.path.join(read_root['h5_dir'], '0.h5'), READ_BYTES))
        result['free_g_after'] = run_cmd(['free', '-g'])
        with open(os.path.join(args.out_dir, 'result.json'), 'x', encoding='utf-8') as fh:
            json.dump(result, fh, ensure_ascii=False, indent=1)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
