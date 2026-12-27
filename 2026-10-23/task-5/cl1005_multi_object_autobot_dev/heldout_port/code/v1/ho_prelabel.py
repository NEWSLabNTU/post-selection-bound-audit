"""Pre-label program of the held-out multi-object analysis (dispatch CL1183 steps 2 and 3).  Opens no label.

Per system, on the real ledgers and the real models:
  Q-3  the registered apply code (actions.apply_system) recomputed: every compared output bit-identical to the sealed package;
  Q-2  the k = 1 arm through the multi-object code: acted windows, action and output bit-identical to the sealed S(F0);
  Q-1  500 drawn windows forwarded again in the ledger's batch layout: all six modes and probabilities bit-identical;
  S_2, S_3, S_5: greedy additive selection with the prior of S(F0), one real forward per combination, outputs stored;
  k = 2, 3, 5 random deletions: one real forward each, Top-1 outputs stored.
Then everything is sealed by MANIFEST.json.  r-hat stays in memory.  The must-fail cases of Q-1 to Q-3 run in the same
process on the same inputs and have to be noticed by the same comparisons.
usage: python -I -B ho_prelabel.py CONFIG CONFIG_SHA256 OUT        exit: 0 sealed; 4 a comparison differs; 3 refused or failed
"""
import io
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import ho_common as U  # noqa: E402

POLICY = (('S0', ('S0',)), ('C-med', ('C_med',)), ('N6 output', ('N6', 'output')), ('N6 acted', ('N6', 'acted')), ('N6 score', ('N6', 'score')),
          ('S output', ('S', 'output')), ('S acted', ('S', 'acted')), ('S action', ('S', 'ungated_row')), ('S score', ('S', 'score')),
          ('M1 output', ('M1', 'output')), ('M2 output', ('M2', 'output')))


def same(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def at(d, path):
    for p in path:
        d = d[p]
    return d


def policy_diff(got, sealed):
    return {nm: same(at(got, p), at(sealed, p)) for nm, p in POLICY}


def k1_diff(W, dec, Yof, sealed):
    """The k = 1 arm of `dec` against the sealed S(F0): acted windows, action row, output trajectory, every window."""
    n = dec.n
    out, acted, row = dec.baseline.copy(), np.zeros(n, bool), np.full(n, -1, np.int64)
    for (k, e), rows in dec.rows.items():
        if k == 1:
            acted[e], row[e] = True, rows[0]
            out[e] = W.shifted(dec.baseline[e], dec.native[e], Yof[e][rows[0]])
    S = sealed['S']
    return {'windows': n, 'acted_windows_differ': int((acted != S['acted']).sum()), 'action_differs': int((row != np.where(S['acted'], S['ungated_row'], -1)).sum()),
            'output_differs': int(sum(out[e].tobytes() != S['output'][e].tobytes() for e in range(n))), 'acted': int(acted.sum())}


def zero(d):
    return d['acted_windows_differ'] == 0 and d['action_differs'] == 0 and d['output_differs'] == 0


def quant(v):
    v = np.asarray(v, float)
    return {'n': len(v)} if not len(v) else {'n': len(v), 'mean': float(v.mean()), 'median': float(np.median(v)), 'p90': float(np.percentile(v, 90)),
                                              'p99': float(np.percentile(v, 99)), 'max': float(v.max())}


def dist(a, b):
    """Mean distance over the 30 frames, mm, per window."""
    return 1000.0 * np.linalg.norm(a - b, axis=-1).mean(axis=-1)


def main(argv):
    cfg_path, cfg_sha, out = argv[1], argv[2], argv[3]
    os.umask(0o077)

    def log(*a):
        print(U.now(), *a, flush=True)
    cfg = U.load_config(cfg_path, cfg_sha)
    m = U.load_modules(cfg, label_side=False)
    from actions import Batch
    from ho_pool import ForwardPool
    C, M, W = m.C, m.M, m.W
    pop, sealed = U.population(cfg, m)
    U.need(U.keys_sha(pop.keys) == cfg['child']['keys_sha256'], 'window order of the child')
    os.mkdir(out)
    work = os.path.join(out, 'work')
    os.mkdir(work)
    with open(U.bound(cfg['apply_config']), encoding='utf-8') as f:
        apply_cfg = json.load(f)
    with open(U.bound([apply_cfg['window_attributes']['path'], apply_cfg['window_attributes']['sha256']]), 'rb') as f:
        attrs = f.read()
    m.PC.setup_torch(m.PC.Config(device='cpu', threads=4))
    events = []

    def on_event(name, **k):
        events.append(dict(k, event=name, time=U.now()))
        log('child', name, json.dumps(k))
    # GPU only: the ledgers were made on this card; nothing is lost by stopping here
    pool = ForwardPool(U.child_configs(cfg, work, 'prelabel')[:1], os.path.join(work, 'child.err'), backoff=60.0, on_event=on_event)
    n = pop.n
    files, summary, ok = {}, {}, True
    t0 = time.time()
    try:
        pool.ensure()
        for si, s in enumerate(U.SYSTEMS):
            entry = apply_cfg['systems'][str(s)]
            spec = entry['heldout_inputs']
            model = m.LH.HeldoutInputs(m.PC, m.FV, m.LED, m.CB, m.SEM, m.C, m.Q, m.COM, spec, attrs, set(cfg['allowed_splits']))
            log(s, 'inputs loaded, actions kept', model.n_actions_kept, 'seconds', round(time.time() - t0))
            U.need(list(model.dev.window_id) == pop.keys and np.array_equal(model.dev.L, pop.L) and same(np.asarray(model.dev.v0, float), pop.v0), 'loader order, L or speed')
            U.need([(r['recording_id'], r['vehicle_day'], r['city']) for r in model.rows] == list(zip(pop.recording, pop.vday, pop.city)), 'loader grouping')
            with open(entry['handoff']['path'], 'rb') as f:
                arrays, identity, _ = m.HO.load(f.read(), entry['handoff']['sha256'])
            U.need(identity['system'] == s and identity['f0_columns'] == model.f0_names and entry['handoff']['sha256'] == sealed[s]['bindings']['fit_handoff'], 'handoff identity')
            U.need(all(model.lrows[k]['sha256'] == sealed[s]['action_identity'][k]['sha256'] for k in pop.keys), 'ledger shards of the sealed package')
            batch = Batch(tuple(pop.keys), tuple(pop.recording), tuple(pop.vday), tuple(pop.city), tuple(pop.vehicle), tuple(pop.date), model.dev.v0, model.dev.L)

            def shard(e):
                return m.LED.load_shard(spec['ledger_dir'], model.lrows[pop.keys[e]])[0]

            def ledger(e):
                z = shard(e)
                return z['a_type'], z['traj'][:, :, :30, :2], z['probs']
            # ---------------------------------------------------------------- Q-3
            got, _ = m.ACT.apply_system(batch, arrays, model.F0, model.Y0, ledger, m.K9, m.PC)
            acts = sealed[s]['actions']
            other = U.SYSTEMS[(si + 1) % 3]
            q3, q3_fail = policy_diff(got, acts), policy_diff(got, sealed[other]['actions'])
            del got
            log(s, 'Q-3', json.dumps(q3), 'against', other, json.dumps(q3_fail))
            # ---------------------------------------------------------------- selection and Q-2
            corr, _, _, _ = m.ACT.cmed(arrays, batch.speed)
            s_rhat = m.ACT.ridge(arrays, 's', model.F0)
            r_idx = [int(e) for e in np.flatnonzero(pop.repl)]

            def decide(flip=None):
                d = W.Decision(model.Y0, model.Y0 - corr, s_rhat, arrays['s.lam'][0], arrays['s.tau'][0], r_idx, flip)
                for e in r_idx:
                    sw = model.KIND[e] == C.A_REP
                    d.select(e, model.YALL[e], sw, np.flatnonzero(sw), int(pop.L[e]))
                return d
            dec = decide()
            q2 = k1_diff(W, dec, model.YALL, acts)
            q2_fail = {f: k1_diff(W, decide(f), model.YALL, acts) for f in W.FLIPS[1:]}
            del s_rhat
            log(s, 'Q-2', json.dumps(q2), 'flips', json.dumps({f: v['output_differs'] for f, v in q2_fail.items()}))
            # ---------------------------------------------------------------- forwards
            picks = [int(e) for e in W.pick_windows(si, n)]
            shape = {}
            for e in range(n):
                shape.setdefault((int(pop.L[e]), int(model.lrows[pop.keys[e]]['n_actions'])), []).append(e)

            def twin(e):
                g = shape[(int(pop.L[e]), int(model.lrows[pop.keys[e]]['n_actions']))]
                return g[(g.index(e) + 1) % len(g)]
            nw = int(cfg['miswire_windows'])
            two = [e for e in picks if pop.L[e] >= 2][:nw]
            wrong = {'slot': two, 'candidate': two, 'window': [e for e in picks if pop.L[e] >= 1 and twin(e) != e][:nw]}
            q1 = {'windows': 0, 'actions': 0, 'windows_bitwise': 0, 'max_abs_traj_m': 0.0, 'max_abs_prob': 0.0, 'top1_changes': 0}
            q1_fail = {h: {'windows': 0, 'windows_differ': 0} for h in wrong}
            Yreal, rnd = {}, {}

            def jobs():
                for e in picks:
                    yield ('q1', e), e, {s: W.all_keys(shard(e))}
                for how, es in wrong.items():
                    for e in es:
                        keys = W.all_keys(shard(e))
                        yield ('bad', e, how), (twin(e) if how == 'window' else e), {s: keys if how == 'window' else W.miswired(how, keys, C.K, int(pop.L[e]))}
                for e in r_idx:
                    need = dec.need(e)
                    if need:
                        yield ('s', e, need), e, {s: need}
                    dr = W.random_deletions(si, e, C.K)
                    yield ('r', e, dr), e, {s: [M.combo_key(dr[k], ()) for k in W.KS]}

            def deliver(tag, _pos, res):
                traj, probs = res[str(s)]
                e = tag[1]
                if tag[0] in ('q1', 'bad'):
                    c = W.compare(traj, probs, shard(e))
                    if tag[0] == 'bad':
                        q1_fail[tag[2]]['windows'] += 1
                        q1_fail[tag[2]]['windows_differ'] += int(not c['bitwise'])
                        return
                    q1['windows'] += 1
                    q1['actions'] += len(traj)
                    q1['windows_bitwise'] += int(c['bitwise'])
                    q1['top1_changes'] += c['top1_changes']
                    q1['max_abs_traj_m'] = max(q1['max_abs_traj_m'], c['max_abs_traj'])
                    q1['max_abs_prob'] = max(q1['max_abs_prob'], c['max_abs_prob'])
                    return
                Y = C.top1_xy(traj, probs)[0]
                if tag[0] == 's':
                    Yreal.update({(e, key): Y[j] for j, key in enumerate(tag[2])})
                else:
                    rnd[e] = (tag[2], Y)
            i0, t1 = pool.items, time.time()
            pool.run(jobs(), deliver)
            fw = {'forwards': pool.items - i0, 'seconds': round(time.time() - t1, 1)}
            log(s, 'Q-1', json.dumps(q1), 'wrong wiring', json.dumps(q1_fail), json.dumps(fw))
            # ---------------------------------------------------------------- outputs
            z = {'picks': np.full((n, M.K_MAX), -1, np.int64), 'predicted_gain_mm': np.full((n, M.K_MAX), np.nan)}
            for e, (p, g) in dec.sel.items():
                z['picks'][e], z['predicted_gain_mm'][e] = p, g
            desc = {}
            S_out = acts['S']['output']
            for k in W.KALL:
                o, act = dec.baseline.copy(), np.zeros(n, bool)
                real, add = np.full((n, 30, 2), np.nan), np.full((n, 30, 2), np.nan)
                for e in r_idx:
                    if (k, e) not in dec.rows:
                        continue
                    rows = dec.rows[(k, e)]
                    Y = model.YALL[e]
                    real[e] = Y[rows[0]] if len(rows) == 1 else Yreal[(e, dec.keys[(k, e)])]
                    add[e], act[e] = M.additive(Y, 0, rows), True
                    o[e] = W.shifted(dec.baseline[e], dec.native[e], real[e])
                z['output_%d' % k], z['acted_%d' % k], z['action_top1_%d' % k], z['additive_top1_%d' % k] = o, act, real, add
                if k == 1:
                    continue
                used = np.array([len(dec.rows.get((k, e), ())) for e in r_idx])
                q = np.array(r_idx)[used >= 2]
                differs = np.array([o[e].tobytes() != S_out[e].tobytes() for e in range(n)])
                desc[str(k)] = {'acted_windows': int(act.sum()), 'swaps_used': {str(j): int((used == j).sum()) for j in range(1, k + 1)},
                                'windows_output_differs_from_S': int(differs.sum()), 'output_distance_to_S_where_different_mm': quant(dist(o[differs], S_out[differs])),
                                'two_or_more_swaps': {'windows': len(q), 'real_displacement_mm': quant(dist(real[q], dec.native[q])),
                                                      'additive_displacement_mm': quant(dist(add[q], dec.native[q])), 'real_minus_additive_path_mm': quant(dist(real[q], add[q]))}}
            for j, k in enumerate(W.KS):
                z['random_slots_%d' % k], z['random_top1_%d' % k] = np.zeros((n, k), np.int64), np.full((n, 30, 2), np.nan)
                for e, (dr, Y) in rnd.items():
                    z['random_slots_%d' % k][e], z['random_top1_%d' % k][e] = dr[k], Y[j]
            b = io.BytesIO()
            np.savez(b, **z)
            name = 'prelabel_%d.npz' % s
            U.put(os.path.join(out, name), b.getvalue())
            files[name] = U.sha_bytes(b.getvalue())
            good = {'Q-1': q1['windows'] == q1['windows_bitwise'] == len(picks) == W.N_PICK, 'Q-2': zero(q2), 'Q-3': all(q3.values()),
                    'Q-1 must fail': all(v['windows'] == v['windows_differ'] > 0 for v in q1_fail.values()), 'Q-2 must fail': all(not zero(v) for v in q2_fail.values()),
                    'Q-3 must fail': not q3_fail['N6 output'] and not q3_fail['C-med']}
            ok = ok and all(good.values())
            summary[str(s)] = {'Q-1': q1, 'Q-1_must_fail': q1_fail, 'Q-2': q2, 'Q-2_must_fail': q2_fail, 'Q-3': q3, 'Q-3_must_fail_against': other, 'Q-3_must_fail': q3_fail,
                               'pass': good, 'S_k': desc, 'replaceable_windows': len(r_idx), 'forward': fw}
            log(s, 'pass', json.dumps(good))
            del model, dec, Yreal, rnd, z
    finally:
        pool.close()
    U.put_json(os.path.join(out, 'SUMMARY.json'), {'systems': summary, 'child': pool.identities, 'child_events': events, 'child_failures': pool.failures,
                                                  'wall_seconds': round(time.time() - t0), 'label_access': 'none', 'finished': U.now(), 'all_checks_pass': ok})
    files['SUMMARY.json'] = U.sha_file(os.path.join(out, 'SUMMARY.json'))
    U.put_json(os.path.join(out, 'MANIFEST.json'), {
        'schema': 'cl1183-prelabel-v1', 'files': files, 'config_sha256': cfg_sha, 'code': cfg['code'], 'keys_sha256': U.keys_sha(pop.keys), 'windows': n,
        'a1_seal_manifest_sha256': cfg['a1']['seal_manifest_sha256'], 'v0L_manifest_sha256': cfg['v0L']['manifest_sha256'],
        'ledgers': {str(s): {k: apply_cfg['systems'][str(s)]['heldout_inputs'][k] for k in ('ledger_header_sha256', 'ledger_index_sha256')} for s in U.SYSTEMS},
        'checkpoints': {s: v['checkpoint_sha256'] for s, v in pool.identities.items()}, 'random_deletion_stream': list(W.RAND_STREAM), 'all_checks_pass': ok})
    log('MANIFEST', U.sha_file(os.path.join(out, 'MANIFEST.json')), 'all checks pass:', ok)
    return 0 if ok else 4


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv))
    except (U.Refused, U.CheckStop) as err:
        print(U.now(), type(err).__name__, err, flush=True)
        sys.exit(3)
