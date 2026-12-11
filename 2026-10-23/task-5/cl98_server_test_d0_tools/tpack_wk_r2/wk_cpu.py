#!/usr/bin/env python3
"""CL v0.98 WK CPU steps: one JSON line out, exit 0 only with no problem.  Started by job_wk.py with CUDA_VISIBLE_DEVICES empty; it reserves nothing and writes nothing but its own stdout.

digest (B2a): an independent CPU consumer.  It builds the training input through the entry's own functions, in run_inner's order: config resolve and flow check, launcher code and .pth check,
load_runtime, check_bound_sources, strict determinism and matmul precision, seed_all, resolve_model_config, build_model, build_data, load_segment_indices, the seeded loader generator,
IdentityTrackingDataset, build_loader; then the worker_init_fn Lightning adds at fit (data_connector.py line 507, the bound copy).  It reads one epoch and writes, per batch, every leaf of the
whole input: its path, kind, dtype, shape and the SHA of its bytes.  This is a rebuild on the same path, not the input inside the training process.  An unknown type stops; nothing is skipped.

order (B2b): sample identity and order of two run directories, by compare_runs.compare_sample_order: the manifest bytes and every exposure row."""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def sha(data):
    return hashlib.sha256(data).hexdigest()


class UnknownLeaf(TypeError):
    pass


def leaves(value, path, out, torch, np):
    """Depth first, keys sorted.  A dict or list is a row of its own, so a missing key or a shorter list shows even where the leaves would agree."""
    if isinstance(value, dict):
        keys = list(value)
        if not all(isinstance(k, str) for k in keys):
            raise UnknownLeaf('%s: a key that is not a string: %r' % (path, [k for k in keys if not isinstance(k, str)][:3]))
        out.append([path, 'dict', None, [len(keys)], sha(json.dumps(sorted(keys)).encode('utf-8'))])
        for k in sorted(keys):
            leaves(value[k], path + '.' + k, out, torch, np)
    elif isinstance(value, (list, tuple)):
        out.append([path, type(value).__name__, None, [len(value)], None])
        for i, item in enumerate(value):
            leaves(item, '%s[%d]' % (path, i), out, torch, np)
    elif torch.is_tensor(value):
        data = value.detach().cpu().contiguous()
        try:
            raw = data.numpy().tobytes()
        except TypeError as exc:  # a dtype numpy cannot hold: stop, never skip
            raise UnknownLeaf('%s: tensor of %s: %r' % (path, data.dtype, exc))
        out.append([path, 'tensor', str(data.dtype), list(data.shape), sha(raw)])
    elif isinstance(value, np.ndarray):
        if value.dtype.kind == 'O':  # its bytes would be pointers: each element instead
            out.append([path, 'ndarray_object', str(value.dtype), list(value.shape), None])
            for i, item in enumerate(value.ravel().tolist()):
                leaves(item, '%s[%d]' % (path, i), out, torch, np)
        else:
            out.append([path, 'ndarray', str(value.dtype), list(value.shape), sha(np.ascontiguousarray(value).tobytes())])
    elif isinstance(value, np.generic):
        out.append([path, 'np_scalar', str(value.dtype), None, sha(value.tobytes())])
    elif value is None or isinstance(value, (bool, int, str)):
        out.append([path, type(value).__name__, None, None, sha(repr(value).encode('utf-8'))])
    elif isinstance(value, float):
        out.append([path, 'float', None, None, sha(value.hex().encode('ascii'))])
    elif isinstance(value, bytes):
        out.append([path, 'bytes', None, [len(value)], sha(value)])
    else:
        raise UnknownLeaf('%s: type %s.%s is not read' % (path, type(value).__module__, type(value).__qualname__))
    return out


def batch_rows(batch, torch, np):
    rows = leaves(batch, '$', [], torch, np)
    return rows, sha(json.dumps(rows, sort_keys=True).encode('utf-8'))


def build_input(config_path, config_sha):
    """The entry's own functions, in run_inner's order, up to the loader.  Returns (loader, facts)."""
    import entry_config
    import entry_determinism
    import entry_launcher
    import entry_samples
    import train_entry
    got = train_entry.sha256_file(config_path)
    if got != config_sha:
        raise ValueError('config SHA %s differs from %s' % (got, config_sha))
    with open(config_path, encoding='utf-8') as handle:
        doc = json.load(handle)
    values = entry_config.resolve(doc, 'segment')
    entry_config.check_flow(values, 'segment', 'segment')
    entry_launcher.check_code(HERE, values['entry_code_sha256'])
    pth = entry_launcher.check_pth(values['site_pth_bindings'])
    rt = train_entry.load_runtime(values)
    train_entry.check_bound_sources(values)
    entry_determinism.enable_strict_determinism(rt.torch)
    rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    events = []
    cfg = train_entry.resolve_model_config(rt, values)
    rt.build_model(cfg)  # run_inner builds the model before the data; kept so nothing between the seed and the data differs
    dataset, rows = train_entry.build_data(rt, values, cfg, events.append)
    manifest_sha = sha(entry_samples.manifest_bytes(rows))
    indices = train_entry.load_segment_indices(values)
    if max(indices) >= len(rows):
        raise ValueError('segment index beyond the dataset')
    generator = rt.torch.Generator()
    generator.manual_seed(values['seed'])
    tracking = entry_samples.IdentityTrackingDataset(dataset)
    loader = train_entry.build_loader(rt, values, tracking, indices, generator)
    from lightning_fabric.utilities.data import _auto_add_worker_init_fn  # what data_connector.py line 507 calls at fit, for global rank 0
    _auto_add_worker_init_fn(loader, 0)
    trace = [e for e in events if e.get('kind') == 'shuffle_trace']
    facts = {'workers': values['load_num_workers'], 'batch_size': loader.batch_size, 'samples': len(rows), 'indices': len(indices), 'manifest_sha256': manifest_sha, 'seeded': seeded, 'shuffle_trace': trace[0] if trace else None,
             'worker_init_fn': repr(loader.worker_init_fn), 'persistent_workers': loader.persistent_workers, 'pth': pth, 'pl_seed_workers': os.environ.get('PL_SEED_WORKERS')}
    return rt, loader, indices, facts


def digest(args):
    problems = []
    rt, loader, indices, facts = build_input(args.config, args.config_sha256)
    if args.expect_manifest and facts['manifest_sha256'] != args.expect_manifest:
        problems.append('the dataset manifest %s differs from the bound %s' % (facts['manifest_sha256'], args.expect_manifest))
    batches, cursor = [], 0
    for b, batch in enumerate(loader):
        rows, whole = batch_rows(batch, rt.torch, rt.np)
        got = batch.get('cl89_sample_indices') if isinstance(batch, dict) else None
        want = indices[cursor:cursor + len(got or [])]
        if not got or got != want:
            problems.append('batch %d: the indices %r are not the next of the list' % (b, (got or [])[:5]))
        cursor += len(got or [])
        batches.append({'batch_idx': b, 'indices': got, 'leaves': rows, 'digest': whole})
    if cursor != len(indices):
        problems.append('the epoch held %d samples, the list %d' % (cursor, len(indices)))
    return problems, dict(facts, batches=batches, scope='rebuilt by the entry functions in a separate CPU process: not the input inside the training process')


def order(args):
    import compare_runs
    differences = compare_runs.compare_sample_order(args.run_a, args.run_b)
    return ['%s: %s' % (d.get('path'), d.get('what')) for d in differences], {'differences': differences, 'run_a': args.run_a, 'run_b': args.run_b, 'compared': 'sample_manifest.jsonl bytes and every exposure row'}


def main(argv=None):
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='mode', required=True)
    d = sub.add_parser('digest')
    d.add_argument('--config', required=True)
    d.add_argument('--config-sha256', required=True)
    d.add_argument('--expect-manifest')
    o = sub.add_parser('order')
    o.add_argument('--run-a', required=True)
    o.add_argument('--run-b', required=True)
    args = parser.parse_args(argv)
    try:
        problems, facts = {'digest': digest, 'order': order}[args.mode](args)
    except Exception as exc:  # a step that fails is a failed check, with its reason
        problems, facts = ['%s not done: %s: %s' % (args.mode, type(exc).__name__, str(exc)[:1500])], None
    print(json.dumps({'mode': args.mode, 'problems': problems, 'facts': facts}, sort_keys=True, default=repr))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
