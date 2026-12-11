"""CL162B: one outer full-fold fit (heavy synthetic labels, system 20261006, G_direct, outer fold 0) with the frozen
candidate code_s2 imported unchanged.  Instrumentation is read-only:
  - training loss of every step: captured at the loop's own finiteness check (core.math.isfinite(lv)) through a
    module shim installed on cl162.core only while train() runs;
  - pre-clip global gradient L2 norm of every step: a global optimizer step pre-hook (grads after backward and after
    any clipping) plus, when clipping is on, the return value of torch.nn.utils.clip_grad_norm_ (the pre-clip norm).
Neither touches parameters, gradients or the random streams.

Usage: python -B cl162b_fit.py CODE_S2 FEATURES LABELS OUT CLIP(none|5.0) DEVICE THREADS [BUDGETS]
"""
import json
import math
import os
import sys
import time

CODE, FEAT, LABS, OUT, CLIP, DEVICE, THREADS = sys.argv[1:8]
BUDGETS = tuple(int(b) for b in (sys.argv[8] if len(sys.argv) > 8 else '1000,3000,10000').split(','))
sys.path.insert(0, CODE)

import numpy as np                                   # noqa: E402
from cl162 import core as C                          # noqa: E402
from cl162 import labels as LB                       # noqa: E402

SYS_INDEX, POLICY, OUTER = 0, 'G_direct', 0


class _Rec:
    on = False
    loss = []
    post_norm = []       # norm seen by the optimizer step pre-hook (after clipping, if any)
    pre_norm = []        # clip_grad_norm_ return value (pre-clip; clipping runs only)


class _MathShim:
    """Forwards everything to math; isfinite additionally records its argument while recording is on."""

    def __getattr__(self, name):
        return getattr(math, name)

    @staticmethod
    def isfinite(x):
        if _Rec.on:
            _Rec.loss.append(float(x))
        return math.isfinite(x)


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=False)
    cfg = C.Config(budgets=BUDGETS, clip=CLIP, device=DEVICE, threads=int(THREADS))
    torch = C.setup_torch(cfg)

    def total_norm(params):
        gs = [p.grad.detach() for p in params if p.grad is not None]
        return float(torch.linalg.vector_norm(torch.stack([torch.linalg.vector_norm(g, 2.0) for g in gs]), 2.0))

    def step_pre_hook(opt, args, kwargs):
        if _Rec.on:
            _Rec.post_norm.append(total_norm([p for g in opt.param_groups for p in g['params']]))

    orig_clip = torch.nn.utils.clip_grad_norm_

    def clip_wrapper(parameters, max_norm, *a, **k):
        tn = orig_clip(parameters, max_norm, *a, **k)
        if _Rec.on:
            _Rec.pre_norm.append(float(tn))
        return tn

    from torch.optim.optimizer import register_optimizer_step_pre_hook
    register_optimizer_step_pre_hook(step_pre_hook)
    torch.nn.utils.clip_grad_norm_ = clip_wrapper

    dev = C.Dev(FEAT)
    lab = LB.open_label_table(LABS, FEAT)
    t_load = time.time() - t0
    sysv = C.SYSTEMS[SYS_INDEX]
    train_days = set(range(len(dev.day_names))) - dev.fold_days(OUTER)
    seed = C.derived_seed(sysv, OUTER, 5)
    log = []
    stopped = None
    real_math = C.math
    C.math = _MathShim()
    _Rec.on = True
    t1 = time.time()
    try:
        std, snaps, net = C.train(dev, lab, SYS_INDEX, POLICY, train_days, seed, cfg, max(cfg.budgets), log)
    except C.FitStopped as e:
        stopped = str(e)
    finally:
        _Rec.on = False
        C.math = real_math
    t_fit = time.time() - t1
    if DEVICE.startswith('cuda'):
        torch.cuda.synchronize()

    loss = np.array(_Rec.loss, dtype=np.float64)
    post = np.array(_Rec.post_norm, dtype=np.float64)
    pre = np.array(_Rec.pre_norm, dtype=np.float64) if cfg.clip is not None else post
    np.save(os.path.join(OUT, 'loss_per_step.npy'), loss)
    np.save(os.path.join(OUT, 'gradnorm_preclip_per_step.npy'), pre)
    np.save(os.path.join(OUT, 'gradnorm_at_step_per_step.npy'), post)
    n = len(loss)
    summ = {
        'policy': POLICY, 'system': sysv, 'outer_fold': OUTER, 'seed': seed, 'clip': cfg.clip,
        'config': cfg.as_dict(), 'labels_header_kind': lab['header']['generator']['kind'],
        'labels_header_seed': lab['header']['generator']['seed'],
        'train_days': len(train_days), 'stopped': stopped,
        'steps_recorded_loss': n, 'steps_recorded_preclip_norm': int(len(pre)),
        'steps_recorded_hook_norm': int(len(post)),
        'loss_all_finite': bool(n > 0 and np.isfinite(loss).all()),
        'gradnorm_all_finite': bool(len(pre) > 0 and np.isfinite(pre).all()),
        'loss_every_100': {str(k): float(loss[k - 1]) for k in range(100, n + 1, 100)},
        'loss_mean_first_1000': math.fsum(loss[:1000].tolist()) / min(1000, n) if n else None,
        'loss_mean_last_1000': math.fsum(loss[-1000:].tolist()) / min(1000, n) if n else None,
        'gradnorm_preclip_max': float(np.max(pre)) if len(pre) else None,
        'gradnorm_preclip_median': float(np.median(pre)) if len(pre) else None,
        'gradnorm_preclip_steps_gt_5': int(np.sum(pre > 5.0)),
        'gradnorm_hook_max': float(np.max(post)) if len(post) else None,
        'fit_seconds': round(t_fit, 1), 'load_seconds': round(t_load, 1),
        'torch': torch.__version__, 'cuda': torch.version.cuda,
        'device_name': torch.cuda.get_device_name(0) if DEVICE.startswith('cuda') else 'cpu',
        'cuda_max_allocated_bytes': int(torch.cuda.max_memory_allocated()) if DEVICE.startswith('cuda') else None,
        'cublas_workspace_config': os.environ.get('CUBLAS_WORKSPACE_CONFIG'),
    }
    if stopped is None:
        rec = log[-1]
        summ['fit_record'] = rec
        summ['snapshot_files'] = {}
        for T in sorted(snaps):
            arrs = {k: v.numpy() for k, v in snaps[T].items()}
            summ['snapshot_files'][str(T)] = {
                'bin_sha256': C.save_arrays(os.path.join(OUT, 'snap_%05d' % T), arrs),
                'json_sha256': C.sha256_file(os.path.join(OUT, 'snap_%05d.json' % T)),
                'all_finite': bool(all(np.isfinite(a).all() for a in arrs.values()))}
        C.save_arrays(os.path.join(OUT, 'standardizer'),
                      {'mean': std.mean, 'sd': std.sd, 'mask': std.mask.astype(np.int8)})
        # fold-0 scoring with the largest snapshot
        Tmax = max(cfg.budgets)
        wins0 = np.sort(dev.widx[dev.days_mask(dev.fold_days(OUTER)) & dev.repl])
        rows0 = C.rows_of(dev, POLICY, wins0)
        p = C.predict(dev, cfg, POLICY, std, snaps[Tmax], net, rows0)
        sc, best, _ = C.window_scores(dev, POLICY, wins0, p)
        np.save(os.path.join(OUT, 'fold0_pred_mm.npy'), p)
        with open(os.path.join(OUT, 'fold0_top.csv'), 'w', encoding='utf-8', newline='') as f:
            f.write('window_id,widx,row,o,i,score_mm\n')
            for w, s, b in zip(wins0, sc, best):
                f.write('%s,%d,%d,%d,%d,%r\n' % (dev.window_id[dev.repl_eval[w]], w, b, dev.row_o[b],
                                                 dev.row_i[b], float(s)))
        # weighted MSE on fold 0 with the registered P5 sample weights (TrainTable on the fold-0 days)
        tt0 = C.TrainTable(dev, lab, SYS_INDEX, POLICY, dev.fold_days(OUTER))
        if not np.array_equal(tt0.rows, rows0):
            raise RuntimeError('fold-0 table rows differ from scoring rows')
        err = (p - tt0.y) ** 2
        mse = math.fsum((tt0.p * err).tolist())
        summ['fold0'] = {'windows': int(len(wins0)), 'rows': int(len(rows0)), 'T': Tmax,
                         'weighted_mse_mm2': mse, 'weighted_mse_train_units': mse / 1e4,
                         'weight_sum': math.fsum(tt0.p.tolist()),
                         'top_csv_sha256': C.sha256_file(os.path.join(OUT, 'fold0_top.csv'))}
    summ['total_seconds'] = round(time.time() - t0, 1)
    with open(os.path.join(OUT, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(summ, f, indent=1, sort_keys=True, allow_nan=True)
        f.write('\n')
    print(json.dumps({k: summ[k] for k in ('stopped', 'steps_recorded_loss', 'loss_all_finite', 'gradnorm_preclip_max',
                                           'gradnorm_preclip_steps_gt_5', 'fit_seconds')}))


if __name__ == '__main__':
    main()
