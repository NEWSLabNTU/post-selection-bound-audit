def p7_tail(roles, binding, provenance, search, shares, extras, db, V_ok, receipts, run_dir):
    stage = 'authenticated scalar reporting'
    for item in binding['files'].values():
        checked(item['path'], item['sha256'])
    for (index, (seed, eps)) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
        base = roles.share(seed, eps)
        verify_products(provenance[f'CL168 {seed} {eps}'])
        verify_products(provenance['B' + str(index)])
        rt = list(csv_rows(base / 'out/window_cross.csv'))
        shares[seed, eps] = {'retest': rt, 'windows': csv_rows(base / 'scoring/windows.csv'), 'actions': csv_rows(base / 'scoring/actions.csv')}
        extras[seed, eps] = extra_retest(roles, rt)
    pairs = {pair: list(csv_rows(binding[key])) for (key, pair) in zip(('p12', 'p13', 'p23'), ((AN.SEEDS[0], AN.SEEDS[1]), (AN.SEEDS[0], AN.SEEDS[2]), (AN.SEEDS[1], AN.SEEDS[2])))}
    report = AN.report_noise_controls(roles.D, roles.ES, db, pairs, shares, search, V_ok, provenance)
    for ((s, e), extra) in extras.items():
        entry = report['retest'][s][str(e)]
        entry.update(extra)
        t = report['retest'][s]['0.1']['T']['point']
        r = entry['R']['point']
        entry.update({'1−R': None if r is None else 1 - r, 'R−T': None if r is None or t is None else r - t})
    avg = {}
    for m in AN.METHODS:
        avg[m] = {}
        for amp in roles.F.AMPS[m]:
            group = [search[s][m][str(amp)] for s in AN.SEEDS]
            avg[m][str(amp)] = {k: point_average([g[k]['point'] for g in group]) for k in ('rho', 'P', 'mean', 'worst', 'P32')}
            avg[m][str(amp)]['spearman'] = point_average([g['spearman'] for g in group])
    for e in AN.EPS:
        group = [report['retest'][s][str(e)] for s in AN.SEEDS]
        avg['N2 at ' + str(e)] = {k: point_average([g[k]['point'] for g in group]) for k in ('R', 'rho_D', 'native_abs_change')}
        avg['N2 at ' + str(e)].update(headroom_spearman=point_average([g['headroom_spearman'] for g in group]), same_action=point_average([g['same_action'][2] for g in group]))
    report['three_seed_point_means'] = avg
    report['accesses'] = [{k: v for (k, v) in r.items() if k != 'last_window'} for r in receipts]
    replace_report(run_dir / 'REPORT_CL286.md', render(report))
    return report
