from pathlib import Path
import json
r=Path(__file__).absolute().parents[1]/'outputs/nested_early_stopping/results'
print('MOTION_COMPLETE',len(list((r/'motion').glob('*/complete.json'))),'/40')
p=r/'phase.json';print('PHASE',p.read_text() if p.exists() else 'motion_training')
print('INNER_COMPLETE',len(list((r/'inner_training').glob('*/*/*/*/complete.json'))),'/120')
print('REFIT_COMPLETE',len(list((r/'outer_refit').glob('*/*/*/complete.json'))),'/30')
for pattern in ('selector_worker.py_*.log','refit_worker.py_*.log'):
    for p in r.glob(pattern):print(p.name,p.read_text(encoding='utf-8')[-350:])
