"""29Q A04. Aggregate-only, one target cell per call. See HANDOFF_A04_29Q.md.
No loaders, history inputs, credentials, signatures, exports, or fitting.
Import the same route_h module instance used for offers and scope.
"""
from dataclasses import dataclass, replace
from copy import deepcopy
import json
from math import isfinite
import route_h as r

need = r.require
SUPPORT = r.SUPPORT
COARSE, FINE, STATES = r.COARSE, r.FINE, r.STATUS
TAGS = ('0-14', '15-31', '32+')
ACC, DIST = [1, 2, 3, 4], [2, 5, 10, 20]
Q = [0, 1, 5, 25, 50, 75, 95, 99, 100]
BANDS = ['[0,0.5)', '[0.5,5)', '[5,inf)', 'missing']
FIELDS = ('n', 'pool_x_status', 'speed_x_peak', 'speed_x_peak_ge')
TAIL = '.valid+q+speed_bins_share'
CORE = {'ordered', 'main_view', 'all_windows', 'full_pool', 'history_only'}
PROOFS = CORE | {'legal_basis', 'anchor_source'}


@dataclass(frozen=True)
class Result:
    # Logical aggregate groups, never window or batch identities.
    definitions: dict
    new: dict
    reuse: tuple
    pending: tuple
    missing: tuple
    unchecked_reuse: tuple
    gaps: tuple
    observed_status: object
    complete: bool


def keys(obj, names):
    need(type(obj) is dict and set(obj) == set(names), 'columns')


def decode(value):
    if type(value) is bytes:
        def unique(pairs):
            need(len(pairs) == len(dict(pairs)), 'duplicate')
            return dict(pairs)
        value = json.loads(value, object_pairs_hook=unique)
    need(type(value) is dict, 'document')
    return value


def count(n):
    need(type(n) is int and n >= 0, 'count')
    return n


def array(v, n=None):
    need(type(v) is list and (n is None or len(v) == n), 'axis')
    return v


def vector(v, n=4):
    for x in array(v, n):
        count(x)
    return v


def matrix(m, height, width):
    for v in array(m, height):
        vector(v, width)
    return m


def equal(a, b, reason):
    # Strict about scalar types, including booleans masquerading as counts.
    need(json.dumps(a, sort_keys=True, allow_nan=False) ==
         json.dumps(b, sort_keys=True, allow_nan=False), reason)


def header(s):
    dev = s.domain == 'nuPlan_dev'
    return dict(domain=s.domain, model=s.model, quantile_percent=Q, acc_ge=ACC,
                dist_le=DIST, speed_edges=[.5, 5.], near_lt=.05,
                status_order=['yes', 'no', 'unknown'],
                count_axis='actual' if dev else 'le14_15to31_gt31',
                distance_definition=dict(unit='m', cross_dataset_comparable=False,
                                         nearest_last=r.LAST[dev], nearest_min=r.MINIMUM[dev]))


def layout(s):
    return dict(domain=s.domain, model=s.model, unit='windows',
                pool='pre_truncation_non_ego', anchor_mps=BANDS, supports=list(STATES))


def group_names(dev):
    yield from SUPPORT
    if not dev:
        for axis in COARSE:
            for state in STATES[:2]:
                yield 'by_womd_count.' + axis + '.' + state


def project_base(s, obj):
    data, meta = decode(obj), header(s)
    dev = s.domain == 'nuPlan_dev'
    keys(data, set(meta) | set(SUPPORT) | (set() if dev else {'by_womd_count'}))
    equal({k:data[k] for k in meta}, meta, 'definitions')
    fields = {}
    for name in group_names(dev):
        coarse = name not in SUPPORT
        if coarse:
            _, axis, state = name.split('.')
            row = array(data['by_womd_count'], 3)[COARSE.index(axis)]
            keys(row, STATES[:2])
            group = row[state]
        else:
            group = data[name]
        keys(group, FIELDS + ('metrics',))
        keys(group['metrics'], r.METRICS)
        for key in FIELDS:
            fields[name+'.'+key] = group[key]
        for metric, value in group['metrics'].items():
            path = name+'.metrics.'+metric
            if coarse and metric == 'speed':
                keys(value, ('valid','missing','q','speed_bins_share','speed_bins_n'))
                fields['count.'+axis+'.'+state] = vector(value['speed_bins_n'], 3)+[value['missing']]
                fields[path+TAIL] = {k:value[k] for k in ('valid','q','speed_bins_share')}
            else:
                fields[path] = value
    return fields


def project_increment(s, obj):
    doc, meta = decode(obj), layout(s)
    dev = s.domain == 'nuPlan_dev'
    if not dev:
        meta['coarse_supports'] = list(STATES[2:])
    keys(doc, set(meta) | {'counts'})
    equal({k:doc[k] for k in meta}, meta, 'count-definitions')
    panels, fields = doc['counts'], {}
    if dev:
        keys(panels, ('actual',))
        for i, key in enumerate(STATES):
            fields['count.actual.'+key] = [[array(row,2)[0], array(row[1],4)[i]]
                                           for row in array(panels['actual'])]
    else:
        keys(panels, ('coarse_no_unknown', 'inside_gt31'))
        for group, labels, axes, states in (
            ('coarse_no_unknown', TAGS, COARSE, STATES[2:]),
            ('inside_gt31', FINE, FINE, STATES)):
            for pair, label, axis in zip(array(panels[group],3),labels,axes):
                tag, lines = array(pair,2)
                need(tag == label, 'count-axis')
                for key, line in zip(states,array(lines,len(states))):
                    fields['count.'+axis+'.'+key] = line
    return fields


def status_rows(rows, dev):
    result = {}
    prev = -1
    for row in array(rows, None if dev else 3):
        axis, yes, no, unknown = vector(row)
        need(axis > prev and (dev or axis == prev+1), 'pool-axis')
        need(not dev or sum(row[1:]) > 0, 'empty-axis')
        result[axis] = [yes,no,unknown]
        prev = axis
    return result


def fractions(vals, counts, valid):
    array(vals, len(counts))
    equal(vals, [n/valid if valid else None for n in counts], 'share')


def metric(name, obj, dev, size, split):
    is_speed = name == 'speed'
    near = name in ('nearest_min', 'nearest_last')
    grid = near or name in ('long_peak','brake','lateral_peak')
    cols = {'valid','q'}
    if not split:
        cols.add('missing')
    if grid:
        cols.update(('threshold_n','threshold_share'))
    if is_speed:
        cols.add('speed_bins_share')
        if not split:
            cols.add('speed_bins_n')
    if dev:
        cols.add('top1')
    keys(obj,cols)
    valid = count(obj['valid'])
    if size is not None:
        need(valid <= size, 'valid')
    if not split:
        missing = count(obj['missing'])
        need(size is None or valid+missing == size, 'denominator')
        if name == 'pool_count':
            need(missing == 0, 'pool-missing')
    q = array(obj['q'],len(Q))
    if valid:
        need(all(type(x) in (int,float) and isfinite(x) and x >= 0 for x in q)
             and q == sorted(q), 'quantiles')
    else:
        need(q == [None]*len(Q), 'undefined')
    if grid:
        v = vector(obj['threshold_n'])
        need(max(v) <= valid and v == sorted(v,reverse=not near), 'threshold')
        fractions(obj['threshold_share'],v,valid)
    if is_speed:
        shares = array(obj['speed_bins_share'],3)
        if not split:
            bins = vector(obj['speed_bins_n'],3)
            need(sum(bins) == valid, 'speed-valid')
            fractions(shares,bins,valid)
        elif valid:
            need(all(type(x) is float and 0 <= x <= 1 for x in shares), 'share')
        else:
            need(shares == [None]*3,'share')
    if dev:
        t = obj['top1']
        if valid:
            keys(t, ('windows','vehicle_days','recordings'))
            windows = count(t['windows'])
            need((valid+99)//100 <= windows <= valid and
                 1 <= count(t['recordings']) <= windows and
                 1 <= count(t['vehicle_days']) <= windows, 'top1')
        else:
            need(t is None,'top1')


def total(vectors):
    return [sum(c) for c in zip(*vectors)]


def summed(rows):
    return sum(map(sum,rows))


def validate_group(values, group, dev):
    def get(s): return values.get(group+'.'+s)
    size, status, hist, ge = map(get,FIELDS)
    if size is not None:
        count(size)
        need(group != 'all' or size > 0,'empty')
    if status is not None:
        mapped = status_rows(status,dev)
        n = summed(mapped.values())
        need(size is None or n == size,'pool-total')
        size = n
        if group.endswith('eligible'):
            need(all(no == unk == 0 for yes,no,unk in mapped.values()),'eligible')
        if group not in SUPPORT:
            axis = COARSE.index(group.split('.')[1])
            need(sum(mapped[axis]) == n,'coarse-pool')
    if hist is not None:
        matrix(hist,4,6)
        n = summed(hist)
        need(size is None or n == size, 'cross-total')
        size = n
        if group.startswith('near'):
            need(summed(hist[1:]) == 0,'near-speed')
    if ge is not None:
        matrix(ge,4,4)
        need(all(v == sorted(v,reverse=True) for v in ge),'ge-order')
        if hist is not None:
            need(ge == [[sum(v[j:5]) for j in range(1,5)] for v in hist], 'ge')
    for name in r.METRICS:
        split = name == 'speed' and group not in SUPPORT
        obj = get('metrics.'+name+(TAIL if split else ''))
        if obj is None:
            continue
        metric(name,obj,dev,size,split)
        if not split:
            size = obj['valid'] + obj['missing']
    speed = get('metrics.speed')
    if group not in SUPPORT:
        speed = get('metrics.speed'+TAIL)
        counts = values.get('count.'+group.split('.',1)[1])
        if counts is not None:
            vector(counts)
            need(size is None or sum(counts) == size,'coarse-speed')
            if speed is not None:
                need(sum(counts[:3]) == speed['valid'],'speed-valid')
                fractions(speed['speed_bins_share'],counts[:3],speed['valid'])
    else:
        counts = speed['speed_bins_n']+[speed['missing']] if speed is not None else None
    if hist is not None and counts is not None:
        need([sum(v) for v in hist] == counts, 'speed-cross')
    if group.startswith('near') and speed is not None:
        need(not speed['missing'] and (not speed['valid'] or speed['q'][-1] < .05), 'near')
    peak = get('metrics.long_peak')
    if peak is not None:
        if hist is not None:
            need(sum(v[-1] for v in hist) == peak['missing'], 'peak-missing')
        if ge is not None:
            need(total(ge) == peak['threshold_n'],'peak-cross')
    for lo,hi in [('brake','long_peak'), ('yaw_abs','lateral_peak')]:
        x,y = get('metrics.'+lo),get('metrics.'+hi)
        if x is not None and y is not None:
            need(x['valid'] == y['valid'], 'shared-valid')
    a,b = get('metrics.nearest_last'),get('metrics.nearest_min')
    if a is not None and b is not None:
        need(a['valid'] <= b['valid'] and (not dev or a['valid'] == b['valid']), 'distance-coverage')
        need(all(x <= y for x,y in zip(a['threshold_n'],b['threshold_n'])), 'distance-order')
    return size


def cross_checks(values, dev):
    sizes = {g:validate_group(values,g,dev) for g in group_names(dev)}
    for g in ('all','near') + (() if dev else tuple('by_womd_count.'+a+'.all' for a in COARSE)):
        eg = g+'_eligible' if g in SUPPORT else g[:-3]+'eligible'
        pool = values.get(g+'.pool_x_status')
        eligible = values.get(eg+'.pool_x_status')
        if pool is not None:
            yes = sum(v[1] for v in pool)
            need(sizes[eg] in (None,yes),'yes-margin')
            if eligible is not None:
                need(eligible == [[a,y,0,0] for a,y,no,u in pool if y or not dev],'yes-axis')
        parents = (g,eg)
        if g == 'all':
            parents += ('near','near_eligible')
        for sub in parents[1:]:
            if sizes[g] is not None and sizes[sub] is not None:
                need(sizes[sub] <= sizes[g],'subset')
            for k in ('speed_x_peak','speed_x_peak_ge'):
                a,b = values.get(g+'.'+k),values.get(sub+'.'+k)
                if a is not None and b is not None:
                    need(all(x<=y for v,w in zip(b,a) for x,y in zip(v,w)),'subset-cross')
    for g,ng in [('all','near'),('all_eligible','near_eligible')]:
        pool = values.get(g+'.pool_x_status')
        near = values.get(ng+'.pool_x_status')
        if pool is not None and near is not None:
            lookup = status_rows(pool,dev)
            need(all(a in lookup and all(x<=y for x,y in zip(v,lookup[a])) for a,*v in near),'near-status')
        speed = values.get(g+'.metrics.speed')
        if speed is not None and sizes[ng] is not None:
            need(sizes[ng] <= speed['speed_bins_n'][0],'near-bound')
    if not dev:
        for g,state in zip(('all','all_eligible'),STATES):
            roots = ['by_womd_count.'+a+'.'+state for a in COARSE]
            # Sum only additive fields. Never combine quantiles or percentages.
            for k in ('n','pool_x_status','speed_x_peak','speed_x_peak_ge') + tuple(
                    'metrics.'+m for m in r.METRICS if m!='speed'):
                parent = values.get(g+'.'+k)
                items = [values.get(a+'.'+k) for a in roots]
                if parent is None or None in items:
                    continue
                if k == 'n':
                    need(sum(items)==parent,'coarse-size')
                elif k.startswith('metrics.'):
                    for col in ('valid','missing'):
                        need(sum(v[col] for v in items) == parent[col],'coarse-valid')
                    if 'threshold_n' in parent:
                        need(total(v['threshold_n'] for v in items) == parent['threshold_n'],'coarse-threshold')
                elif k == 'pool_x_status':
                    need([row[i] for i,row in enumerate(items)] == parent,'coarse-status')
                else:
                    need([total(v) for v in zip(*items)] == parent,'coarse-cross')
    by_axis = {}
    if dev:
        indexes = None
        for key in STATES:
            doc = values.get('count.actual.'+key)
            if doc is None:
                continue
            ix = []
            for pair in array(doc):
                axis, line = array(pair,2)
                need(count(axis) > (ix[-1] if ix else -1),'actual-axis')
                ix.append(axis)
                by_axis.setdefault(axis,{})[key] = vector(line)
            need(ix and (indexes is None or ix == indexes),'actual-axes')
            indexes = ix
    else:
        for a in COARSE+FINE:
            by_axis[a] = {key:vector(values['count.'+a+'.'+key]) for key in STATES
                          if 'count.'+a+'.'+key in values}
        for key in STATES:
            if all(key in by_axis[a] for a in FINE+('gt31',)):
                need(total(by_axis[a][key] for a in FINE) == by_axis['gt31'][key],'children')
    for lines in by_axis.values():
        if 'all' in lines:
            if dev:
                need(sum(lines['all'])>0, 'empty-axis')
            rest = [lines[k] for k in STATES[1:] if k in lines]
            if rest:
                sums = total(rest)
                need(all(x<=y for x,y in zip(sums,lines['all'])) and
                     (len(rest)<3 or sums == lines['all']), 'status-split')
    pool = values.get('all.pool_x_status')
    main = list(by_axis) if dev else COARSE
    if pool is not None and main:
        need(not dev or list(main) == [v[0] for v in pool],'actual-pool')
        for axis, row in zip(main,pool):
            for j,key in enumerate(STATES):
                if key in by_axis[axis]:
                    need(sum(by_axis[axis][key]) == (row[j] if j else sum(row[1:])), 'state-margin')
    for g,key in zip(('all','all_eligible'),STATES):
        speed = values.get(g+'.metrics.speed')
        if speed is not None and main and all(key in by_axis[a] for a in main):
            need(total(by_axis[a][key] for a in main) == speed['speed_bins_n']+[speed['missing']],
                 'speed-margin')


def dense(s, doc, proof):
    need((s.domain,s.model)==('WOMD','DenseTNT'),'delta-cell')
    if doc.get('state') == 'no-input':
        keys(doc, ('state','gaps'))
        need(bool(CORE & set(r.absent(proof))) and doc['gaps']==sorted(r.absent(proof)), 'gap-list')
        return {},proof,None,None
    need(doc.get('state') == 'aggregate', 'delta-state')
    absent = doc.get('absent_windows')
    keys(absent, ('qualification','anchor_mps'))
    unknown = count(absent['qualification'])
    count(absent['anchor_mps'])
    if unknown:
        proof = replace(proof,legal_basis=False)
    need(doc.get('gaps') == sorted(r.absent(proof)), 'gap-list')
    cols = {'state','gaps','reuse','pending','absent_windows','new'}
    fields = decode(doc.get('new'))
    observed = None
    if fields:
        cols.add('axes')
        equal(doc.get('axes'), {**header(s), **layout(s)}, 'delta-definitions')
        if unknown:
            cols.add('observed_status_only')
            observed=doc.get('observed_status_only')
            status_rows(observed,False)
            need(sum(v[3] for v in observed) == unknown,'unknown')
    keys(doc, cols)
    return fields,proof,observed,absent


def check_cell(target, proof, *, offers=(), source=None, base=None, increment=None,
               delta=None, reused=None, status=None):
    """Use route_h.Scope, Proof and tuple of Offer. Source certifies the same batch.
    base = 28D01 report or bytes, increment = 28E bytes or decoded JSON.
    Alternatively delta = 29L MTR Result.delta or DenseTNT connect bytes.
    reused maps chosen logical names to independently supplied projected aggregates.
    status optionally supplies a separately bound aggregate pool_x_status table.
    Neither matching values nor a self-declared proof establishes provenance.
    """
    r.validate(target)
    dev = target.domain == 'nuPlan_dev'
    all_inputs = (base,increment,delta,reused,status)
    if any(x is not None for x in all_inputs):
        r.validate(source)
        need(source == target, 'input-scope')
    r.absent(proof)
    fields, observed, absent, envelope = {}, None, None, None
    if delta is None:
        if base is not None:
            fields.update(project_base(target,base))
        if increment is not None:
            fields.update(project_increment(target,increment))
    else:
        need(base is None and increment is None, 'duplicate-input')
        doc = decode(delta)
        if (target.domain,target.model) == ('WOMD','MTR'):
            keys(doc, ('definitions','fields'))
            expected = dict(header(target),count_unit='windows',pool='pre_truncation_non_ego',
                            count_columns=BANDS)
            equal(doc['definitions'],expected,'delta-definitions')
            fields = decode(doc['fields'])
        else:
            fields, proof, observed, absent = dense(target,doc,proof)
            if absent is not None:
                envelope = doc
    choice = r.choose(target,proof,offers)
    used = tuple(k for k,src,path in choice.reuse)
    pending = dict(choice.pending)
    gaps = set(choice.gaps)
    catalog = {key:set(required) | CORE for key,meaning,required in r.catalog(target).values()}
    need(fields.keys() <= catalog.keys(),'logical-key')
    for key,deps in catalog.items():
        if deps & gaps:
            pending[key] = tuple(sorted(set(pending.get(key,())) | (deps & gaps)))
    if delta is not None:
        need(not fields.keys().intersection(set(used)|pending.keys()), 'duplicate-delta')
    if envelope is not None:
        need(envelope['reuse'] == list(used) and envelope['pending']=={k:list(v) for k,v in pending.items()}
             and fields.keys() == catalog.keys()-pending.keys()-set(used),'delta-coverage')
    saved = {} if reused is None else decode(reused)
    need(saved.keys() <= set(used),'unselected-reuse')
    for k in saved.keys() & fields.keys():
        equal(saved[k],fields[k],'conflicting-values')
    values = {**fields,**saved}
    need(all(v is not None for v in values.values()), 'null-group')
    cross_checks(values,dev)
    for block in (values.get('all.pool_x_status'),status):
        if block is None:
            continue
        status_rows(block,dev)
        if observed is not None:
            equal(observed,block,'qualification')
        observed = block
    if observed is not None and 'all.pool_x_status' not in values:
        cross_checks({**values,'all.pool_x_status':observed},dev)
    if observed is not None and 'all.n' in values:
        need(sum(sum(v[1:]) for v in observed)==values['all.n'],'observed-size')
    if absent is not None:
        if 'all.metrics.speed' in values:
            need(values['all.metrics.speed']['missing']==absent['anchor_mps'],'absent-speed')
        if observed is not None:
            need(sum(v[3] for v in observed)==absent['qualification'],'absent-status')
    if observed is not None and any(row[3] for row in observed):
        gaps.add('unknown-qualification')
    novel = {k:fields[k] for k in sorted(fields.keys()-set(used)-pending.keys())}
    missing = tuple(sorted(catalog.keys()-novel.keys()-set(used)-pending.keys()))
    unchecked = tuple(sorted(set(used)-values.keys()))
    if gaps & CORE:
        observed = None
    return Result(deepcopy({**header(target), **layout(target)}),novel,used,tuple(sorted(pending.items())),missing,unchecked,
                  tuple(sorted(gaps)),observed,not (pending or missing or unchecked or gaps))

