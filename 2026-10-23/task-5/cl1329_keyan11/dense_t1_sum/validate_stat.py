"""PC return shape for statx.py (research 11, 2026-12-22). Derived from validate_sum2.py (bce15945).
Accept only the contracted keys: projection status words, bounded failure labels, the donor-sequence flag and the
draw count. Any other key, number, list or text is refused."""
import statx as f
from statx import need, count, label


def keys(d, expected, k='schema'):
    need(type(d) is dict and set(d)==set(expected),k)


def status(x, k):
    need(type(x) is str and x in f.STATUS,k)


def failure(x, k):
    if x is None:
        return
    keys(x,['stage','category'],k)
    need(type(x['stage']) is str and f.STAGE.fullmatch(x['stage']),k)
    label(x['category'],k)


def accepted(data):
    keys(data,['joint','seeds'])
    j=data['joint']
    keys(j,['status','analysis_status','failure'],'joint')
    status(j['status'],'joint')
    if j['analysis_status'] is not None:
        keys(j['analysis_status'],f.SEEDS,'joint')
        for s,x in j['analysis_status'].items():
            keys(x,['status','category'],'joint')
            status(x['status'],'joint')
            if x['category'] is not None:
                label(x['category'],'joint')
    failure(j['failure'],'joint')
    keys(data['seeds'],f.SEEDS,'seeds')
    for s,x in data['seeds'].items():
        keys(x,['status','failure','donor_sequence'],s)
        status(x['status'],s)
        failure(x['failure'],s)
        keys(x['donor_sequence'],['equal','draws'],s)
        need(type(x['donor_sequence']['equal']) is bool,s)
        if x['donor_sequence']['draws'] is not None:
            count(x['donor_sequence']['draws'],s,f.DRAWS)
    return True
