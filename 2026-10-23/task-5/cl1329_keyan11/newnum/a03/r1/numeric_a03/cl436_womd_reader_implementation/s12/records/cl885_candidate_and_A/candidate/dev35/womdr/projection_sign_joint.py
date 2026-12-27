"""S1 cross-seed reading without labels (registration v0.10 sections 2-6; spec amendment 01, rows 282-285).

Reads each seed's PROJECTION_SIGN.json through that seed's digest manifest. Interpretable seeds are the passers of the
host usability gate (spec v0.3 row 007 and line 59; an NA gate is a fail). Means, tier and intervals come from the frozen
cl485_core. Wording is cut out of the bound registration bytes at run time. Never raises to the host.
"""
import os
import re

import numpy as np

from . import projection_bindings as PB
from .common import SEEDS, Stop, check_sha, ids_digest, utf8_key
from .projection_sign import ANALYSIS, CELL_KEYS, _blank, category_of, load_core
from .writers import _LABEL, _clean

REASON = {0: 'no seed passed the usability gate',
          1: "one seed passed the usability gate; only that seed's values are reported and no reading is made",
          'failed': 'this analysis failed for an interpretable seed; pending a ruling, no second read',
          'no_loss': 'an interpretable seed has no action with D < −1 mm',
          'small': 'values covered by the small-cell rule are suppressed'}
TIERS = ('L>=0.80', '0.50<=L<0.80', 'L<0.50')             # cl485_core.tier's labels
TIER_CELLS = ('L ≥ 0.80', '0.50 ≤ L < 0.80', 'L < 0.50')  # first column of the registration's reading table


def _one(pattern, text):
    found = re.findall(pattern, text, re.M)
    if len(found) != 1:
        raise Stop('frozen_literal', 'projection-sign wording')
    return found[0]


def wording():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), PB.DOCS['addendum'][0])
    check_sha(path, PB.DOCS['addendum'][1], 'projection-sign addendum')
    with open(path, encoding='utf-8') as f:
        t = f.read()
    clauses = _one(r'\{(reached 0\.80 / [^}]*)\}', t).split(' / ')
    if len(clauses) != 3:
        raise Stop('frozen_literal', 'sentence B clauses')
    return {'reading': {k: _one(r'^\| %s \| (.*) \|$' % re.escape(c), t) for k, c in zip(TIERS, TIER_CELLS)},
            'clause': dict(zip(TIERS, clauses)),
            'qualifier': _one(r'the reading carries "([^"]*)"', t),
            'two': _one(r'showing combined results carries "([^"]*)"', t),
            'archived': _one(r'Failed seeds are printed as "([^"]*)"', t),
            'disclosure': _one(r'^## 6 Disclosure[^\n]*\n\n"(.*)"$', t)}


def marked_cell(mean, companion, name):
    """(cell, its fields) in the site means for one marker of `suppressed`: amendment 01, section 3. A count of supporting
    scenes is not a field of the cell."""
    kind, *at = name.split('/')
    if kind == 'point':
        if at[0] == 'donor':
            fields = {'gain': ('gain_sign_counts',), 'loss': ('loss_sign_counts',), 'TV': ('delta', 'TV')}[at[2]]
            return mean['donor'][at[1]], fields
        if len(at) == 2:
            return (mean['primary'] if at[0] == 'primary' else mean['variants'][at[0]]), CELL_KEYS[at[1]]
        if at[0] in ('band_D_mm', 'B_mm', 'gain_side'):
            return mean[at[0]], list(mean[at[0]])
        return mean, {'zero_counts': ('g_zero', 'zero_error_time_pairs'),
                      'max_bound_violation_mm': ('max_bound_violation_mm',)}[at[0]]
    if kind == 'companion':
        cell = companion[at[0]][at[1]]
        if len(at) == 2:
            return cell, ('actions', 'windows', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion')
        if at[2] != 'sign':
            return cell[at[2]], [k for k in cell[at[2]] if k != 'n']
        cell = cell['sign'][at[3]][at[4]]
        if len(at) == 5:
            return cell, ('actions',)
        return cell[at[5]], (('donor',) if at[6:] == ['donor'] else ('hit', 'majority'))
    raise Stop('projection_identity', 'suppression marker')


def failure_category(P, seed):
    """A seed without the main file: the bounded category of its failure record, if it left one."""
    if 'seed/%d/PROJECTION_SIGN_FAILURE.json' % seed not in P.sums[seed]:
        return 'seed_record_absent'
    try:
        why = P.json(seed, 'PROJECTION_SIGN_FAILURE.json')['failure']['category']
        bounded = _LABEL.fullmatch(why) or re.fullmatch(r'unexpected_[A-Za-z][A-Za-z0-9_]{0,39}', why)
        return why if bounded else 'unexpected_failure'
    except Exception as e:
        return category_of(e)


def load_seed(P, seed, final):
    if 'seed/%d/PROJECTION_SIGN.json' % seed not in P.sums[seed]:
        return None, failure_category(P, seed)
    try:
        doc = P.json(seed, 'PROJECTION_SIGN.json')
        if doc.get('status') != 'complete':
            return None, (doc.get('failure') or {}).get('category') or 'unexpected_failure'
        ds = doc['donor_sequence']
        if not (ds['equal'] is True and ds['item12_sha256'] and ds['item12_sha256'] == ds['hook_sha256']):
            return None, 'donor_sequence_mismatch'
        if doc['seed'] != seed or doc['bindings'] != _clean(PB.product_bindings()) or \
                doc['order_sha256'] != ids_digest(final) or \
                doc['bootstrap_order_sha256'] != ids_digest(sorted(final, key=utf8_key)):
            return None, 'projection_identity'
        return doc, None
    except Exception as e:
        return None, category_of(e)


def build(K, words, final, passers, loaded):
    passers = [s for s in SEEDS if s in passers]                                     # registered order
    n = len(passers)
    seeds, status = {}, {}
    for s in SEEDS:
        doc, why = loaded[s]
        status[str(s)] = {'status': 'complete' if doc else 'failed', 'category': why}
        if s not in passers:
            seeds[str(s)] = {'status': words['archived']}                            # no values
        elif doc is None:
            seeds[str(s)] = {'status': 'failed', 'category': why}
        else:
            seeds[str(s)] = dict({k: doc[k] for k in ('point', 'companion', 'intervals', 'support', 'suppressed',
                                                      'donor_sequence')}, status='interpreted')
    failed = any(loaded[s][0] is None for s in passers)
    label = words['two'] if n == 2 else None
    site = {'mean': None, 'companion_mean': None, 'intervals': None, 'K_seed_range': None, 'tier': None,
            'reading_text': None, 'sentence_B_clause': None, 'seed_qualifier': None, 'qualifier_text': None,
            'label': label, 'reason': REASON['failed'] if failed else REASON.get(n), 'suppressed': []}
    if n >= 2 and not failed:
        docs = [loaded[s][0] for s in passers]
        ids = sorted(final, key=utf8_key)
        boots = [(ids, np.array(d['replicates'], dtype=np.float64)) for d in docs]
        summary = K.site_summary([d['point'] for d in docs], boots)
        hidden = sorted(set().union(*[d['suppressed'] for d in docs]))
        ivs = summary['intervals']
        for name in K.METRICS:
            if 'intervals/' + name in hidden:
                ivs[name] = {'valid': None, 'na': None, 'interval': None, 'suppressed_small_cell': True}
            if label:
                ivs[name]['label'] = label
        mean, comp = summary['mean'], K.mean_tree([d['companion'] for d in docs])
        for name in hidden:                                     # row 282 and section 3, last row: also at zero support
            if not name.startswith('intervals/'):
                cell, fields = marked_cell(mean, comp, name)
                for key in fields:
                    cell[key] = _blank(cell[key], None)
        ks = [d['point']['primary']['K'] for d in docs]
        kr = {'min': min(ks), 'max': max(ks)} if all(v is not None for v in ks) else None
        if label:
            mean['label'] = label
            comp['label'] = label
            if kr:
                kr['label'] = label
        site.update(mean=mean, companion_mean=comp, intervals=ivs, K_seed_range=kr, suppressed=hidden,
                    windows_aligned=summary['windows_aligned'], tier=summary['tier'],
                    seed_qualifier=summary['seed_qualifier'])
        if summary['tier'] is None:
            site['reason'] = REASON['no_loss'] if any(d['support']['primary_L'] == 0 for d in docs) else REASON['small']
        else:
            site.update(reading_text=words['reading'][summary['tier']],
                        sentence_B_clause=words['clause'][summary['tier']],
                        qualifier_text=words['qualifier'] if summary['seed_qualifier'] else None)
    return {'analysis': ANALYSIS, 'status': 'failed' if failed else 'complete',
            'gates': {str(s): s in passers for s in SEEDS}, 'passing': passers, 'n_passing': n,
            'analysis_status': status, 'seeds': seeds, 'site': site, 'disclosure': words['disclosure'],
            'final_list_sha256': ids_digest(final), 'bindings': PB.product_bindings()}


def run(W, P, final, passers):
    """Called after the host's registered joint outputs, before the joint manifest. Never raises."""
    stage = 'prepare'
    try:
        K, words = load_core(), wording()
        stage = 'inputs'
        loaded = {s: load_seed(P, s, final) for s in SEEDS}
        stage = 'reading'
        doc = build(K, words, list(final), list(passers), loaded)
        stage = 'write'
        W.json('joint/PROJECTION_SIGN.json', doc, 'GKL')
        return
    except Exception as e:
        fail = {'analysis': ANALYSIS, 'status': 'failed', 'failure': {'stage': stage, 'category': category_of(e)}}
    try:
        W.json('joint/PROJECTION_SIGN_FAILURE.json', fail, 'GK')
    except Exception:
        pass
