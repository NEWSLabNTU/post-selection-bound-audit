"""Label-free stage on the real ledgers (dispatch CL1020-29 section 2 item 3, supplement CL1020-33).  Opens no label.

One process per seed; every forward goes through the sandboxed child the label process uses.
  check   ALL actions of every cached scene, built as one-action combinations and forwarded in the ledger's own layout
          (one request per scene in ledger order, the child cuts it into batches of 128), against the stored ledger
          output: six modes, 30 frames, x/y, max |diff| <= tol_m and the same Top-1 (design page section 4).
  random  k = 2, 3, 5 random deletions (scenes with L >= 1), PCG64(SeedSequence([20261211, 1005, seed number 1..3,
          superset index])) as in the dev-set run, as one small request; Top-1 outputs are stored for the label process.
  miswire (must fail) the check on every STRIDE-th scene with a deliberate wiring error: another slot, another
          candidate or another scene is sent than the one compared.
usage: wmo_free.py --config CFG --config-sha SHA --out DIR --seed S [--miswire slot|candidate|scene --stride N]
       wmo_free.py --config CFG --config-sha SHA --out DIR --merge
"""
import argparse
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wmo_common as U  # noqa: E402
from wmo_pool import ForwardPool  # noqa: E402


def all_keys(arrays, kind):
    """One-action combinations of all ledger actions, in ledger order."""
    import cl1005_core as M
    o, i = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)
    return [M.combo_key() if t == 0 else (M.combo_key((a,), ()) if t == 1 else M.combo_key((), ((a, b),))) for t, a, b in zip(kind, o, i)]


def compare(traj, probs, arrays):
    L_t, L_p = np.asarray(arrays['traj']), np.asarray(arrays['probs'])
    if traj.shape != L_t.shape or probs.shape != L_p.shape:
        raise RuntimeError('shape of the stored outputs')
    return {'xy': float(np.max(np.abs(traj.astype(np.float64) - L_t.astype(np.float64)))),
            'prob': float(np.max(np.abs(probs.astype(np.float64) - L_p.astype(np.float64)))),
            'top1_changes': int((np.argmax(probs, axis=1) != np.asarray(arrays['top1']).astype(int)).sum()),
            'bitwise': bool(np.array_equal(traj, L_t) and np.array_equal(probs, L_p))}


def miswired(kind_, keys, meta):
    """The same number of keys, each naming a wrong slot or candidate (legal, so nothing but the outputs can tell)."""
    n_occ, L = int(meta['n_occ']), int(meta['L_w'])
    f = lambda o: o % n_occ + 1  # noqa: E731
    if kind_ == 'slot':
        return [(tuple(f(o) for o in d), tuple((f(o), i) for o, i in s)) for d, s in keys]
    return [(d, tuple((o, (i + 1) % L) for o, i in s)) for d, s in keys]


def one_seed(a, cfg, log):
    import cl240_core as C
    import cl1005_core as M
    s, si = a.seed, U.SEEDS.index(a.seed)
    tag = '%d%s' % (s, '_miswire_%s' % a.miswire if a.miswire else '')
    work = os.path.join(a.out, 'work_' + tag)
    os.makedirs(a.out, exist_ok=True)
    os.mkdir(work)
    events = []

    def on_event(name, **k):
        events.append(dict(k, event=name, time=U.now()))
        log('child %s %s' % (name, json.dumps(k)))
    I = U.Inputs(cfg, log)
    # GPU only: the ledger was made on this GPU, and 2.5 million forwards on the CPU would take most of a day
    pool = ForwardPool(U.child_configs(cfg, work, 'free')[:1], os.path.join(work, 'child.err'), backoff=60.0, on_event=on_event)
    ids, tol = I.cache.ids, float(cfg['tol_m'])
    n = len(ids)
    scenes = range(n)
    if a.miswire:
        scenes = [p for p in range(0, n, a.stride) if int(I.metas[ids[p]]['n_occ']) >= 2 and
                  (a.miswire != 'candidate' or int(I.metas[ids[p]]['L_w']) >= 2)]
    shape_of = {p: (int(I.metas[ids[p]]['n_occ']), int(I.metas[ids[p]]['L_w'])) for p in range(n)}

    def other(p):
        return next((q % n for q in range(p + 1, p + n) if shape_of[q % n] == shape_of[p]), None)
    t_ = {'scenes': 0, 'actions': 0, 'max_abs_xy_m': 0.0, 'max_abs_prob': 0.0, 'top1_changes': 0, 'scenes_over_tol': 0,
          'scenes_bitwise': 0, 'by_type': {'S0': 0, 'D': 0, 'R': 0}, 'random_combinations': 0}
    x = {'pos': [], 'k': [], 'slots': [], 'xy': [], 'mode': []}

    def jobs():
        for p in scenes:
            arrays, kind = I.actions(s, ids[p])
            keys, send = all_keys(arrays, kind), p
            if a.miswire == 'scene':
                send = other(p)
                if send is None:
                    continue
            elif a.miswire:
                keys = miswired(a.miswire, keys, I.metas[ids[p]])
            yield ('check', p), send, {s: keys}
            meta = I.metas[ids[p]]
            if not a.miswire and int(meta['L_w']) >= 1:
                dr = M.random_deletions(si + 1, int(meta['superset_index']), int(meta['n_occ']))
                rd = [(k, [int(o) for o in dr[k]]) for k in M.KS]
                yield ('random', p, rd), p, {s: [M.combo_key(os_, ()) for _, os_ in rd]}

    def deliver(tag_, _pos, res):
        p = tag_[1]
        traj, probs = res[str(s)]
        if tag_[0] == 'random':
            Y, md = C.top1_xy(traj, probs)
            for j, (k, os_) in enumerate(tag_[2]):
                x['pos'].append(p); x['k'].append(k); x['slots'].append(os_ + [0] * (5 - k)); x['xy'].append(Y[j]); x['mode'].append(int(md[j]))
            t_['random_combinations'] += len(tag_[2])
            return
        arrays, kind = I.actions(s, ids[p])
        c = compare(traj, probs, arrays)
        t_['max_abs_xy_m'], t_['max_abs_prob'] = max(t_['max_abs_xy_m'], c['xy']), max(t_['max_abs_prob'], c['prob'])
        t_['top1_changes'] += c['top1_changes']; t_['scenes_bitwise'] += int(c['bitwise'])
        t_['scenes_over_tol'] += int(c['xy'] > tol or c['top1_changes'] > 0)
        t_['scenes'] += 1; t_['actions'] += len(kind)
        for j, nm in enumerate(('S0', 'D', 'R')):
            t_['by_type'][nm] += int((kind == j).sum())
        if t_['scenes'] % 500 == 0:
            log('%d / %d scenes, %d forwards, %.0f s, over %d' % (t_['scenes'], n, pool.items, time.time() - t0, t_['scenes_over_tol']))
    pool.ensure()
    t0 = time.time()
    try:
        pool.run(jobs(), deliver)
    finally:
        pool.close()
    wall = time.time() - t0
    out = dict(t_, seed=s, tolerance={'max_abs_xy_m': tol, 'top1': 'identical'}, layout='all actions of a scene in ledger order, batches of 128',
               forwards=pool.items, wall_seconds=round(wall, 1), forwards_per_second=pool.items / wall, child=pool.identities[str(s)],
               child_events=events, child_failures=pool.failures, child_command_used=pool.at, finished=U.now(), label_access='none',
               config_sha256=a.config_sha)
    if a.miswire:
        out.update(miswire=a.miswire, stride=a.stride, check_stops=t_['scenes_over_tol'] > 0)
        U.put_json(os.path.join(a.out, 'MUSTFAIL_%s.json' % tag), out)
        log('miswire %s: %d of %d scenes over the tolerance' % (a.miswire, t_['scenes_over_tol'], t_['scenes']))
        return 0 if out['check_stops'] else 4
    b = io.BytesIO()
    np.savez(b, pos=np.array(x['pos'], np.int32), k=np.array(x['k'], np.int8), slots=np.array(x['slots'], np.int8), xy=np.stack(x['xy']), mode=np.array(x['mode'], np.int8))
    p = os.path.join(a.out, 'RANDDEL_%d.npz' % s)
    U.put(p, b.getvalue())
    out['randdel_sha256'] = U.sha_file(p)
    out['pass'] = bool(t_['scenes'] == n and t_['scenes_over_tol'] == 0)
    U.put_json(os.path.join(a.out, 'FREE_%d.json' % s), out)
    log('done seed=%d pass=%s' % (s, out['pass']))
    return 0 if out['pass'] else 4


def merge(a):
    d = {}
    for s in U.SEEDS:
        with open(os.path.join(a.out, 'FREE_%d.json' % s), encoding='utf-8') as f:
            d[str(s)] = json.load(f)
    if any(x['config_sha256'] != a.config_sha or x['seed'] != int(s) for s, x in d.items()):
        raise U.Refused('label-free parts of another config')
    ok = all(x['pass'] is True for x in d.values())
    U.put_json(os.path.join(a.out, 'FREE.json'), {'pass': ok, 'seeds': d, 'label_access': 'none', 'finished': U.now()})
    print(U.now(), 'merged pass=%s' % ok, flush=True)
    return 0 if ok else 4


def main(argv=None):
    ap = argparse.ArgumentParser()
    for q in ('--config', '--config-sha', '--out'):
        ap.add_argument(q, required=True)
    ap.add_argument('--seed', type=int, choices=U.SEEDS)
    ap.add_argument('--merge', action='store_true')
    ap.add_argument('--miswire', choices=('slot', 'candidate', 'scene'))
    ap.add_argument('--stride', type=int, default=100)
    a = ap.parse_args(argv)
    os.umask(0o077)
    cfg = U.load_config(a.config, a.config_sha)
    U.check_code(cfg)
    if a.merge == (a.seed is not None):
        raise SystemExit('either --seed or --merge')
    return merge(a) if a.merge else one_seed(a, cfg, lambda m: print(U.now(), m, flush=True))


if __name__ == '__main__':
    sys.exit(main())
