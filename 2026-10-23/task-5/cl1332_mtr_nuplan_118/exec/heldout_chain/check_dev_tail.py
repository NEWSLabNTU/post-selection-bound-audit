def run(name):
    c = world['cases'][name]
    out, began = ROOT / 'runs' / name, time.time()
    rc = subprocess.run([sys.executable, '-I', '-B', str(APPLY / 'mtr_apply.py'), c['config'], c['sha256'], str(out)]).returncode
    reason = json.loads((out / 'failure.json').read_bytes())['reason'] if (out / 'failure.json').exists() else ''
    print('%6.0f COST apply %s rc %d seconds %.0f' % (time.time() - t0, name, rc, time.time() - began), flush=True)
    return rc, reason, (out / 'package/PACKAGE.json').exists(), out


def run_all(names):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        return dict(zip(names, pool.map(run, names)))


def load_history():
    attributes = {}
    for line in (ROOT / 'attributes.csv').read_text(encoding='utf-8').splitlines()[1:]:
        _, key, rec, day, city = line.split(',')
        attributes[key] = (rec, day, city)
    names = [json.loads(line)['window_id'] for line in (ROOT / 'inputs/WINDOWS.jsonl').read_text().splitlines()]
    with get_context('fork').Pool(8) as pool:
        rows = pool.map(one_history, [(w, attributes) for w in names], chunksize=20)
    return names, dict(zip(names, rows))


def one_history(task):
    w, attributes = task
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + x) for x in FV.CTX_NAMES]
    d = ROOT / 'inputs/windows' / w
    meta = json.loads((d / 'INPUT.json').read_bytes())['windows'][0]['meta']
    with np.load(d / 'history.npz') as z:
        arrays = {k: z[k] for k in ('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')}
    key = meta['window_key']
    rec, day, city = attributes['%s|%d|ego' % (key['recording_id'], key['anchor_us'])]
    occupied = sum(x is not None for x in meta['slot_ids']) - 1
    row = dict(rec=rec, day=(city, day), L=len(meta['cand_ids']), N=occupied + len(meta['cand_ids']), v0=math.hypot(float(arrays['s0_obj_trajs'][0, 20, 35]), float(arrays['s0_obj_trajs'][0, 20, 36])))
    if row['L']:
        ft = FV.window_features(dict(arrays, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=row['N'], L_w=row['L']))
        hv = FV.hcv_window(arrays['s0_obj_trajs'], arrays['s0_obj_trajs_mask'], arrays['cand_obj_trajs'], arrays['cand_obj_trajs_mask'])
        row.update(hcv=(hv['o_star'], hv['i_star'], hv['s_w']), x_o=ft['x_o'], x_oi=ft['x_oi'], ctx=ft['x_o'][0][ctx_pos])
    return row


def ledger_rows(s):
    """Top-1 of every action from the raw shards: the most probable query, the lowest number on a tie."""
    index = json.loads(Path(world['formal'][str(s)]['index_dir'], 'INDEX.json').read_bytes())
    out = {}
    for r in index['windows']:
        with np.load(Path(world['formal'][str(s)]['index_dir']).parent / r['file']) as z:
            t, p, kept = z['traj'], z['probs'].astype(np.float64), z['kept_ids']
        a = np.arange(len(p))
        top = (p == p.max(1, keepdims=True)).argmax(1)
        out[r['window_id']] = dict(Y=t[a, top].astype(np.float64), p0=p[0], t0=t[0].astype(np.float64), kept=kept[0], acts=r['actions'], wrong=t[a, kept[:, 0]].astype(np.float64))
    return out


def seed_job(s):
    """Everything of one seed; returns lines to print and the arms' losses against the constructed labels."""
    lines, arms, began = [], {}, time.time()
    global ledgers
    ledgers = {s: ledger_rows(s)}
    lines.append(('FACT', 'seed %d raw shards read' % s, 'seconds %.0f' % (time.time() - began)))
    truth = np.load(ROOT / 'oracle/truth.npz')
    y = dict(zip(truth['window_id'].tolist(), truth['y'].astype(np.float64)))
    for state in ('good', 'partial', 'edge'):
        pkg = packages[state]
        h = parse_handoff(ROOT / 'fit' / (HANDOFF[state] % s))
        ref = reference(s, h)
        bad, a, order = compare(s, ref, pkg)
        if state == 'edge':
            gaps = [abs(a[score][e] - h[tau][0]) for gate, score, tau in (('N6_acted', 'x_N6_score', 'n6.tau'), ('S_acted', 'x_S_score', 's.tau')) for e in DIFFER.get(gate, [])]
            lines.append((all(g == 0.0 for g in gaps), 'A3 edge seed %d: gates differ only where the score is the threshold' % s, '%d such windows' % len(gaps)))
            continue
        lines.append((not bad, 'A3 A4 A5 %s seed %d equals the window-by-window reference' % (state, s), str(bad)))
        short = body[state]['unavailable'][str(s)]
        want = (['N6-1se'] if not h['n6_1se.defined'][0] else []) + (['W-N6-recording'] if ref['WN6'] else []) + (['W-S-recording'] if ref['WS'] else [])
        lines.append((sorted(short) == sorted(want), 'A3 %s seed %d unavailable arms' % (state, s), str(short)))
        counts = {k: int(np.sum(a[k])) if a[k].dtype == bool else int((a[k] >= 0).sum()) for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system', 'WS_recording', 'P_del', 'G_direct', 'x_M2_acted', 'x_H_cv', 'x_H_cv_tau0')}
        lines.append(('FACT', 'arms %s %d' % (state, s), json.dumps(counts)))
        d = lambda v, w: np.hypot(*(v - y[w]).T)
        for name, key in (('S0', 'S0'), ('C-med', 'C_med'), ('N6', 'N6'), ('M1', 'M1'), ('M2', 'M2'), ('N6-1se', 'N6_1se'), ('S', 'S')):
            arms[state, name] = np.array([[1000.0 * math.fsum(d(ref[w][key], w).tolist()) / 30, 1000.0 * d(ref[w][key], w)[29]] for w in order])
        if state == 'partial' and s == SYSTEMS[0]:                                                  # the comparison must see each of these faults
            scores, sgain = (sorted(x for x in a[k] if math.isfinite(x)) for k in ('x_N6_score', 'x_S_score'))
            for name, key, value in (('n6.kappa', 'n6.kappa', h['n6.kappa'] * 1.5), ('n6.tau', 'n6.tau', np.array([scores[len(scores) // 3] if h['n6.tau'][0] > scores[len(scores) // 2] else scores[-len(scores) // 3]])),
                                     ('s.lam', 's.lam', h['s.lam'] * 0.5 + 0.1), ('s.tau', 's.tau', np.array([sgain[len(sgain) // 3] if h['s.tau'][0] > sgain[len(sgain) // 2] else sgain[-len(sgain) // 3]])),
                                     ('cmed', 'cmed.p10_median', h['cmed.p10_median'] + 1e-6)):
                found = compare(s, reference(s, dict(h, **{key: value})), pkg)[0]
                lines.append((bool(found), 'SELFTEST %s is seen' % name, str(found)))
            found = compare(s, reference(s, h, wrong_top1=True), pkg)[0]
            lines.append((bool(found), 'SELFTEST top1 = kept position 0 is seen', str(found)))
    per_action = {w: np.stack([(1000.0 * np.hypot(*np.moveaxis(r['Y'] - y[w], -1, 0))).mean(axis=1), 1000.0 * np.hypot(*(r['Y'][:, 29] - y[w][29]).T)]) for w, r in ledgers[s].items()}
    lines.append(('FACT', 'seed %d done' % s, 'seconds %.0f' % (time.time() - began)))
    return s, lines, arms, per_action, order


def join(name, code, root):
    manifest, began = file_sha(root / 'PACKAGE.json'), time.time()
    json_new(ROOT / 'configs' / (name + '_binding.json'), dict(approval_sha256=file_sha(ROOT / 'approval.md'), a1_manifest_sha256=manifest, heldout_h5_sha256=file_sha(ROOT / 'labels.h5'), dev_h5_path=str(ROOT / 'none.h5'), dev_h5_sha256='0' * 64,
                                                               dev_cache_windows_sha256='0' * 64, standin_root=str(ROOT)))
    release = ROOT / 'configs' / (name + '_release.md')
    release.write_text('synthetic release\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n' % (manifest, file_sha(ROOT / 'labels.h5')))
    path = ROOT / 'configs' / (name + '.json')
    json_new(path, dict(mode='rehearsal', code_sha256sums=file_sha(code / 'SHA256SUMS'), package=str(root), package_manifest_sha256=manifest, delta_lock=dict(path=str(ROOT / 'delta.json'), sha256=file_sha(ROOT / 'delta.json')),
                        formal=world['formal'], certificate=None, workers=4, standin_binding=str(ROOT / 'configs' / (name + '_binding.json')),
                        reader=dict(h5=str(ROOT / 'labels.h5'), cache_dir=str(ROOT / 'cache'), cache_windows_sha256=file_sha(ROOT / 'cache/WINDOWS.jsonl'), approval_path=str(ROOT / 'approval.md'), approval_sha256=file_sha(ROOT / 'approval.md'),
                                    release_path=str(release), release_sha256=file_sha(release), access_log=str(ROOT / 'log' / (name + '.md')), pc_time=world['pc_time'])))
    out = ROOT / 'runs' / name
    rc = subprocess.run([sys.executable, '-I', '-B', str(code / 'join_mtr.py'), str(path), file_sha(path), str(out)]).returncode
    print('%6.0f COST join %s rc %d seconds %.0f' % (time.time() - t0, name, rc, time.time() - began), flush=True)
    return rc, out, json.loads((out / 'failure.json').read_bytes())['reason'] if (out / 'failure.json').exists() else ''


REASON = dict(no_real='real mode is not released', split_heldout='does not belong to this mode', swapped_handoff='receipt names another', ledger_swapped='ledger header', ledger_scientific='ledger header')
HANDOFF = dict(good='HANDOFF_%d.bin', partial='partial_%d.bin', edge='edge_%d.bin')
packages, body = {}, {}
got = {'good': run('good')}
check('run good', got['good'][0] == 0 and got['good'][2], 'rc %d %s' % got['good'][:2])
if failed:
    print('RESULT: FAIL ' + '; '.join(failed))
    raise SystemExit(1)
packages['good'] = got['good'][3] / 'package'
# thresholds inside the score ranges of the good run: every gate acts on a part of the windows
for state, shift in (('partial', 1), ('edge', 0)):
    cfg = json.loads(Path(world['cases']['good']['config']).read_bytes())
    for s, (q6, qs, q1) in zip(SYSTEMS, ((0.5, 0.6, 0.75), (0.3, 0.5, 0.6), (0.8, 0.2, None))):
        with np.load(packages['good'] / ('system_%d.npz' % s)) as z:
            n6, sw = (np.sort(z[k][np.isfinite(z[k])]) for k in ('x_N6_score', 'x_S_score'))
        at = lambda v, q: (v[int(q * len(v))] + v[int(q * len(v)) + shift]) / 2
        changes = {'s.tau': at(sw, qs)}
        changes.update({k: at(n6, q6) for k in ('n6.tau', 'm1.ref_n6_tau', 'm2.ref_n6_tau')})
        if q1:
            changes['n6_1se.tau'] = at(n6, q1)
        data = patched(ROOT / 'fit' / ('HANDOFF_%d.bin' % s), changes)
        rec = dict(json.loads((ROOT / 'fit' / ('RECEIPT_%d.json' % s)).read_bytes()), handoff_sha256=hashlib.sha256(data).hexdigest())
        (ROOT / 'fit' / ('%s_%d.bin' % (state, s))).write_bytes(data)
        json_new(ROOT / 'fit' / ('%s_receipt_%d.json' % (state, s)), rec)
        cfg['systems'][str(s)].update({k: dict(path=str(ROOT / 'fit' / f), sha256=file_sha(ROOT / 'fit' / f)) for k, f in (('handoff', '%s_%d.bin' % (state, s)), ('receipt', '%s_receipt_%d.json' % (state, s)))})
    path = ROOT / 'configs' / (state + '.json')
    json_new(path, cfg)
    world['cases'][state] = dict(config=str(path), sha256=file_sha(path))
got.update(run_all([k for k in world['cases'] if k != 'good']))
for name, (rc, reason, made, out) in got.items():
    if name in REASON:
        check('A9 refuses ' + name, rc == 2 and not made and REASON[name] in reason, 'rc %d: %s' % (rc, reason[:150]))
    else:
        if name != 'good':
            check('run ' + name, rc == 0 and made, 'rc %d %s' % (rc, reason))
        packages[name] = out / 'package'
        body[name] = json.loads((packages[name] / 'PACKAGE.json').read_bytes()) if made else {}
if failed:
    print('RESULT: FAIL ' + '; '.join(failed))
    raise SystemExit(1)
check('A10 the number of workers changes nothing', body['good']['files'] == body['good_five_workers']['files'])
check('A8 boundary recorded', any(json.loads(x)['step'] == 'boundary' and json.loads(x)['landlock_abi'] >= 3 for x in (ROOT / 'runs/good/events.jsonl').read_text().splitlines()))
natural, history = load_history()
ids = sorted(history, key=lambda s: s.encode())
print('%6.0f FACT histories %d windows, %d replaceable' % (time.time() - t0, len(ids), sum(bool(r['L']) for r in history.values())), flush=True)
ledgers = {}
with get_context('fork').Pool(3) as pool:
    results = {r[0]: r[1:] for r in pool.map(seed_job, SYSTEMS, chunksize=1)}
for s in SYSTEMS:
    for ok, name, detail in results[s][0]:
        print('%6.0f FACT %s %s' % (time.time() - t0, name, detail), flush=True) if ok == 'FACT' else check(name, ok, detail)
order = results[SYSTEMS[0]][3]
check('A7 package order is the ledger order and not the window_id order', order == natural and order != ids)
rc1, out1, why1 = join('join_r1_good', JOIN_R1, packages['good'])
rc2, out2, why2 = join('join_r2_good', JOIN_R2, packages['good'])
rc3, out3, why3 = join('join_r2_partial', JOIN_R2, packages['partial'])
check('A6 joins run to the end', rc1 == rc2 == rc3 == 0, str((rc1, why1, rc2, why2, rc3, why3)))
if not failed:
    check('J1 the second revision leaves every registered result byte for byte', (out1 / 'RESULTS.json').read_bytes() == (out2 / 'RESULTS.json').read_bytes())
    worst, worst_end, worst_action, worst_action_end, equal, count = 0.0, 0.0, 0.0, 0.0, True, 0
    for state, out in (('good', out2), ('partial', out3)):
        for s in SYSTEMS:
            with np.load(out / 'scores' / ('formal_%d.npz' % s)) as z:
                new = {k: z[k] for k in z.files}
            if state == 'good':
                with np.load(out1 / 'scores' / ('formal_%d.npz' % s)) as z:
                    old = {k: z[k] for k in z.files}
                equal &= old['scalars'].tobytes() == new['scalars'][:5].tobytes() and old['arms'].tobytes() == new['arms'].tobytes() and old['offsets'].tobytes() == new['offsets'].tobytes() and new['scalar_names'].tolist() == old['scalar_names'].tolist() + ['top1_endpoint_3s_mm']
            mine = np.concatenate([results[s][2][w] for w in order], axis=1)
            worst_action = max(worst_action, float(np.abs(mine[0] - new['scalars'][0]).max()))
            worst_action_end = max(worst_action_end, float(np.abs(mine[1] - new['scalars'][5]).max()))
            count += mine.shape[1]
            names = new['arm_names'].tolist()
            for name in names:
                if (state, name) in results[s][1]:
                    v = results[s][1][state, name]
                    worst, worst_end = max(worst, float(np.abs(new['arms'][names.index(name)] - v[:, 0]).max())), max(worst_end, float(np.abs(new['arms_endpoint_3s_mm'][names.index(name)] - v[:, 1]).max()))
    check('J2 all five earlier scalars and the arms are the same bytes in both revisions', equal)
    check('J3 action losses equal the second computation', worst_action < 1e-8 and worst_action_end < 1e-8, '%d actions, largest difference %.3g mm, endpoint %.3g mm' % (count, worst_action, worst_action_end))
    check('J4 arm losses equal the second computation', worst < 1e-8 and worst_end < 1e-8, 'largest difference %.3g mm, endpoint %.3g mm' % (worst, worst_end))
    said = json.loads((out2 / 'SCORES.json').read_bytes())['descriptive_fields']
    check('J5 the endpoint numbers are marked descriptive and stay out of the statistics', all(v.startswith('描述用') for v in said.values()) and 'endpoint' not in (out2 / 'RESULTS.json').read_text(encoding='utf-8'))
print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
raise SystemExit(bool(failed))
