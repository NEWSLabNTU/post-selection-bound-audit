"""Authenticated CPU truth-stage entry. A subsequent, separately dispatched run supplies the two pinned digests."""
import argparse
import contextlib
import hashlib
import json
import multiprocessing
import os
import shutil
import sys
from pathlib import Path

import cl286_analysis as AN
from cl286_roles import Roles
from cl286_runtime import (Access, authenticated, checked, csv_rows, digest, load, now, resolved, save_new, write_json)


def mean_band(roles, rows, field):
    agg = AN.M(roles.D, roles.ES, rows, field)
    if agg is None:
        return {'point': None, 'band': None, 'reason': 'no eligible windows'}
    band = roles.D.band(roles.SI, agg, roles.city)
    return {'point': agg['total'], 'band': [band['ci_low'], band['ci_high']] if band['usable'] else None,
            'reasons': band['reasons'], 'n_windows': agg['n_windows'], 'n_days': agg['n_days']}


def search_summary(roles, seed, data, db):
    src = roles.seed(seed)
    want = {r['window_id'] for r in csv_rows(src['support_windows']) if int(r['L_w']) >= 32}
    match = [r for r in csv_rows(src['u32']) if (r['item'], r['stratum'], r['stat'], r['metric']) ==
             ('common support (L_w >= 32): H^(n)', 'n=32', 'day-equal mean', 'Top-1 ADE')]
    if len(match) != 1 or int(match[0]['n_windows']) != len(want):
        raise ValueError(f'{seed}: U32 row or support mismatch')
    out = {m: {} for m in AN.METHODS}
    for (m, ai), rows in data.items():
        aligned = [r for r in rows if r['L_w'] >= 32]
        if {r['window_id'] for r in aligned} != want:
            raise ValueError(f'{seed}: U32 window identities differ')
        rep = [r for r in rows if r['L_w']]
        ratio = AN.paired_ratios(AN.M(roles.D, roles.ES, rows, 'P'), AN.M(roles.D, roles.ES, rows, 'H'), db)
        s = {field: mean_band(roles, rows, field) for field in ('P', 'mean', 'worst')}
        s.update(rho=AN.estimate(ratio['point'], ratio['band']), P32=mean_band(roles, aligned, 'P32'),
                 U32=AN.number(match[0]['value']), H=ratio['den_point'], n_replaceable=len(rep),
                 spearman=roles.X.spearman([r['P'] for r in rep], [r['H'] for r in rep]))
        out[m][str(roles.F.AMPS[m][ai])] = s
    return out


def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir):
    """One independent child per authorized role, one completion receipt even after an exception."""
    receipt = {'role': role, 'seed': seed, 'epsilon': epsilon, 'start': now(), 'opens': 0, 'closes': 0,
               'gets': 0, 'unique_windows': 0, 'status': 'stopped', 'purpose': 'scoring'}
    access, result = None, None
    try:
        cfg, binding, _ = authenticated(*auth_args)
        roles = create_roles(cfg, binding)
        windows = roles.roster(seed)
        wanted = [k for k, w in windows.items() if role[0] != 'A' or int(w['L_w']) > 0]
        receipt.update(planned_windows=len(wanted), h5_path=roles.paths['h5'], cache=roles.cache,
                       unlock=roles.seed(seed)['unlock'], unlock_sha256=digest(roles.seed(seed)['unlock']),
                       source_sha256=auth_args[3], freeze_sha256=auth_args[1], driver_sha256=digest(__file__))
        write_json(Path(run_dir) / (role + '.draft.json'), receipt)
        access = Access(roles.factory, receipt, wanted, cfg['h5_sha256'] if role == 'A1' else None)
        if role.startswith('A'):
            result = roles.search(seed, access, windows)
        elif role.startswith('B'):
            roles.score(seed, epsilon, access)
        else:
            roles.describe(seed, epsilon, access)
        access.finish()
        if epsilon is not None:
            folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
            receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()}
        receipt['status'] = 'completed'
    except BaseException as exc:
        receipt['error'] = f'{type(exc).__name__}: {exc}'
    finally:
        if access:
            try:
                access.close()
            except Exception as exc:
                receipt.update(status='stopped', error=f'close failed: {exc}')
        receipt['end'] = now()
        write_json(Path(run_dir) / (role + '.actual.json'), receipt)
        send.send((receipt, result))
        send.close()


def child_role(auth_args, create_roles, role, seed, epsilon, run_dir):
    ctx = multiprocessing.get_context('spawn')
    receive, send = ctx.Pipe(duplex=False)
    child = ctx.Process(target=run_role, args=(send, auth_args, create_roles, role, seed, epsilon, run_dir))
    child.start()
    send.close()
    try:
        receipt, result = receive.recv()
    finally:
        receive.close()
        child.join()
    if child.exitcode:
        raise ValueError(f'{role} child exit {child.exitcode}; inspect durable access receipt')
    return receipt, result


def verify_products(products):
    for name, sha in products.items():
        checked(name, sha)


def extra_retest(roles, rows):
    valid = [r for r in rows if int(r['L_w']) > 0]
    rho = [dict(r, rho_D=float(r['rho_D'])) for r in valid if r['rho_D'] != '']
    same = sum(int(r['same_a']) for r in valid)
    err = [dict(r, absdJ0=float(r['absdJ0'])) for r in rows]
    return {'headroom_spearman': roles.X.spearman([float(r['H_s']) for r in valid], [float(r['H_t']) for r in valid]),
            'rho_D': mean_band(roles, rho, 'rho_D'), 'rho_excluded': len(valid) - len(rho),
            'same_action': [same, len(valid), same / len(valid) if valid else None],
            'native_abs_change': mean_band(roles, err, 'absdJ0')}


def point_average(values):
    return sum(values) / len(values) if all(AN.finite(x) for x in values) else None


def render(report):
    lines = ['# CL286 noise controls', '', '## Search', ''] + report['search_sentences']
    lines += ['', '## Retest', ''] + report['retest_sentences']
    if report['retest_rule'][0] == 'N2-0':
        lines.append('Retest prerequisite failed or unavailable. Investigate the recorded gate and checkpoint status.')
    numbers = {k: v for k, v in report.items() if k not in ('search_sentences', 'retest_sentences')}
    lines += ['', '## Registered aggregate results', '', '\u0060\u0060\u0060json',
              json.dumps(numbers, ensure_ascii=False, indent=2, allow_nan=False), '\u0060\u0060\u0060', '']
    return '\n'.join(lines)


def run_truth_stage(auth_args, run_dir, journal, create_roles=Roles, worker=child_role):
    """Single path for production and constructed runs. The remote run directory is exclusive and never reused."""
    run_dir = Path(run_dir)
    run_dir.mkdir(exist_ok=False, parents=False)
    receipts, provenance, stage = [], {}, 'authenticate'
    try:
        cfg, binding, manifest = authenticated(*auth_args)
        if create_roles is Roles:
            if run_dir.resolve() != Path(cfg['paths']['run']).resolve() or cfg['split'] != 'dev':
                raise ValueError('unexpected production run path or split')
            resolved(AN, Path(__file__).with_name('cl286_analysis.py'))
        roles = create_roles(cfg, binding)
        roles.prepare()
        if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
            raise ValueError('insufficient free space before truth access')
        roster = roles.roster(AN.SEEDS[0])
        db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roster.values()])
        gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
        V_ok = gate['passed'] is True and gate['unequal_shards'] == 0
        provenance = dict(binding['files'])
        by_role = {}
        def run(role, seed, eps=None):
            nonlocal stage
            stage = f'{role} {seed} {eps}'
            if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
                raise ValueError('insufficient free space')
            receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)
            receipts.append(receipt)
            if receipt['opens']:
                receipt['log'] = journal(receipt)
            if receipt['status'] != 'completed':
                raise ValueError(receipt.get('error', 'child failed'))
            by_role[role] = receipt
            return result
        search, shares, extras = {}, {}, {}
        for index, seed in enumerate(AN.SEEDS, 1):
            rows = run('A' + str(index), seed)
            search[seed] = search_summary(roles, seed, rows, db)
        for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
            run('B' + str(index), seed, eps)
            verify_products(by_role['B' + str(index)]['products'])
            run('C' + str(index), seed, eps)
            verify_products(by_role['C' + str(index)]['products'])
            stage = f'CL168 {seed} {eps}'
            roles.cross(seed, eps)
            base = roles.share(seed, eps)
            products = {str(p): digest(p) for p in (base / 'out').iterdir() if p.is_file()}
            provenance[stage] = products
            for r in ('B', 'C'):
                provenance[r + str(index)] = by_role[r + str(index)]['products']
        stage = 'authenticated scalar reporting'
        for item in binding['files'].values():
            checked(item['path'], item['sha256'])
        for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
            base = roles.share(seed, eps)
            verify_products(provenance[f'CL168 {seed} {eps}'])
            verify_products(provenance['B' + str(index)])
            rt = list(csv_rows(base / 'out/window_cross.csv'))
            shares[seed, eps] = {'retest': rt, 'windows': csv_rows(base / 'scoring/windows.csv'),
                                 'actions': csv_rows(base / 'scoring/actions.csv')}
            extras[seed, eps] = extra_retest(roles, rt)
        pairs = {pair: list(csv_rows(binding[key])) for key, pair in zip(('p12', 'p13', 'p23'),
                 ((AN.SEEDS[0], AN.SEEDS[1]), (AN.SEEDS[0], AN.SEEDS[2]), (AN.SEEDS[1], AN.SEEDS[2])))}
        report = AN.report_noise_controls(roles.D, roles.ES, db, pairs, shares, search, V_ok, provenance)
        for (s, e), extra in extras.items():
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
                avg[m][str(amp)] = {k: point_average([g[k]['point'] for g in group]) for k in ('rho','P','mean','worst','P32')}
                avg[m][str(amp)]['spearman'] = point_average([g['spearman'] for g in group])
        for e in AN.EPS:
            group = [report['retest'][s][str(e)] for s in AN.SEEDS]
            avg['N2 at ' + str(e)] = {k: point_average([g[k]['point'] for g in group]) for k in ('R','rho_D','native_abs_change')}
            avg['N2 at ' + str(e)].update(headroom_spearman=point_average([g['headroom_spearman'] for g in group]),
                                          same_action=point_average([g['same_action'][2] for g in group]))
        report['three_seed_point_means'] = avg
        report['accesses'] = [{k: v for k, v in r.items() if k != 'last_window'} for r in receipts]
        save_new(run_dir / 'REPORT_CL286.md', render(report))
        return report
    except BaseException as exc:
        save_new(run_dir / 'STOP_REPORT_CL286.md', f'# CL286 stop\n\nStage {stage}\n\n{type(exc).__name__}: {exc}\n\n' +
                 json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status')} for r in receipts]))
        raise


def remote_journal(receipt):
    print('CL286_ACCESS ' + json.dumps(receipt, ensure_ascii=True, allow_nan=False), flush=True)
    reply = json.loads(sys.stdin.readline())
    if reply.get('role') != receipt['role'] or not reply.get('after_sha256'):
        raise ValueError('authoritative log acknowledgement failed')
    return reply


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for n in ('freeze','freeze-sha','bindings','bindings-sha'):
        ap.add_argument('--' + n, required=True)
    args = ap.parse_args()
    auth = (args.freeze, args.freeze_sha, args.bindings, args.bindings_sha)
    fixed = Path(__file__).resolve().parent.parent / 'truth_run_01'
    run_truth_stage(auth, fixed, remote_journal)
    return 0


if __name__ == '__main__':
    sys.exit(main())
