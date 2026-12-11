"""Tool 6: 7b-T throughput of the ledger engine and an ETA extrapolation [estimate].

Times, per batch size, the same per-window path the ledger runs (action construction + checks, host->device,
forward, device->host, shard serialisation in memory), with warm-up, CUDA synchronisation and peak memory.
Nothing is written except the report.  OOM rule (to be frozen before the formal run): batch sizes are tried in
ascending order; the first OOM stops the sweep and is recorded.
"""
import argparse
import io
import json
import sys
import time

import numpy as np

from . import cache_build as CB
from . import ledger as L
from .common import load_json


def _sync(adapter):
    t = adapter.torch
    if adapter.device.type == 'cuda':
        t.cuda.synchronize(adapter.device)


def measure(adapter, cache_dir, windows, batch_sizes, warmup_windows=2, label=''):
    _, rows = CB.cache_index(cache_dir)
    loaded = []
    for wid in windows:
        meta, arrays = CB.load_window(cache_dir, rows[wid])
        if meta['status'] == 'cached':
            loaded.append((meta, arrays))
    torch = adapter.torch
    results = []
    for bs in batch_sizes:
        try:
            if adapter.device.type == 'cuda':
                torch.cuda.reset_peak_memory_stats(adapter.device)
            for meta, arrays in loaded[:warmup_windows]:
                L.run_window(adapter, meta, arrays, bs)
            _sync(adapter)
            n = 0
            t_total = t_ser = 0.0
            for meta, arrays in loaded:
                t0 = time.perf_counter()
                out, side = L.run_window(adapter, meta, arrays, bs)
                _sync(adapter)
                t1 = time.perf_counter()
                buf = io.BytesIO()
                np.savez(buf, **out)
                t2 = time.perf_counter()
                n += side['n_actions']
                t_total += t2 - t0
                t_ser += t2 - t1
            peak = int(torch.cuda.max_memory_allocated(adapter.device)) if adapter.device.type == 'cuda' else None
            results.append({'batch_size': bs, 'forwards': n, 'seconds': t_total, 'serialise_seconds': t_ser,
                            'forwards_per_s': n / t_total if t_total else None, 'peak_mem_bytes': peak, 'oom': False})
        except Exception as exc:  # OOM rule
            if 'out of memory' in str(exc).lower():
                results.append({'batch_size': bs, 'oom': True, 'error': str(exc)[:300]})
                break
            raise
    return {'label': label, 'windows': len(loaded), 'results': results, 'model': adapter.identity}


def extrapolate(lw_summary, forwards_per_s, confirmation_recordings=243):
    """dev: known forward total / rate.  confirmation: mean forwards per dev recording x 243 [estimate]."""
    dev_f = lw_summary['sum_forwards_engine_1_nocc_KL']
    conf_f = lw_summary['mean_forwards_per_recording'] * confirmation_recordings
    return {'dev_forwards': dev_f, 'dev_hours': dev_f / forwards_per_s / 3600.0,
            'confirmation_forwards_estimate': conf_f, 'confirmation_hours_estimate': conf_f / forwards_per_s / 3600.0,
            'note': '[estimate] confirmation counts are unknown before 7b; scaled from dev per-recording mean'}


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 6: 7b-T throughput')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--lw-summary', help='LW_SUMMARY.json for the ETA extrapolation')
    ap.add_argument('--batch-sizes', default='64,128,256,512')
    ap.add_argument('--label', required=True, help='e.g. "shared host with seeds 2/3; not the formal 7b-T measurement"')
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--bound-json', required=True)
    ap.add_argument('--checkpoint', required=True)
    ap.add_argument('--checkpoint-sha256', required=True)
    ap.add_argument('--device', required=True)
    ap.add_argument('--matmul-precision', required=True, choices=('highest', 'high', 'medium'))
    ap.add_argument('--windows', required=True)
    a = ap.parse_args(argv)
    from .model_adapter import load_checkpoint_model
    adapter = load_checkpoint_model(a.unitraj_root, load_json(a.bound_json), a.checkpoint,
                                    a.checkpoint_sha256, a.device, a.matmul_precision)
    windows = [l.strip() for l in open(a.windows, encoding='utf-8') if l.strip()]
    rep = measure(adapter, a.cache, windows, [int(x) for x in a.batch_sizes.split(',')], label=a.label)
    ok = [r for r in rep['results'] if not r.get('oom')]
    if a.lw_summary and ok:
        best = max(ok, key=lambda r: r['forwards_per_s'])
        rep['eta'] = extrapolate(load_json(a.lw_summary), best['forwards_per_s'])
    json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps(rep['results']))


if __name__ == '__main__':
    sys.exit(main())
