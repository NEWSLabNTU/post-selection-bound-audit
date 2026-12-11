"""CL307 port launcher (runs in the confined port view): the frozen CL298 v3 C driver under the out-of-tree observer.

  python -B -s cl307_portrun.py CONFIG.json
CONFIG: port_dir, config (frozen config_c.json), mode ('timing' | 'run' | 'fault1'..'fault4'), out (new root), fd {obs, gate,
wrk}, sample_k, fault (target dev index, second donor, outer fold, clean RUN_1 directory for fault4).
The clean modes install no mutation.  A fault mode applies exactly one private mutation at one consumer.
"""
import hashlib
import json
import os
import sys
import time
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def closure(roots):
    out = {}
    for name, m in sorted(sys.modules.items()):
        f = getattr(m, '__file__', None)
        if not f or not f.endswith('.py'):
            continue
        rf = os.path.realpath(f)
        if any(rf.startswith(os.path.realpath(r) + os.sep) for r in roots):
            out[name] = {'file': rf, 'sha256': sha(rf)}
    return out


def build_mutation(mode, fault, np):
    """The single private mutation of a fault replay (None for the clean modes)."""
    mutation = None
    if mode == 'fault1':
        target = fault['target_id']

        def mutation(event, L):
            if event != 'final_table':
                return
            dev = L['dev']
            i = list(dev.window_id).index(target)
            keep = np.ones(dev.n, dtype=bool)
            keep[i] = False
            new = SimpleNamespace(**vars(dev))
            n = int(keep.sum())
            new.window_id = [w for j, w in enumerate(dev.window_id) if keep[j]]
            for k in ('fold', 'v0', 'L', 'repl', 'superset_index'):
                setattr(new, k, getattr(dev, k)[keep])
            new.n = n
            new.day = np.arange(n)
            new.rec = np.arange(n)
            new.day_names = list(new.window_id)
            new.rec_names = list(new.window_id)
            new.day_city = dict.fromkeys(new.day, 'WOMD')
            L['ctx'] = L['ctx'][keep[dev.repl]]
            L['dev'] = new
            L['pos'] = L['pos'][keep]
            L['common'] = L['common'][keep]
    elif mode == 'fault2':
        tk, second = int(fault['target_k']), int(fault['second_k'])

        def mutation(event, L):
            if event != 'score_ext_call':
                return
            d = np.array(L['donor'], copy=True)
            d[tk] = second
            L['donor'] = d
    elif mode == 'fault3':
        a_star = int(fault['outer_fold'])

        def mutation(event, L):
            if event != 'score_ext_call':
                return
            orig = L['keep_of']
            repl = np.asarray(L['dev'].repl, dtype=bool)

            def keep_of(a):
                k = orig(a)
                if a == a_star:
                    fr = sys._getframe(1)
                    if fr.f_code.co_name == 'score_ext' and fr.f_locals.get('full_nm') == 'N6|F0':
                        return k & repl
                return k
            L['keep_of'] = keep_of
    elif mode == 'fault4':
        def mutation(event, L):
            if event != 'same':
                return
            res = L['results']
            s6, s7 = sorted(res)
            L['same'] = {k: np.mean([res[s6]['arrays'][k], np.roll(res[s7]['arrays'][k], 1)], axis=0) for k in L['same']}
    return mutation


def main(argv):
    with open(argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    import cl307_env as ENV
    import cl307_hooks as H
    man = ENV.manifest('port')
    hard = ENV.harden()
    port = cfg['port_dir']
    sys.path.insert(0, port)
    import numpy as np
    import cl298_c as D
    import cl298_core as X8
    import adapters as AD
    import stand_in as SI
    mode = cfg['mode']
    fd = cfg['fd']
    fault = cfg.get('fault') or {}
    mutation = build_mutation(mode, fault, np)
    obs = H.Observer(fd['obs'], fd.get('gate'), fd.get('wrk'), cfg.get('sample_k', []), mode='fault' if mode.startswith('fault') else 'clean',
                     mutation=mutation, full_all=mode.startswith('fault'))
    obs.out.send('manifest', dict(man, hardening=hard, mode=mode))
    H.install(obs, D, X8, AD, SI)
    t0 = time.time()
    rc = None
    try:
        if mode == 'run' or mode == 'fault1':
            rc = D.main(['run', '--config', cfg['config'], '--out', cfg['out']])
        elif mode in ('timing', 'fault2', 'fault3'):
            rc = D.main(['timing', '--config', cfg['config'], '--out', cfg['out'], '--seed', str(cfg['seed']),
                         '--outer-fold', str(cfg['outer_fold'])])
        elif mode == 'fault4':
            rc = summarize_replay(D, SI, np, cfg)
    finally:
        import sys as _s
        _s.settrace(None)
        roots = [port, cfg.get('cl131_parent', '/'), cfg.get('cl162_parent', '/')]
        obs.out.send('import_closure', {'modules': closure(roots), 'rc': rc, 'seconds': round(time.time() - t0, 1),
                                        'observer_errors': obs.errors})
    return 0 if rc in (0, None) else int(rc)


def summarize_replay(D, SI, np, cfg):
    """Fault 4 consumer: the native summarize on the clean RUN_1 per-window scalars (read back from its CSVs)."""
    import csv
    run1 = cfg['fault']['run1_dir']
    results, ids = {}, None
    for s in (20261006, 20261007):
        with open(os.path.join(run1, 'STAND-IN_PER_WINDOW_s%d.csv' % s), newline='', encoding='utf-8') as f:
            rows = list(csv.reader(f))
        head = [h.split('|', 1)[1] for h in rows[0]]
        body = rows[1:]
        ids_s = [r[0] for r in body]
        ids = ids or ids_s
        if ids_s != ids:
            raise ValueError('CL307 fault4: seed tables are not aligned')
        arrays = {}
        for j, h in enumerate(head[3:], start=3):
            col = [r[j] for r in body]
            arrays[h] = np.array([int(x) for x in col], dtype=np.int64) if (h.endswith('_act') or h == 'S(F0)_replacement_row') \
                else np.array([float(x) for x in col], dtype=np.float64)
        results[s] = {'arrays': arrays}
    dev = SimpleNamespace(n=len(ids), window_id=ids)
    D.summarize(SI, dev, results)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv))
    except SystemExit:
        raise
    except Exception as e:
        tb = e.__traceback__
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        sys.stderr.write('CL307-PORTRUN-FAIL %s at %s:%s\n' % (type(e).__name__, os.path.basename(tb.tb_frame.f_code.co_filename) if tb else '?',
                                                               tb.tb_lineno if tb else '?'))
        sys.exit(4)
