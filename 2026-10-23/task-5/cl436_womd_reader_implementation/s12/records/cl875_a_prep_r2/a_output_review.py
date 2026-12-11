"""Add product-based coverage and r6 external resource evidence to the local A package."""
import argparse
from itertools import combinations, permutations
import json
from pathlib import Path

from a_control import memory_summary
from build_a_release import sha
from check_a_outputs import FIELDS168, PHASES, SEEDS, check as check_base, checked, manifest, read


def branch(eligible, observed):
    return {'eligible': bool(eligible), 'observed': bool(observed),
            'status': ('observed' if eligible else 'unexpected_product') if observed
            else ('eligible_product_missing' if eligible else 'gated_out')}


def branch_coverage(passers, readings, integrity, projection):
    pair_keys = {f'{a}-{b}' for a, b in combinations(passers, 2)}
    directions = {f'{a}->{b}' for a, b in permutations(passers, 2)}
    actual = readings['item11']
    if not isinstance(actual, dict):
        raise ValueError('item11 product shape')
    all_pairs = {f'{a}-{b}' for a, b in combinations(SEEDS, 2)}
    if set(actual) - all_pairs:
        raise ValueError('item11 product keys')
    triples = readings['three_seed_means']
    if not isinstance(triples, dict):
        raise ValueError('three seed product shape')
    produced = [v for v in triples.values() if isinstance(v, dict) and 'mean' in v]
    prefix = integrity['prefix_check']
    site = projection['site']
    targets = readings['step1a']['targets']
    incoming, combined = {}, {}
    for b in SEEDS:
        target = targets[str(b)]
        ordinary, noise = target['ordinary'], target['eps']
        for a in SEEDS:
            if a == b:
                continue
            incoming[f'{a}->{b}'] = {
                'ordinary': branch(a in passers and b in passers, f'Q_{a}' in ordinary),
                **{eps: branch(a in passers and b in passers, f"Q'_{a}" in noise[eps]) for eps in ('0.01', '0.1')}}
        products = {'T': ordinary['T'], 'S': noise['0.1']['S']}
        for eps in ('0.01', '0.1'):
            for key in ('Tprime', 'Sprime'):
                products[f'{key}|{eps}'] = noise[eps][key]
        combined[str(b)] = {k: dict(branch(len(passers) == 3, 'point' in v and 'reason' not in v),
                                    defined=v.get('point') is not None) for k, v in products.items()}
    return {
        'item11': {key: branch(key in pair_keys, bool(actual.get(key))) for key in sorted(all_pairs)},
        'step1a_prefix': {key: branch(key in directions, key in prefix)
                         for key in sorted(f'{a}->{b}' for a, b in permutations(SEEDS, 2))},
        'pooled_W_identity': branch(len(passers) >= 2, readings.get('W1_eq_W2_plus_W4') is not None),
        'three_seed_mean_table': dict(branch(len(passers) == 3, bool(produced)), rows=len(produced),
                                      defined_rows=sum(v['mean'] is not None for v in produced)),
        'projection_site': dict(branch(len(passers) >= 2, site.get('mean') is not None),
                                registered_reading_emitted=site.get('tier') is not None),
        'step1a_incoming': incoming,
        'step1a_combined': combined,
    }


def residual(value, unit, tolerance, zero=False):
    checked = {'unit': unit, 'tolerance': tolerance}
    if zero:
        return dict(checked, status='measured_zero_check', is_zero=value == 0)
    return dict(checked, status='measured', value=value)


def residuals(raw, coverage):
    result = {}
    for label, values in raw.items():
        if label.endswith('_cl168'):
            block = {}
            for k, v in values.items():
                if isinstance(v, dict):
                    block[k] = {f: residual(n, 'mm', 1e-9, zero=f in FIELDS168) for f, n in v.items()}
                else:
                    rho = k.startswith('3|')
                    block[k] = residual(v, 'dimensionless' if rho else 'mm', 1e-12 if rho else 1e-9)
            result[label] = block
        elif label.endswith('_cl176'):
            result[label] = {k: residual(v, 'dimensionless' if k == 'max_abs_dR2_vs_B7' else 'mm', 1e-9)
                             for k, v in values.items()}
        else:
            result[label] = {k: residual(v, 'dimensionless' if k == 'max_abs_ratio_diff' else 'mm', 1e-9)
                             for k, v in values.items()}
    for label, b in coverage['step1a_prefix'].items():
        if not b['observed']:
            result[label] = {'status': b['status']}
    if not coverage['pooled_W_identity']['observed']:
        result['W1_eq_W2_plus_W4'] = {'status': coverage['pooled_W_identity']['status']}
    for key, unit, limit in (
            ('statistics_core', 'mm', 1e-9),
            ('scorer_decomposition', 'mm', 1e-6), ('scorer_T6', 'mm', 1e-6),
            ('probability_sum', 'dimensionless', 1e-6)):
        result[key] = {'status': 'unavailable_measured_residual', 'unit': unit,
                       'tolerance': limit, 'completed_without_stop': True}
    return result


def self_reconciliations(root, raw, report):
    """Read only bounded differences from the already verified CL168 checks."""
    for label in raw:
        if not label.endswith('_cl168'):
            continue
        rec = read(root / 'pair' / label / 'RUN_CHECKS.json')['reconciliation']
        for k, v in rec.items():
            if not k.startswith('2|'):
                continue
            block = {'transfer_vs_headroom': residual(checked(abs(v['transfer_mean'] - v['H_bar'])), 'mm', 1e-9)}
            if v.get('self_ratio') == 'not applicable':
                block['self_ratio_vs_one'] = {'status': 'not_applicable_zero_headroom'}
            else:
                block['self_ratio_vs_one'] = residual(checked(abs(v['ratio'] - 1.0)), 'dimensionless', 1e-9)
            report[label][k] = block


def review(root, control_path, pin, sample_dir):
    if sha(control_path) != pin:
        raise ValueError('receipt digest')
    record = read(control_path)
    if sample_dir.resolve() != sample_dir or sample_dir == root or root in sample_dir.parents:
        raise ValueError('RSS sample directory must be canonical and external')
    phases = record['phases']
    if tuple(p['phase'] for p in phases) != PHASES:
        raise ValueError('RSS phase order')
    memories = {}
    for phase in phases:
        which = phase['phase']
        sample = sample_dir / f'RSS_{which}.jsonl'
        if sample.resolve() != sample:
            raise ValueError('RSS sample alias')
        memories[which] = memory_summary(phase, sample, record['rss_sample_interval_seconds'])
    legacy = dict(record, phases=[dict(p, max_rss_kib=p['wait4_maxrss_kib']) for p in phases])
    base = check_base(root, legacy)
    joint = Path('joint')
    required = [root / joint / name for name in ('READINGS.json', 'INTEGRITY.json', 'PROJECTION_SIGN.json')]
    products = manifest(root, joint)
    if not all(p in products for p in required):
        raise ValueError('missing joint coverage product binding')
    readings, integrity, projection = map(read, required)
    coverage = branch_coverage(base['passers'], readings, integrity, projection)
    incomplete = {'eligible_product_missing', 'unexpected_product'}
    statuses = [b['status'] for family in ('item11', 'step1a_prefix') for b in coverage[family].values()]
    statuses.extend(coverage[k]['status'] for k in ('pooled_W_identity', 'three_seed_mean_table', 'projection_site'))
    for family in ('step1a_incoming', 'step1a_combined'):
        statuses.extend(b['status'] for targets in coverage[family].values() for b in targets.values())
    numerical = residuals(base['stored_checks'], coverage)
    self_reconciliations(root, base['stored_checks'], numerical)
    return {'status': 'coverage_evidence_incomplete' if incomplete.intersection(statuses) else 'pass',
            'census': base['census'], 'passers': base['passers'], 'joint_wording': base['joint_wording'],
            'manifest_mismatches': base['manifest_mismatches'], 'rss_by_phase': memories,
            'observed_wrappers': {k: sum(label.endswith(k) for label in base['stored_checks'])
                                  for k in ('_cl168', '_cl176')},
            'branch_coverage': coverage, 'residual_checks': numerical}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    p.add_argument('receipt', type=Path)
    p.add_argument('sha256')
    p.add_argument('samples', type=Path)
    a = p.parse_args()
    out = review(a.root, a.receipt, a.sha256, a.samples)
    print(json.dumps(out, sort_keys=True))
    raise SystemExit(0 if out['status'] == 'pass' else 1)
