"""Original contrasts and theta1–theta4, plus the two signed descriptive CG rows."""

from collections import defaultdict
from math import fsum, isfinite, sqrt

from scipy.stats import t

from . import day_bands as day


CONTRASTS = {
    'N6-C-med': ('C-med', 'N6'), 'S-N6': ('N6', 'S'), 'S-C-med': ('C-med', 'S'),
    'N6-W-N6-system': ('W-N6-system', 'N6'), 'N6-W-N6-recording': ('W-N6-recording', 'N6'),
    'S-W-S-system': ('W-S-system', 'S'), 'S-W-S-recording': ('W-S-recording', 'S'), 'S-A-S': ('A-S', 'S'),
    'N6-M1': ('M1', 'N6'), 'M2-C-med': ('C-med', 'M2'),
    'N6-allocation': ('W-N6-system', 'W-N6-recording'), 'S-allocation': ('W-S-system', 'W-S-recording'),
    'S-CG(F0)': ('CG(F0)', 'S'), 'S-CG_S': ('CG_S', 'S'),
}
CG_ROWS = ('S-CG(F0)', 'S-CG_S')
ORIGINAL = tuple(name for name in CONTRASTS if name not in CG_ROWS)
THETA = ('theta1', 'theta2', 'theta3', 'theta4')
# Delta is supplied from the frozen WF reference.
PRIMARY_AND_INCREMENT = ('N6-C-med', 'S-N6', 'S-C-med')
ZERO_ONLY = ('N6-W-N6-system', 'N6-W-N6-recording', 'S-W-S-system', 'S-W-S-recording', 'S-A-S',
             'N6-M1', 'N6-allocation', 'S-allocation', 'S-CG(F0)', 'S-CG_S')


def loss(labels, action):
    value = labels[action]
    if not isinstance(value, (int, float)) or not isfinite(value):
        raise day.IntegrityError('required action loss is non-finite')
    return value


def mean(values):
    return fsum(values) / len(values)


def arm_loss(row, labels, name):
    if name in ('CG(F0)', 'CG_S'):
        return loss(labels, name)
    if name == 'A-S':
        if not row['s_acted']:
            return loss(labels, row['arms']['C-med'])
        menu = row['s_menu']
        if not menu or len(menu) != len(set(menu)) or row['arms']['S'] not in menu:
            raise day.IntegrityError('invalid sealed S menu or chosen action')
        return mean([loss(labels, action) for action in menu])
    return loss(labels, row['arms'][name])


def theta_contribution(row, labels, name):
    if name in ('theta1', 'theta2'):
        selection = row['p_del']
        if selection is None:
            return 0.0
        selected = loss(labels, selection['action'])
        if name == 'theta1':
            return loss(labels, row['arms']['S0']) - selected
        menu = selection['menu']
        if len(menu) != 31 or len(set(menu)) != 31 or selection['action'] not in menu:
            raise day.IntegrityError('invalid sealed P_del menu')
        return mean([loss(labels, candidate) for candidate in menu]) - selected
    selection = row['g_direct']
    if selection is None:
        return 0.0
    selected = loss(labels, selection['action'])
    if name == 'theta4':
        return loss(labels, selection['deletion']) - selected
    menu = selection['same_slot_swaps']
    if not menu or len(menu) != len(set(menu)) or selection['action'] not in menu:
        raise day.IntegrityError('invalid sealed same-slot G_direct menu')
    return mean([loss(labels, candidate) for candidate in menu]) - selected


def daily(rows, labels, name):
    """Form window, recording and day means on the unchanged eligible population."""
    if name in rows['missing_theta']:
        return None
    if name in CONTRASTS and any(arm in rows['unavailable'] for arm in CONTRASTS[name]):
        return None
    grouped = defaultdict(lambda: defaultdict(list))
    metadata = {}
    seen = set()
    record_day = {}
    for row in rows['windows']:
        k = row['key']
        identity = (row['city'], row['vehicle_day'])
        trip = (row['vehicle'], row['date'])
        rec = row['recording']
        if k in seen or metadata.setdefault(identity, trip) != trip or record_day.setdefault(rec, identity) != identity:
            raise day.IntegrityError('duplicate window or inconsistent recording/day grouping')
        seen.add(k)
        entry = labels[k]
        if name in THETA:
            contribution = theta_contribution(row, entry, name)
        else:
            baseline, treatment = CONTRASTS[name]
            contribution = arm_loss(row, entry, baseline) - arm_loss(row, entry, treatment)
        grouped[identity][rec].append(contribution)
    return day.validated([day.Day(*identity, *metadata[identity], mean([mean(x) for x in recs.values()]))
                          for identity, recs in grouped.items()])


def cluster_component(residuals, groups):
    members = defaultdict(list)
    for residual, group in zip(residuals, groups):
        members[group].append(residual)
    count = len(members)
    if count < 2:
        return None
    n = len(residuals)
    return count / (count - 1) * fsum((fsum(part) / n) ** 2 for part in members.values())


def two_way(days, *, theta=False):
    if not days:
        return {'usable': False, 'reasons': ['effect undefined' if days is None else 'no evaluable days']}
    rows = day.validated(days)
    point = mean([row.value for row in rows])
    if not isfinite(point):
        return {'usable': False, 'reasons': ['non-finite point']}
    vehicles, dates = [row.vehicle for row in rows], [row.date for row in rows]
    if any(not group for group in (*vehicles, *dates)):
        return {'usable': False, 'reasons': ['missing vehicle or date']}
    df = min(len(set(vehicles)), len(set(dates))) - 1
    if df < 1:
        return {'usable': False, 'reasons': ['fewer than two effective vehicles or dates']}
    residuals = [row.value - point for row in rows]
    parts = [cluster_component(residuals, groups) for groups in (vehicles, dates, day.signature(rows))]
    if any(part is None or not isfinite(part) or part < 0 for part in parts):
        return {'usable': False, 'reasons': ['missing, non-finite or negative corrected variance component']}
    variance = parts[0] + parts[1] - parts[2]
    fallback = variance <= 0
    if fallback:
        variance = max(parts)
    common = {'df': df, 'components': parts, 'fallback': fallback}
    if variance <= 0 and not theta:
        return {**common, 'usable': False, 'reasons': ['maximum corrected variance component is nonpositive']}
    se = sqrt(variance)
    width = float(t.ppf(.99375, df)) * se
    return {**common, 'usable': True, 'low': point - width, 'high': point + width, 'se': se, 'reasons': [],
            'frozen_zero_width': fallback and variance == 0}


O12 = {
    'N6-M1': 'Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.',
    'M2-C-med': "M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.",
}
ZERO_WIDTH = ('The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero '
              'variation. Its width does not establish 98.75% coverage.')


def positions(reference, day_band, cluster_band):
    def locate(band):
        return 'below' if reference < band['low'] else 'above' if reference > band['high'] else 'inside'
    p, q = locate(day_band), locate(cluster_band)
    if p == q:
        return ('iii' if p == 'inside' else 'i'), p
    if q == 'inside':
        return 'ii', p
    if p == 'inside':
        return 'iv', q
    raise day.IntegrityError('bands do not enclose a common point')


def presentation(name, point, day_band, cluster, refs, integrity=None):
    note = O12.get(name)
    if name == 'S-CG(F0)':
        note = 'Supplementary comparison, CG(F0) ADE minus S ADE, positive favors S.'
    elif name == 'S-CG_S':
        note = 'Matched-parameter diagnostic only, CG_S ADE minus S ADE, positive favors S.'
    result = {'point': point, 'day': day_band, 'cluster': cluster, 'note': note, 'interpretation': [],
              'status': 'integrity_error' if integrity else 'defined' if point is not None else 'unavailable',
              'integrity_error': integrity, 'band_label': 'nominal 98.75%'}
    if name in CONTRASTS:
        result['band_label'] += ', unvalidated for this contrast'
    if cluster.get('frozen_zero_width'):
        result['cluster_fallback_note'] = ZERO_WIDTH
    if point is None:
        return result
    if day_band['usable'] != cluster['usable']:
        ok, missing = ('day-resampling', 'cluster') if day_band['usable'] else ('cluster', 'day-resampling')
        reason = '; '.join((cluster if day_band['usable'] else day_band)['reasons'])
        result['band_label'] = 'single nominal 98.75% band; paired reading unavailable'
        result['single_band_note'] = f'Only the {ok} band could be computed ({missing} band unavailable because {reason}); no two-band reading is made.'
        result['single_band_limit'] = ('this band assumes independent vehicle-days' if day_band['usable']
                                       else 'this band alone does not support a directional statement')
        return result
    if not day_band['usable']:
        return result
    for ref in refs:
        case, pos = positions(ref, day_band, cluster)
        label = 'Zero' if ref == 0 else 'Δ'
        messages = {
            'i': f'{label} lies {pos} both bands.',
            'ii': f'{label} lies outside the day-resampling band only; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {label.lower()}.',
            'iii': f'{label} lies inside both bands.',
            'iv': f'{label} lies outside the cluster band only; this does not strengthen the description.',
        }
        detail = {'reference': ref, 'strictly_above_reference': point > ref, 'case': case, 'text': messages[case]}
        if name == 'N6-M1':
            if case == 'i':
                sign = 'lower' if pos == 'below' else 'higher'
                detail['registered_sentence'] = ("With action windows and step magnitudes held at N6's, the principal-axis step "
                                                  f'had {sign} error than the full predicted-residual direction by {abs(point):.3f} mm '
                                                  'on these recordings under both dependence treatments.')
            else:
                detail['registered_sentence'] = f'The direction of N6 − M1 is unresolved ({point:+.3f} mm)'
        if name in THETA and case == 'iv':
            detail.update(cluster_se=cluster['se'], day_se=day_band['se'],
                          lower_cluster_se=cluster['se'] < day_band['se'])
            if detail['lower_cluster_se']:
                detail['text'] = '在双向聚类带之外、登记的带之内：两条如实并列，写明这是双向聚类方差小于日级方差的情况，不据此加强结论。'
            else:
                detail['wording_deviation'] = '带位置不能推出聚类标准误小于日级标准误。'
        result['interpretation'].append(detail)
    return result


def analyze(prelabel, labels, stat, theta_references, *, delta_wf):
    prepared, errors = {}, {}
    for name in (*CONTRASTS, *THETA):
        series = prepared[name] = {}
        for system in day.SYSTEMS:
            try:
                series[system] = daily(prelabel[system], labels[system], name)
            except (day.IntegrityError, KeyError) as exc:
                series[system] = None
                errors[name, system] = str(exc)
        try:
            series['average'] = day.shared_mean([series[system] for system in day.SYSTEMS])
            if any((name, system) in errors for system in day.SYSTEMS):
                errors[name, 'average'] = 'dependent system has an integrity error'
        except day.IntegrityError as exc:
            series['average'] = None
            errors[name, 'average'] = str(exc)
    bundles = day.allocate((rows for name in ORIGINAL for rows in prepared[name].values()), stat)
    cg_bundles = day.allocate((rows for name in CG_ROWS for rows in prepared[name].values()), stat, cg=True)
    tables = {}
    for name, series in prepared.items():
        entries = tables[name] = {}
        theta = name in THETA
        references = theta_references[name] if theta else (0., delta_wf) if name in PRIMARY_AND_INCREMENT else (0.,) if name in ZERO_ONLY else ()
        for system, days in series.items():
            sig = day.signature(days) if days else ()
            draws = cg_bundles if name in CG_ROWS else bundles
            day_result = day.call(days, stat, draws.get(sig), theta=theta)
            cluster = two_way(days, theta=theta)
            point = mean([row.value for row in days]) if days else None
            entries[system] = presentation(name, point, day_result, cluster, references, errors.get((name, system)))
    fallbacks = {family: {'positive': sum(r['cluster'].get('fallback', False) and r['cluster']['usable'] and not r['cluster'].get('frozen_zero_width', False)
                                          for name in names for r in tables[name].values()),
                          'zero_width': sum(r['cluster'].get('frozen_zero_width', False) for name in names for r in tables[name].values())}
                 for family, names in (('theta', THETA), ('additional', ORIGINAL), ('cg', CG_ROWS))}
    return {'tables': tables, 'bundles': [{'signature': sig, 'sha256': bound.bundle.sha256} for sig, bound in bundles.items()],
            'cg_stream': {'generator': 'PCG64', 'seed': day.SEED, 'jump': 1},
            'cg_bundles': [{'signature': sig, 'sha256': bound.bundle.sha256} for sig, bound in cg_bundles.items()],
            'cluster_fallbacks': fallbacks}
