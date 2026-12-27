"""PC return shape for sumx.py (research 11, 2026-12-22). Derived from four_pc01/validate.py (0924d4a6). Version 2: imports sumx2 (row-name fix).
Accept only the contracted keys and scalar types; reject any other key, row, raw list or text."""
import sumx2 as f
from sumx2 import need, count, band, optional, text


def keys(d, expected):
    need(type(d) is dict and set(d)==set(expected),'schema')


def exact(d, expected):
    keys(d,expected)
    return d.items()


def row(k, x):
    if k=='W3' and x=={'status':'pending'}:
        return
    keys(x,['point','A95','undefined','state'])
    optional(x['point'],k)
    band(x['A95'],k)
    count(x['undefined'],k,20000)
    need(x['state'] is None or (x['state'] in f.GRADES and k.startswith('W')),k)


def mean_cell(x, k):
    keys(x,['n','mean'])
    count(x['n'],k)
    optional(x['mean'],k)


def accepted(data):
    keys(data,['restricted_summary','summary','controls','projection'])
    rs=data['restricted_summary']
    keys(rs,['gates','delta_mm','weight6'])
    need(type(rs['gates']) is list and len(rs['gates'])==3,'gates')
    for s,g in zip(f.SEEDS,rs['gates']):
        keys(g,['seed','point','low','high','passed'])
        need(g['seed']==s and g['passed'] is True,'gates')
        for k in ('point','low','high'):
            optional(g[k],'gates')
    f.number(rs['delta_mm'],'delta_mm')
    for s,v in exact(rs['weight6'],f.GROUPS):
        need(type(v) is dict and set(f.FIELDS)<=set(v)<=set(f.ROWS),'weight6')
        for k,x in v.items():
            row(k,x)
    for s,v in exact(data['summary'],f.SEEDS):
        for k,x in exact(v,f.STATS+('top_5pct_H_share',)):
            if x is None or (type(x) is dict and set(x)=={'n'}):
                if x is not None:
                    count(x['n'],k)
                continue
            if k=='top_5pct_H_share':
                keys(x,['n','top_scenarios','value','ci95'])
                count(x['top_scenarios'],k,count(x['n'],k))
                optional(x['value'],k)
                band(x['ci95'],k)
            else:
                keys(x,['n','mean','ci95','median','q25','q75'])
                need(count(x['n'],k)>4,k)
                band(x['ci95'],k)
                for z in ('mean','median','q25','q75'):
                    optional(x[z],k)
    for s,v in exact(data['controls'],f.SEEDS):
        keys(v,['first','K2','K7'])
        for k,x in exact(v['first'],f.POLICIES):
            if x is None:
                continue
            keys(x,['n','mean','acted','rate','selected_mean'])
            count(x['acted'],k,count(x['n'],k))
            for z in ('mean','rate','selected_mean'):
                optional(x[z],k)
        for k,x in exact(v['K2'],f.K2):
            mean_cell(x,k)
        for k,x in exact(v['K7'],f.K7):
            keys(x,['n','selected','all','selected_only'])
            count(x['selected'],k,count(x['n'],k))
            for part in ('all','selected_only'):
                for z,y in exact(x[part],f.K7COLS):
                    optional(y,k)
    p=data['projection']
    need(type(p) is dict and type(p.get('status')) is str,'projection')
    if p['status']!='complete':
        keys(p,['status'])
        return True
    keys(p,['status','L','K','support','sentence_B_clause','reading_text'])
    for name in f.METRICS:
        keys(p[name],['point','band'])
        optional(p[name]['point'],name)
        b=p[name]['band']
        if b is not None and b!={'suppressed':True}:
            keys(b,['band','valid','na'])
            band(b['band'],name)
            count(b['valid'],name,20000)
            count(b['na'],name,20000)
    for s,x in exact(p['support'],f.SEEDS):
        if x is not None:
            keys(x,['L','K'])
            count(x['L'],s)
            count(x['K'],s)
    text(p['sentence_B_clause'],'sentence')
    text(p['reading_text'],'sentence')
    return True
