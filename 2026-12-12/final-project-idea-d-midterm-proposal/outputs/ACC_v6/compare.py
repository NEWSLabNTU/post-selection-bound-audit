"""External check on serialized MATLAB/Python results. Run after both implementations."""
from pathlib import Path
from itertools import product
import hashlib
import pandas as pd, numpy as np
from scipy.io import loadmat
root=Path(__file__).resolve().parent
m=root/'matlab_results'; p=root/'results'
def read(file):return pd.read_csv(file,float_precision='round_trip')
audit=read(m/'python_difference.csv')
assert audit.shape==(1,11) and np.isfinite(audit.values).all() and audit.values.min()>=0 and audit.values.max()<1e-7
print('MATLAB pre-serialization comparison',audit.iloc[0].idxmax(),audit.max().max())
sheets=[]; paired=[]
for name,key,num in [('main',['group','tune','Hz'],36),('vehicles',['group','tune','Hz','i'],324),
     ('sine_fit',['group','tune','Hz','i'],270),('crossed',['group','tune','Hz'],6),
     ('mismatch',['tune','tau_uniform'],16),('permutation',['tune','Hz'],12),
     ('frequency_peaks',['tune','group','i'],54),('poles',['tune','tau'],34)]:
    fn=name+'.csv'
    a,b=[read(t/fn).set_index(key,verify_integrity=True).sort_index() for t in [m,p]]
    assert len(a)==num and a.index.equals(b.index)
    if name=='main':
        assert set(a.index)==set(product('HOA','NC',[0,.05,.15,.25,.35,.50]))
    common=a.columns.intersection(b.columns)
    fields=a.select_dtypes(include='number').columns.intersection(b.select_dtypes(include='number').columns)
    for col in common.difference(fields):
        assert a[col].equals(b[col])
    assert not (a[fields].isna()|b[fields].isna()).values.any()
    errors=(a[fields]-b[fields]).abs()
    assert np.isfinite(errors.values).all()
    for field in fields:
        delta=errors[field].max()
        reported=audit[field][0] if field in audit and name=='main' else np.nan
        sheets.append(dict(sheet=name,field=field,pairs=num,max_csv_abs=delta,matlab_vs_py_csv=reported,
                           csv_below_1e_7=bool(delta<1e-7)))
    print(fn,len(a),'pairs',len(fields),'fields',errors.max().idxmax(),errors.max().max())
    if name=='vehicles':
        detail=[]
        for g,k,hz,i in errors.index[errors.gap_min_s>1e-7]:
            x=a.loc[(g,k,hz,i)].gap_min_s
            z=b.loc[(g,k,hz,i)].gap_min_s
            cycle=(x-z)*hz
            assert hz>0 and abs(cycle-round(cycle))<1e-8
            fn0=g+k+'_sine_%03d.mat'%round(100*hz)
            checks=[]
            for base,mat in [(m,True),(root,False)]:
                if not (base/'data'/fn0).is_file(): continue
                yy=loadmat(base/'data'/fn0,simplify_cells=True)
                if mat: yy=yy['y']
                checks.append(abs(yy['gap'][round(x/.02),i-1]-yy['gap'][round(z/.02),i-1]))
            detail.append(dict(group=g,tune=k,Hz=hz,i=i,matlab_s=x,python_s=z,cycles=cycle,
                max_within_trace_gap_difference_m=max(checks,default=np.nan)))
        if detail and len(paired)==36:pd.DataFrame(detail).to_csv(p/'vehicle_time_review.csv',index=False)
    if name=='main':
        print(errors[audit.columns].max())
        assert errors[audit.columns].max().max()<1e-7
        errors[audit.columns].to_csv(p/'paired_absolute_differences.csv')
        ties=[]
        for g,k,hz in a.index:
            tag='pulse' if not hz else 'sine_%03d'%round(100*hz)
            name0=g+k+'_'+tag+'.mat'
            if not ((m/'data'/name0).exists() and (root/'data'/name0).exists()):continue
            mat=loadmat(m/'data'/name0,simplify_cells=True)['y']
            py=loadmat(root/'data'/name0,simplify_cells=True)
            rec=dict(group=g,tune=k,Hz=hz,samples=mat['t'].size)
            for f in ['t','dv','gap','e','a','j','u']:
                assert mat[f].shape==py[f].shape
                rec[f]=np.max(np.abs(mat[f]-py[f]))
            u=a.loc[(g,k,hz)]; v=b.loc[(g,k,hz)]
            if u.gap_s!=v.gap_s:
                ix=int(u.gap_i)-1
                assert hz>0 and v.gap_i==u.gap_i
                mt,pt=[int(round(z/.02)) for z in (u.gap_s,v.gap_s)]
                cycles=(u.gap_s-v.gap_s)*hz
                err=max(abs(z['gap'][mt,ix]-z['gap'][pt,ix]) for z in (py,mat))
                ties.append(dict(group=g,tune=k,Hz=hz,i=ix+1,gap_min=u.gap_min,matlab_s=u.gap_s,python_s=v.gap_s,cycles=cycles,within_trace_gap_difference_m=err))
            paired.append(rec)
        if paired:
            print('Timestamps with distinct minima indices',len(ties))
            pd.DataFrame(ties).to_csv(p/'gap_time_review.csv',index=False)
pd.DataFrame(sheets).to_csv(p/'runtime_comparison.csv',index=False,na_rep='NA')
if len(paired)==36:
    matdiff=pd.DataFrame(paired)
    print('samplewise, all main files',matdiff.max(numeric_only=True))
    matdiff.to_csv(p/'raw_trace_differences.csv',index=False)
else: print('The raw-trace comparison requires both full data folders.')
for file in [m/'main.csv',m/'python_difference.csv',p/'main.csv',root/'run_acc.m',root/'protocol.json']:
    print(file.relative_to(root),hashlib.sha256(file.read_bytes()).hexdigest())
