"""Private A13 arithmetic for WF. Trusted caller binds the complete frozen
roster, ledgers and date sources before opening. No source or I/O here."""
from collections import Counter, defaultdict
from math import fsum, isfinite
from .adapter import day, need, pa
from . import join_stats as stats

SIZES=(150,92,1)
HISTORY=('seen','unseen','unknown')
FIELDS={'city','vehicle','date','block','date_seen_dev','date_seen_training'}


def state(dev,train):
    need(all(v is None or type(v) is bool for v in (dev,train)))
    if dev is True or train is True:
        return 'seen'
    if dev is False and train is False:
        return 'unseen'
    return 'unknown'


def validate(roster,rows):
    """Validate the whole graph including days without eligible observations."""
    need(len(roster)==sum(SIZES))
    pairs={}
    for d,f in roster.items():
        need(type(d) is str and d and set(f)==FIELDS)
        need(f['city'] in day.CITIES and (f['block'] is None or (type(f['block']) is int and f['block'] in (1,2,3))))
        need(all(type(f[k]) is str and f[k] for k in ('vehicle','date')))
        state(f['date_seen_dev'],f['date_seen_training'])
        pairs[d]=(f['vehicle'],f['date'])
    sizes,blocks=stats.connected_blocks(pairs)
    reason=None
    if tuple(sizes)!=SIZES:
        reason='full frozen graph edge counts differ from 150/92/1'
    elif any(blocks[d]!=f['block'] for d,f in roster.items()):
        reason='frozen block labels missing or inconsistent with full graph'
    for r in rows:
        d=r['vehicle_day']
        need(d in roster and all(roster[d][k]==r[k] for k in ('city','vehicle','date')))
    return {d:dict(f) for d,f in roster.items()},dict(actual_sizes=tuple(sizes),expected=SIZES,
        status='NA' if reason else 'ok',reason=reason)


def mean(x):
    return fsum(x)/len(x) if x else None


def partition(roster,graph):
    levels={'city':day.CITIES,'block':(1,2,3),'date_seen':HISTORY}
    if graph['reason']: del levels['block']
    groups={k:{str(v):[] for v in values} for k,values in levels.items()}
    for d,f in roster.items():
        groups['city'][f['city']].append(d)
        if 'block' in groups: groups['block'][str(f['block'])].append(d)
        groups['date_seen'][state(f['date_seen_dev'],f['date_seen_training'])].append(d)
    return groups


def positive(values,units):
    by=defaultdict(list)
    for d,y in values.items():
        by[units[d]].append(y)
    n=sum(mean(z)>0 for z in by.values())
    return dict(positive=n,denominator=len(by),share=stats.positive_shares(values,units)['units'])


def describe(roster,groups,rows,losses,name):
    counts=Counter(r['vehicle_day'] for r in rows)
    records=defaultdict(set)
    grouped=defaultdict(lambda:defaultdict(list))
    missing=Counter()
    win=[]
    reference='p_del' if name in ('theta1','theta2') else 'g_direct'
    absent=any(reference not in r for r in rows)
    for r in rows:
        d=r['vehicle_day']
        records[d].add(r['recording'])
        if absent:
            missing[d]+=1
            continue
        try:
            x=pa.theta_contribution(r,losses[r['key']],name)
            need(isfinite(x))
        except (day.IntegrityError,KeyError):
            missing[d]+=1
            continue
        grouped[d][r['recording']].append(x)
        win.append(x)
    values={d:mean([mean(v) for v in recs.values()]) for d,recs in grouped.items() if not missing[d]}
    active=len(counts)
    def part(ids):
        members=[d for d in ids if counts[d]]
        lost=sum(missing[d] for d in members)
        ys=[values[d] for d in members if d in values]
        return dict(split_days=len(ids),days=len(members),empty_days=len(ids)-len(members),
                    recordings=sum(len(records[d]) for d in members),windows=sum(counts[d] for d in members),
                    missing_windows=lost,point_mm=None if lost else mean(ys),
                    contribution_mm=fsum(ys)/active if active and ys and not lost else None,
                    status='missing reference' if absent and members else 'missing required loss' if lost else 'ok' if members else 'empty')
    strata={k:{g:part(ids) for g,ids in classes.items()} for k,classes in groups.items()}
    total=part(roster)
    good=total['status']=='ok'
    ids={d:d for d in counts}
    unit_maps={'days':ids,'vehicles':{d:roster[d]['vehicle'] for d in counts},
               'dates':{d:roster[d]['date'] for d in counts}}
    shares={k:positive(values,u) if good else dict(positive=None,denominator=len(set(u.values())),share=None)
            for k,u in unit_maps.items()}
    return dict(total=total,strata=strata,median_mm=stats.day_median(values) if good else None,
                trimmed_mm=stats.trimmed_mean(values) if good else None,trim_per_side=active//20,
                influential=stats.top_days(values,ids) if good else None,
                windows_per_active_day=dict(sorted(Counter(counts.values()).items())),
                window_equal_mm=mean(win) if good else None,positive=shares)


def summarize(validated,sink,bands):
    """Use the exact action losses produced in this join. No second pass over inputs."""
    need(sink.complete and tuple(sink.rows)==day.SYSTEMS)
    roster,graph=validated
    groups=partition(roster,graph)
    result={'block_table':graph,'theta':{},
            'scope':'Descriptive points on eligible recordings. Uncertified origin is a separate stratum and cannot establish city provenance.'}
    for name in pa.THETA:
        parts={}
        for s in day.SYSTEMS:
            r=describe(roster,groups,sink.rows[s],sink.losses[s],name)
            need(r['total']['point_mm']==bands['tables'][name][str(s)]['point'])
            parts[str(s)]=r
        v=list(parts.values())
        summary={k:stats.mean_of_three([r[k] for r in v]) for k in ('median_mm','trimmed_mm','window_equal_mm')}
        summary['point_mm']=bands['tables'][name]['average']['point']
        summary['positive_shares']={k:stats.mean_of_three([r['positive'][k]['share'] for r in v])
                                    for k in ('days','vehicles','dates')}
        summary['strata']={k:{g:{field:stats.mean_of_three([r['strata'][k][g][field] for r in v])
                          for field in ('point_mm','contribution_mm')} for g in classes}
                          for k,classes in groups.items()}
        parts['average']=summary
        result['theta'][name]=parts
    return result
