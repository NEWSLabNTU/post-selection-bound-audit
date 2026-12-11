"""Compare token-keyed shared feasible swaps, with distinct native baselines."""
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr, kendalltau
from .common import write, write_csv, read
from .panel import panel, require_alignment
from .gains import verified_gain


def token_gains(g):
    return {(str(o), str(i)): float(g['D'][r, col]) for r, o in enumerate(g['out_tokens'])
            for col, i in enumerate(g['in_tokens'])}


def overlap(a, b):
    union = a | b
    return dict(intersection=len(a & b), union=len(union), jaccard=len(a & b) / len(union) if union else None,
                SF_count=len(a), WF_count=len(b))


def oracle_tokens(actions, eps):
    if not actions or max(actions.values()) <= eps:
        return set(), set()
    best = max(actions.values())
    tied = {key for key, value in actions.items() if abs(value - best) <= eps}
    return {a[0] for a in tied}, {a[1] for a in tied}


def analyze(c):
    p = panel(c)
    alignment = require_alignment(c)
    matched = set(alignment['relevance_same_membership_scenes'])
    rows, full = [], []
    eps = c['training']['epsilon_m']
    threshold = c['relevance']['large_headroom_m']
    for entry in p['entries']:
        sid = entry['scene_id']
        gs, gw = verified_gain(c, 'SF', sid), verified_gain(c, 'WF', sid)
        a, b = token_gains(gs), token_gains(gw)
        keys = sorted(a.keys() & b.keys())
        va, vb = np.asarray([a[k] for k in keys]), np.asarray([b[k] for k in keys])
        defined = len(keys) >= 2 and np.ptp(va) > 0 and np.ptp(vb) > 0
        rho = float(spearmanr(va, vb).statistic) if defined else None
        tau = float(kendalltau(va, vb).statistic) if defined else None
        beneficial = overlap({k for k in keys if a[k] > eps}, {k for k in keys if b[k] > eps})
        tops = {}
        for q in c['relevance']['top_percent']:
            count = max(1, int(np.ceil(len(keys) * q / 100))) if keys else 0
            sa = set(sorted(keys, key=lambda k: (-a[k], k))[:count])
            sb = set(sorted(keys, key=lambda k: (-b[k], k))[:count])
            tops[str(q)] = overlap(sa, sb)
        oa, ia = oracle_tokens(a, eps)
        ob, ib = oracle_tokens(b, eps)
        osa, isa = oracle_tokens({k: a[k] for k in keys}, eps)
        osb, isb = oracle_tokens({k: b[k] for k in keys}, eps)
        ha, hb = float(gs['G1']), float(gw['G1'])
        category = 'both' if ha >= threshold and hb >= threshold else 'SF_only' if ha >= threshold else 'WF_only' if hb >= threshold else 'neither'
        row = dict(scene_id=sid, same_candidate_membership=sid in matched,
                   analysis_scope='primary_same_membership' if sid in matched else 'supplement_shared_feasible_intersection',
                   shared_feasible_swaps=len(keys), SF_swaps=len(a), WF_swaps=len(b),
                   spearman=rho, kendall=tau, correlation_status='defined' if defined else 'empty_or_constant',
                   beneficial_jaccard=beneficial['jaccard'],
                   full_domain_oracle_incoming_jaccard=overlap(ia, ib)['jaccard'],
                   full_domain_oracle_outgoing_jaccard=overlap(oa, ob)['jaccard'],
                   shared_domain_oracle_incoming_jaccard=overlap(isa, isb)['jaccard'],
                   shared_domain_oracle_outgoing_jaccard=overlap(osa, osb)['jaccard'],
                   SF_G1=ha, WF_G1=hb, headroom_category=category)
        for q, stat in tops.items():
            row['top_' + q + '_pct_action_jaccard'] = stat['jaccard']
        rows.append(row)
        full.append(dict(**row, beneficial=beneficial, top_overlap=tops,
                         SF_oracle_incoming=sorted(ia), WF_oracle_incoming=sorted(ib),
                         SF_oracle_outgoing=sorted(oa), WF_oracle_outgoing=sorted(ob)))
    write_csv(Path(c['run_root']) / 'tables/relevance_per_scene.csv', rows)
    write_csv(Path(c['run_root']) / 'tables/relevance_primary94.csv', [r for r in rows if r['scene_id'] in matched])
    write(Path(c['run_root']) / 'tables/relevance.json', dict(contract=p['contract'], scenes=full,
          large_headroom_threshold_m=threshold, top_q_ties='token-lexicographic deterministic',
          primary_scenes=len(matched), supplemental_scenes=len(rows)-len(matched),
          primary_defined_spearman_mean=float(np.mean([r['spearman'] for r in rows if r['scene_id'] in matched and r['spearman'] is not None])),
          interpretation='Primary94 matched-membership scenes; all100 shared-feasible intersections supplementary. Native encoding andK differ; association does not establish causal universality.',
          categories={key: [r['scene_id'] for r in rows if r['headroom_category'] == key]
                      for key in ('both', 'SF_only', 'WF_only', 'neither')}))
