"""Summarize rehearsal administrative and recorded numerical checks on the run host."""
import argparse
from itertools import combinations, permutations
import json
import math
from pathlib import Path
import re

from build_a_release import sha

SEEDS = (20261006, 20261007, 20261008)
PHASES = tuple(map(str, SEEDS)) + ('joint',)
FIELDS168 = ('max_abs_D_minus_J0_minus_J_mm', 'max_abs_dH_vs_windows_csv_mm',
             'max_abs_dJS0_vs_windows_csv_mm', 'max_abs_dHdel_vs_windows_csv_max_G_del_mm')
FIELDS176 = ('max_abs_dH', 'identity', 'max_abs_dR2_vs_B7')


def read(p):
    return json.loads(p.read_bytes())


def checked(value, tolerance=1e-9):
    if type(value) not in (float, int) or not math.isfinite(value) or not 0 <= value <= tolerance:
        raise ValueError('numerical check')
    return value


def manifest(root, folder, relative=False):
    p = root / folder / 'SHA256SUMS.txt'
    rows = {}
    for line in p.read_text(encoding='utf-8').splitlines():
        h, name = line.split('  ', 1)
        r = Path(name)
        if r.is_absolute() or '..' in r.parts or (relative and len(r.parts) != 1):
            raise ValueError('manifest path')
        leaf = (root / folder if relative else root) / r
        if (not re.fullmatch('[0-9a-f]{64}', h) or leaf.resolve() != leaf or
                leaf in rows or sha(leaf) != h):
            raise ValueError('manifest mismatch')
        rows[leaf] = h
    if not rows:
        raise ValueError('empty manifest')
    return rows


def covered(passers):
    pairs = len(passers) * (len(passers) - 1) // 2
    return {'ordinary_cl168': 3, 'ordinary_cl176': 3, 'n2_cl168': 6, 'item11_pairs': pairs,
            'step1a_oriented_prefixes': 2 * pairs, 'pooled_readings': len(passers) >= 2,
            's1_site_eligible': len(passers) >= 2, 'three_seed_branch': len(passers) == 3}


def check(root, control):
    if control['purpose'] != 'CL436-A':
        raise ValueError('rehearsal control receipt purpose')
    phases = control['phases']
    if tuple(p['phase'] for p in phases) != PHASES or any(
            p['exit_code'] != 0 or p['max_rss_kib'] <= 0 or p['import_check'] != 'pass' or p['t3'] != 'pass'
            or p['staged_inputs'] != 'pass' or p['state'] != 'complete' for p in phases):
        raise ValueError('four complete phases and external observations required')
    if control['context_full_length_mismatches'] != 0 or (root / 'run/STOP.json').exists():
        raise ValueError('context or stop')
    expected = control['census']
    if expected != {'prenative': 5867, 'cached': 5858, 'native_failures': 9, 'C': 5858, 'F': 9,
                    'C_plus_F': 5867, 'cap': 58, 'cap_pass': True, 'n': 5858}:
        raise ValueError('registered A census')
    passers = []
    records = read(root / 'run/STATUS.json')['seeds']
    for seed in SEEDS:
        s = str(seed)
        folder = Path('seed') / s
        products = manifest(root, folder)
        if records[s]['state'] != 'complete' or sha(root / folder / 'SHA256SUMS.txt') != records[s]['products_sha256']:
            raise ValueError('seed state manifest binding')
        status = read(root / folder / 'INPUT_STATUS.json')
        bound = status['boundary']
        if (status['state'] != 'complete' or status['seed'] != seed or type(status['gate_pass']) is not bool or
                bound['synthetic_scans'] != {s: 1} or any(bound[k] != 0 for k in (
                    'real_constructed', 'real_lookups', 'real_annotation_lookups'))):
            raise ValueError('seed or provider boundary')
        access = (root / 'run' / f'ACCESS_{s}.jsonl').read_text(encoding='utf-8').splitlines()
        if (len(access) != 1 or (event := json.loads(access[0]))['seed'] != seed or event['attempt'] != 1
                or event['source_identity'] != {'provider': 'synthetic', 'sha256': control['adapter_sha256']}):
            raise ValueError('shared adapter access record')
        final = read(root / folder / 'FINAL_IDS.json')['census']
        if any(final[k] != v for k, v in expected.items()) or status['n'] != expected['cached']:
            raise ValueError('seed census')
        proj = root / folder / 'PROJECTION_SIGN.json'
        if proj not in products or read(proj)['status'] != 'complete':
            raise ValueError('seed S1 status')
        if status['gate_pass']:
            passers.append(seed)
    products = manifest(root, Path('joint'))
    if not (root / 'joint/DONE').is_file():
        raise ValueError('joint completion marker')
    projection = root / 'joint/PROJECTION_SIGN.json'
    doc = read(projection)
    if projection not in products or doc['status'] != 'complete' or doc['passing'] != passers:
        raise ValueError('joint S1 or gate evidence')
    site = doc['site']
    if site.get('tier') is not None:
        wording = control['joint_wording'][site['tier']]
        for key in ('reading_text', 'sentence_B_clause', 'qualifier_text'):
            if site.get(key) != (None if key == 'qualifier_text' and not site.get('seed_qualifier') else wording[key]):
                raise ValueError('joint wording')
    elif site.get('reading_text') is not None or site.get('sentence_B_clause') is not None:
        raise ValueError('joint unclassified wording')
    if doc['disclosure'] != control['joint_disclosure']:
        raise ValueError('joint disclosure wording')
    integrity = read(root / 'joint/INTEGRITY.json')
    if integrity['integrity_stop'] or integrity['original_implicated']:
        raise ValueError('joint integrity disposition')
    prefix = integrity['prefix_check']
    if set(prefix) != {f'{a}->{b}' for a, b in permutations(passers, 2)}:
        raise ValueError('prefix coverage')
    residuals = {}
    for label, record in prefix.items():
        if record['defined_state_equal'] is not True or record['draws'] != 2000:
            raise ValueError('step 1a prefix')
        residuals[label] = {k: checked(record[k]) for k in ('max_abs_ratio_diff', 'max_abs_numerator_diff')}
    reading = read(root / 'joint/READINGS.json').get('W1_eq_W2_plus_W4')
    if (reading is not None) != (len(passers) >= 2):
        raise ValueError('pooled coverage')
    if reading is not None:
        if reading['pass'] is not True:
            raise ValueError('pooled identity')
        residuals['W1_eq_W2_plus_W4'] = {k: checked(reading[k])
                                          for k in ('scene_max_abs_mm', 'point_abs_mm', 'draw_max_abs_mm')}
    wrappers = [(f'{a}_{b}_cl{kind}', kind) for a, b in combinations(SEEDS, 2) for kind in (168, 176)]
    wrappers += [(f'{s}_original_eps{i}_cl168', 168) for s in SEEDS for i in (0, 1)]
    for label, kind in wrappers:
        folder = Path('pair') / label
        if not (root / folder / 'DONE').is_file():
            raise ValueError('wrapper completion marker')
        checks = root / folder / 'RUN_CHECKS.json'
        if checks not in manifest(root, folder, relative=True):
            raise ValueError('wrapper check manifest')
        doc = read(checks)
        recon = doc['reconciliation']
        if recon['ok'] is not True:
            raise ValueError('wrapper reconciliation')
        c = doc['checks']
        if kind == 168:
            block = {k: {f: checked(v[f]) for f in FIELDS168} for k, v in c.items() if k.startswith('seed_')}
            if len(block) != 2:
                raise ValueError('CL168 source-role checks')
            for k, item in recon.items():
                if isinstance(item, dict) and 'abs_diff' in item:
                    block[k] = checked(item['abs_diff'])
                if isinstance(item, dict) and 'max_abs_rho_minus_1' in item:
                    block[k] = checked(item['max_abs_rho_minus_1'], 1e-12)
            residuals[label] = block
        else:
            if c['positive_ties'] != 0:
                raise ValueError('CL176 positive maximum tie')
            residuals[label] = {k: checked(c[k]) for k in FIELDS176} | {
                k: checked(recon[k]['abs_diff']) for k in ('five_term_sum_23', 'five_term_sum_32',
                                                           'five_term_sum_22', 'five_term_sum_33')}
    return {'status': 'pass', 'manifest_mismatches': 0, 'passers': passers, 'census': expected,
            'coverage': covered(passers), 'stored_checks': residuals,
            'unrecorded_actual_residuals': ('statistics_core', 'scorer_decomposition', 'scorer_T6',
                                           'probability_sum'),
            'joint_wording': 'matched', 'max_rss_kib': [p['max_rss_kib'] for p in phases]}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('run_root', type=Path)
    p.add_argument('control', type=Path)
    p.add_argument('sha256')
    a = p.parse_args()
    try:
        if sha(a.control) != a.sha256:
            raise ValueError('control digest')
        print(json.dumps(check(a.run_root, read(a.control)), sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(json.dumps({'status': 'refused', 'category': type(e).__name__}))
        raise SystemExit(1)
