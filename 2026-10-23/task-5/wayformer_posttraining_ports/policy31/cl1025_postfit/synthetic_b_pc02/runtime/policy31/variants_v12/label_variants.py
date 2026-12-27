"""v1.2 (CL224): the two G_direct label-variant dev diagnostics of POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04 draft v0.2
(2373ca9f...).

Scope (s1): only the five outer folds' nested program of G_direct with the variant's regression target
(cl162.core.nested(..., variant=...)); no final five-fold selection / 40-day fit, no weights, no forced-action
diagnostic, no E-sel; nothing enters theta, the positive control, B*, P8 or the migration table.  Output goes to its
own directory under its own identifier (V_add / V_loso) and never into the main --out.
Report (s4): exactly the exhaustive list - per system and the arithmetic mean over the three systems:
  (1) U, Del, F (P4 components on the target system's original Top-1 labels, zero-extended; bands as P7 / A01 / A02);
  (2) action rate as count / windows and as the three-level day-equal mean, points only;
  (3) the paired difference to the main G_direct for U only: delta_{s,d} = U_V,s,d - U_G,s,d over the common day
      set, mean and band; the three-system series is the day-wise mean of the three delta_{s,d}, resampled as one
      series; the day series are kept explicitly (key 'day_series', not stripped like v1.1's '_days');
  (4) the per-outer-fold T*, tau*, candidate grid records and failure reasons (selection files + summary);
  (5) the position of the U point estimate relative to Delta (strictly greater -> exceeds).
A system whose diagnostic (or main G_direct) failed is kept as NA with its reason; its three-system results are NA.
"""
import csv
import json
import math
import os

import numpy as np

from . import core as C
from .. import report as RP

ADDENDUM_04_SHA256 = '2373ca9fe56c43f329d3f2a5169ace7c7dde697a95748411e477b3ef9d2167a6'
REPORT_KEYS = ('1_U', '4_Del', '4_F', '2_action_rate_count', '2_action_rate_day_mean')


def na(reason):
    return {'value': math.nan, 'na_reason': reason}


def delta_position(value, delta):
    """Addendum 04 s4 item 5: describes only where the U point estimate lies relative to Delta."""
    if value is None or not math.isfinite(value):
        return 'NA'
    return 'point_estimate_exceeds_delta' if value > delta else 'point_estimate_does_not_exceed_delta'


def day_series(dev, days):
    return {dev.day_names[d]: v for d, v in sorted(days.items())}


def system_block(dev, rep, s, acts, main_acts, delta, selections):
    """Items 1-5 for one system.  acts: the variant's OOF actions; main_acts: main G_direct OOF actions or None."""
    lab = rep.lab                                    # the original label table: scoring reads only this
    comp = C.components(dev, lab, s, acts)
    R = {'1_U': rep.mean_q(comp['U']),
         '4_Del': rep.mean_q(comp['Del']),
         '4_F': rep.mean_q(comp['F']),
         '2_action_rate_count': {'value': float(np.sum(acts.g)) / dev.n, 'acted': int(np.sum(acts.g)), 'windows': dev.n},
         '2_action_rate_day_mean': rep.mean_q(acts.g.astype(float), band=False)}
    R['5_delta_position'] = delta_position(R['1_U']['value'], delta)
    paired, days = None, None
    if main_acts is None:
        paired = na('main G_direct OOF actions unavailable for this system (fit failure)')
    else:
        UG = C.window_values(dev, lab, s, main_acts)
        dV = C.agg3(dev, comp['U'])['day_values']
        dG = C.agg3(dev, UG)['day_values']
        if set(dV) != set(dG):
            raise RuntimeError('paired difference: day sets differ (zero-extended U must cover every day)')
        days = {d: dV[d] - dG[d] for d in sorted(dV)}
        paired = {'value': C.fsum_mean(days.values()), 'n_days': len(days), 'band': rep.band(days),
                  'day_series': day_series(dev, days)}
    R['3_paired_U_minus_G_direct'] = paired
    R['4_selections'] = [{'outer_fold': x['outer_fold'], 'T_star': x['chosen']['T'], 'tau_star': x['chosen']['tau'],
                          'grid': x['chosen']['grid'], 'U_inner': x['chosen']['U'], 'rate_inner': x['chosen']['rate'],
                          'outer_seed': x.get('outer_seed')} for x in selections]
    return R, days


def build_report(dev, rep, systems, res, main_oof, delta, variant, failures):
    """res[s]: nested() output of the variant or None (failure); main_oof[s]: main G_direct OOF actions or None."""
    per, per_days = {}, {}
    for s in systems:
        sysv = str(C.SYSTEMS[s])
        if res.get(s) is None:
            reasons = [f['reason'] for f in failures if f['system'] == C.SYSTEMS[s] and f['part'] == 'diagnostic']
            per[sysv] = {'status': 'NA', 'reasons': reasons}
            per_days[s] = None
            continue
        R, days = system_block(dev, rep, s, res[s]['oof'], main_oof.get(s), delta, res[s]['selections'])
        R['status'] = 'ok'
        per[sysv] = R
        per_days[s] = days
    out = {'diagnostic_id': 'G_direct_' + C.VARIANT_ID[variant], 'label_variant': variant, 'delta_mm': delta,
           'addendum_04_sha256': ADDENDUM_04_SHA256, 'failures': failures, 'per_system': per,
           'notes': {'scope': 'dev outer-fold diagnostic only; not a policy; no final model; not in theta, positive '
                              'control, B*, E-sel, forced-action diagnostic or migration table',
                     'scoring': "all quantities use the target system's original Top-1 labels",
                     'paired': 'U only; delta = U(variant) - U(main G_direct), day-wise; three-system series = day-wise '
                               'mean of the three systems, resampled as one series',
                     'delta_position': 'describes the U point estimate only; not a confirmatory judgement'}}
    complete = len(systems) == 3 and all(per[str(C.SYSTEMS[s])].get('status') == 'ok' for s in systems)
    if complete:
        rows = [{k: per[str(C.SYSTEMS[s])][k] for k in REPORT_KEYS} for s in systems]
        m = rep.average(rows)
        m['5_delta_position'] = delta_position(m['1_U']['value'], delta)
        if all(per_days[s] is not None for s in systems):
            ds = [per_days[s] for s in systems]
            if not all(set(d) == set(ds[0]) for d in ds):
                raise RuntimeError('paired difference: day sets differ across systems')
            avg = {d: math.fsum(x[d] for x in ds) / 3.0 for d in sorted(ds[0])}
            m['3_paired_U_minus_G_direct'] = {'value': C.fsum_mean(avg.values()), 'n_days': len(avg),
                                              'band': rep.band(avg), 'day_series': day_series(dev, avg)}
        else:
            miss = [C.SYSTEMS[s] for s in systems if per_days[s] is None]
            m['3_paired_U_minus_G_direct'] = na('main G_direct missing for system(s) %s' % miss)
        out['mean_of_systems'] = m
    else:
        miss = [C.SYSTEMS[s] for s in range(3) if s not in systems or per[str(C.SYSTEMS[s])].get('status') != 'ok']
        reason = 'system(s) %s missing or failed: three-system results are NA' % miss
        m = {k: na(reason) for k in REPORT_KEYS + ('3_paired_U_minus_G_direct',)}
        m['5_delta_position'] = 'NA'
        out['mean_of_systems'] = m
    return out


def write_paired_csv(path, dev, report, systems):
    cols = [str(C.SYSTEMS[s]) for s in systems]
    series = {c: (report['per_system'][c].get('3_paired_U_minus_G_direct') or {}).get('day_series') for c in cols}
    mean = (report['mean_of_systems'].get('3_paired_U_minus_G_direct') or {}).get('day_series')
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['vehicle_day', 'city_stratum'] + ['delta_s%s' % c for c in cols] + ['delta_mean_of_systems'])
        for d, name in enumerate(dev.day_names):
            row = [name, dev.day_city[d]]
            for c in cols:
                row.append(repr(float(series[c][name])) if series[c] is not None else 'NA')
            row.append(repr(float(mean[name])) if mean is not None else 'NA')
            w.writerow(row)


def run_diagnostic(dev, lab, systems, cfg, rep, delta, variant, main_oof, out, config, write_actions, jdump, mark):
    """Runs the diagnostic into its own directory `out` (must not exist).  Returns the list of failures."""
    if variant not in C.VARIANT_ID:
        raise ValueError('not a label variant: %r' % variant)
    C.variant_binding_check(dev, lab, variant)
    did = 'G_direct_' + C.VARIANT_ID[variant]
    for d in ('actions', 'selection'):
        os.makedirs(os.path.join(out, d))
    jdump(os.path.join(out, 'CONFIG.json'), dict(config, diagnostic_id=did, label_variant=variant,
                                                 addendum_04_sha256=ADDENDUM_04_SHA256))
    fitlog, res, failures = [], {}, []
    for s in systems:
        sysv = C.SYSTEMS[s]
        try:
            r = C.nested(dev, lab, s, 'G_direct', cfg, fitlog, variant=variant)
            res[s] = r
            write_actions(os.path.join(out, 'actions', '%s_s%d.csv' % (did, sysv)), dev, r['oof'])
            jdump(os.path.join(out, 'selection', '%s_s%d.json' % (did, sysv)),
                  {'nested': r['selections'], 'oof_actions_sha256': r['oof'].digest(), 'label_variant': variant})
        except C.FitStopped as exc:
            res[s] = None
            failures.append({'system': sysv, 'part': 'diagnostic', 'reason': str(exc)})
            jdump(os.path.join(out, 'selection', '%s_s%d.json' % (did, sysv)),
                  {'failed': str(exc), 'label_variant': variant})
        mark('diagnostic %s system %d' % (did, sysv))
    for s in systems:
        if main_oof.get(s) is None:
            failures.append({'system': C.SYSTEMS[s], 'part': 'main_G_direct', 'reason': 'main G_direct unavailable'})
    with open(os.path.join(out, 'fits.jsonl'), 'w', encoding='utf-8') as f:
        for r in fitlog:
            f.write(json.dumps(RP.strip_private(r), sort_keys=True) + '\n')
    report = build_report(dev, rep, systems, res, main_oof, delta, variant, failures)
    jdump(os.path.join(out, 'report_diag.json'), report)
    write_paired_csv(os.path.join(out, 'paired_diff_days.csv'), dev, report, systems)
    man = {}
    for root, _, files in os.walk(out):
        for fn in sorted(files):
            pth = os.path.join(root, fn)
            rel = os.path.relpath(pth, out).replace(os.sep, '/')
            man[rel] = {'sha256': C.sha256_file(pth), 'bytes': os.path.getsize(pth)}
    with open(os.path.join(out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)
    mark('diagnostic %s written' % did)
    return failures
