"""Existing aggregate count columns only; no recomputation and no truth access."""
from pathlib import Path
import csv,hashlib,json,os,sys
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise RuntimeError('HDF5 forbidden')
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('remote writes forbidden')
sys.addaudithook(guard)
def selected(path,kind):
    p=Path(path)
    if not p.is_file():return dict(path=str(p),exists=False,counts=[],missing='existing aggregate file absent')
    out=[]
    with p.open(encoding='utf-8',newline='') as f:
        for i,r in enumerate(csv.DictReader(f),2):
            field=None
            if kind=='boundary' and r['item']=='boundary swap D(b_w)' and r['metric']=='Top-1 ADE' and r['stratum']=='all' and r['stat']=='day-equal mean':field='n_windows'
            if kind=='switching' and r['item']=='item 1: oracle action switches the Top-1 mode (among H_w > 0)' and r['metric']=='Top-1 ADE' and r['stat']=='count':field='value'
            if kind=='rho_D' and r['item']=='within-window Spearman of D_w(.) over the 14*L_w swaps' and r['stat']=='day-equal mean':field='n_windows'
            if kind=='transfer' and r['item'].startswith('2: transfer gain class ') and r['stat']=='windows':field='n_windows'
            if field:
                n=int(r[field]);out.append(dict(line=i,item=r['item'],direction=r.get('direction'),stat=r['stat'],count_field=field,n=n,threshold='>4' if kind in ('boundary','switching') else '[6,2455]',margin_to_4=n-4 if kind in ('boundary','switching') else None,margin_above_6=n-6 if kind in ('rho_D','transfer') else None,margin_below_2455=2455-n if kind in ('rho_D','transfer') else None))
    return dict(path=str(p),exists=True,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),counts=out,missing=None if out else 'requested same-definition count row absent; no recomputation')
result=dict(description=[],cross=[],truth_opened=0,recomputed=False)
for seed,row in BINDING['seeds'].items():
    parent=Path(row['t1']).parent
    result['description'].append(dict(seed=seed,boundary=selected(parent/'T2_B2.csv','boundary'),switching=selected(parent/'T3_B4.csv','switching')))
for pair in ('p12','p13','p23'):
    parent=Path(BINDING[pair]).parent
    result['cross'].append(dict(pair=pair,rho_D=selected(parent/'T2_D_within.csv','rho_D'),transfer=selected(parent/'T4_supplement_posthoc.csv','transfer')))
print(json.dumps(result,ensure_ascii=True))
