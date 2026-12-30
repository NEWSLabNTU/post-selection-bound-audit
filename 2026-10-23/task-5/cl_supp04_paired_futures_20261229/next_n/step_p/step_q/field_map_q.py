"""Standalone administrative field map. No call to the acceptance suite or new checker."""
from pathlib import Path
import csv,sys
q=Path(__file__).resolve().parent
sys.path.insert(0,str(q))
from intake_q import rec,check,sha,sources
_,module,h=next(row for row in sources() if row[0]==34)
print('map',sha(Path(__file__)))
check('route',sha(module),h)
check('cells',sha(q/'cells_q.tsv'),'206b0c650422cb0440e46b478ee3abdb3d2147236e6d351e88bccd3182b84c75')
sys.path.insert(0,str(module.parent))
import route_h as r
check('module',Path(r.__file__).resolve(),module.resolve())
rows=[]
with (q/'cells_q.tsv').open(encoding='utf8') as file:
    for cell in csv.DictReader(file,delimiter='\t'):
        domain,model=cell['domain'],cell['model']
        dev=domain=='nuPlan_dev'
        view='@registry' if dev else ('F0-29' if model in ('NDPNet','DenseTNT') else 'F0')
        target=r.Scope(domain,model,'@symbolic',view,'@order','@roster')
        paths=r.catalog(target)
        candidates={k:p for (src,p),(k,meaning,needs) in paths.items() if src=='A32'}
        native=[(domain,model,k,src,p,meaning,','.join(needs),candidates.get(k,'')) for
                (src,p),(k,meaning,needs) in paths.items() if src!='A32']
        eligible=not dev and model in ('AutoBot','NDPNet')
        check(domain+' '+model+' logical groups, unique, A32 candidates, other',
              (len(native),len(set(v[2] for v in native)),len(candidates),
               sum(not v[-1] for v in native)),(52,52,0,52) if dev else
              ((144,144,24,120) if eligible else (144,144,0,144)))
        rows.extend(sorted(native))
with (rec/'field_map_q.tsv').open('x',encoding='utf8',newline='') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(('domain','model','logical','source','path','meaning','additional_proof','conditional_A32'))
    writer.writerows(rows)
print('administrative map only',len(rows),sha(rec/'field_map_q.tsv'))
print('No observations, aggregate values or test coverage inferred.')

