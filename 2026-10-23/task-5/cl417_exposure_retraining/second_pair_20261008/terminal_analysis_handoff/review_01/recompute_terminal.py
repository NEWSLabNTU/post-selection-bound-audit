"""One-off independent arithmetic review of delivered CL417 day tables.
No production imports, server calls, raw labels, or changes to experiment code.
Run: python -X utf8 <this file>; output is adjacent recomputation.json.
"""
import csv
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
report = read('terminal_report.json')
delivery = read('TERMINAL_DELIVERY.json')
bindings = read('terminal_bindings.json')
artifacts = list(delivery['local_artifacts'].values())
artifacts += [v for rows in delivery['raw_ssh_receipts'].values() for v in rows.values()]
hashes = [dict(path=a['path'], expected=a['sha256'], actual=sha(a['path'])) for a in artifacts]
tables = {}
with (ROOT / 'effective_days.csv').open(encoding='utf-8', newline='') as f:
    for row in csv.DictReader(f):
        group = tables.setdefault((row['metric'], row['support']), {k:{} for k in ('X','Y','other')})
        group[row['block']][row['vehicle_day']] = float(row['signed_daily_difference_mm'])
COEFS = {'e_X':(1,0,0),'e_Y':(0,1,0),'e':(.5,.5,0),
         'delta':(.5,-.5,0),'c':(0,0,1),'c_minus_delta':(-.5,.5,1)}
def arrays(t):
    return [np.array([t[b][d] for d in sorted(t[b],key=lambda s:s.encode('utf-8'))],dtype=np.float64) for b in ('X','Y','other')]
def band(t, co):
    a = arrays(t)
    point = sum(c*x.mean() for c,x in zip(co,a) if c)
    if any(len(x)<5 for c,x in zip(co,a) if c):
        return {'point':float(point),'usable':False}
    se = np.sqrt(sum(c*c*x.var(ddof=1)/len(x) for c,x in zip(co,a) if c))
    rng = np.random.Generator(np.random.PCG64(20261120))
    draws = [x[rng.integers(len(x),size=(9999,len(x)))] for x in a]
    means = sum(c*x.mean(axis=1) for c,x in zip(co,draws) if c)
    errors = np.sqrt(sum(c*c*x.var(axis=1,ddof=1)/x.shape[1] for c,x in zip(co,draws) if c))
    ok = np.isfinite(errors) & (errors>0)
    dropped = int((~ok).sum())
    qlo,qhi = np.quantile((means[ok]-point)/errors[ok],[.025,.975],method='linear')
    return {'point':float(point),'lower':float(point-qhi*se),'upper':float(point-qlo*se),
            'observed_day_se':float(se),'discarded':dropped,'usable':bool(dropped*100<=9999 and se>0)}
def point(t):
    a=arrays(t)
    return float((a[0].mean()+a[1].mean())/2)
results = {}
errors = []
merge_error = 0.0
jack_error = 0.0
for metric in ('J','H','Hdel'):
    results[metric] = {}
    for support in ('first_original','first_common','second_common','pooled'):
        t=tables[metric,support]
        source=report['metrics'][metric]['supports'][support]
        for i,b in enumerate(('X','Y','other')):
            for d,v in t[b].items():
                errors.append(abs(v-source['tables'][i][d]))
                if support=='pooled':
                    merged=(tables[metric,'first_common'][b][d]+tables[metric,'second_common'][b][d])/2
                    merge_error=max(merge_error,abs(v-merged))
        bands={name:band(t,c) for name,c in COEFS.items()}
        for name,value in bands.items():
            for key in ('point','lower','upper'):
                errors.append(abs(value[key]-source['bands'][name][key]))
            if value['discarded']!=source['bands'][name]['discarded'] or value['usable']!=source['bands'][name]['usable']:
                raise ValueError('Band availability/discard count mismatch')
        vehicles=sorted({d.split('_veh-')[1] for b in ('X','Y') for d in t[b]})
        omissions={v:point({b:{d:x for d,x in t[b].items() if d.split('_veh-')[1]!=v} for b in t}) for v in vehicles}
        z=np.array(list(omissions.values()))
        jack=float(np.sqrt((len(z)-1)/len(z)*np.sum((z-z.mean())**2)))
        jack_error=max(jack_error,abs(jack-source['jackknife']['se_mm']))
        results[metric][support]={'bands':bands,'vehicle_jackknife_se':jack,'vehicle_omissions':omissions}
    e=results[metric]['pooled']['bands']['e']
    hw=(e['upper']-e['lower'])/2
    branch='precision_not_met' if hw>3.1852250056378315 else 'direction_undetermined'
    results[metric]['terminal']={'half_width':hw,'margin_above_delta':hw-3.1852250056378315,
        'branch':branch,'reported_branch':report['metrics'][metric]['main_statement']['branch'],
        'pair2_minus_pair1':results[metric]['second_common']['bands']['e']['point']-results[metric]['first_common']['bands']['e']['point']}
known=set(bindings['known_city_days'])
sensitivity_errors=[]
for metric in ('J','H','Hdel'):
    t=tables[metric,'first_original']
    selected={b:{d:v for d,v in t[b].items() if d in known} for b in t}
    source=report['metrics'][metric]['sensitivity']['values']['known_city']
    for name,c in COEFS.items():
        if name not in source:
            continue
        value=band(selected,c)
        for key in ('point','lower','upper'):
            sensitivity_errors.append(abs(value[key]-source[name][key]))
with (ROOT/'leave_one.csv').open(encoding='utf-8',newline='') as f:
    omitted_rows=list(csv.DictReader(f))
for row in omitted_rows:
    t=tables[row['metric'],'first_original']
    def keep(d):
        return (d.split('_veh-')[1] if row['omitted_field']=='vehicle' else d.split('_veh-')[0])!=row['omitted']
    a=arrays({b:{d:v for d,v in t[b].items() if keep(d)} for b in t})
    for col,v in [('e_X_mm',a[0].mean()),('e_Y_mm',a[1].mean()),('e_mm',(a[0].mean()+a[1].mean())/2)]:
        sensitivity_errors.append(abs(float(row[col])-v))
supports=json.loads(gzip.decompress((ROOT/'window_supports.json.gz').read_bytes()))
support_summary={m:{'all_four_equal':all(set(v)==set(supports[m]['first_original']) for v in supports[m].values()),
                    'window_counts':{s:len(v) for s,v in supports[m].items()}} for m in supports}
out={'inputs':{n:sha(ROOT/n) for n in ('TERMINAL_DELIVERY.json','terminal_report.json','effective_days.csv','leave_one.csv','terminal_bindings.json','window_supports.json.gz','P6_after_terminal.json')},
     'numpy_reviewer':np.__version__,'numpy_executor':bindings['numpy'],
     'scope':'Independent recomputation from delivered signed day differences; original window metric slices remain remote. No re-scoring.',
     'hash_entries':len(hashes),'hash_mismatches':[x for x in hashes if x['expected']!=x['actual']],
     'main_band_max_abs_error_mm':max(errors),'daily_pool_max_abs_error_mm':merge_error,
     'jackknife_max_abs_error_mm':jack_error,'known_city_and_omit_one_max_abs_error_mm':max(sensitivity_errors),
     'omit_one_rows':len(omitted_rows),'supports':support_summary,'metrics':results}
(OUT/'recomputation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ('metrics','supports')},ensure_ascii=False,indent=2))
print(json.dumps({m:results[m]['terminal'] for m in results},ensure_ascii=False,indent=2))
