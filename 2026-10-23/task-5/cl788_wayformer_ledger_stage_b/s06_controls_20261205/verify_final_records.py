"""Verify downloaded originals against the saved target-side digest inventory."""
from pathlib import Path
from hashlib import sha256
import argparse,json
import numpy as np
p=argparse.ArgumentParser();p.add_argument('directory');p.add_argument('index');p.add_argument('output');a=p.parse_args()
D=Path(a.directory);inv=json.loads(Path(a.index).read_text());root='/tmp3/thsxw_wf/cl788/controls_s06_20261205_01/'
checks=[]
def check(name,actual,expected):
    checks.append(dict(property=name,observed=actual,expected=expected))
    if actual!=expected:raise ValueError((name,actual,expected))
for row in inv:
    rel=row['path'].removeprefix(root);f=D/rel
    if f.is_file():check('sha256:'+rel,sha256(f.read_bytes()).hexdigest(),row['sha256'])
def read(s):return json.loads((D/s).read_bytes())
terminal=read('execution/TERMINAL.json');t=read('t3/T3_RECEIPT.json');b=read('batch/CHANGED_BATCH_RECEIPT.json')
check('parent exit',terminal['exit_code'],0)
check('child exits',[x['exit_code'] for x in terminal['results']],[0,0])
check('T3 counts',[t['groups'][x]['inputs'] for x in ('A','B')],[959,3100])
check('T3 repeats',[t['groups'][x]['repeat_bitwise'] for x in ('A','B')],[True,True])
positive=read('t3/POSITIVE_CONTROL.json');loaded=read('t3/LOADED.json');batchloaded=read('batch/LOADED.json')
check('positive passed',positive['passed'],True)
check('positive selected identity',positive['selection'],json.loads((D.parent/'prepared_01/POSITIVE_SELECTION.json').read_bytes())['selection'])
with np.load(D/'t3/POSITIVE_OUTPUTS.npz',allow_pickle=False) as v:
    changed_t=v['original_trajectory'].tobytes()!=v['edited_trajectory'].tobytes();changed_p=v['original_probability'].tobytes()!=v['edited_probability'].tobytes()
    check('positive raw trajectory',changed_t,positive['changed_trajectory']);check('positive raw mode scores',changed_p,positive['changed_mode_scores'])
    check('positive raw disjunction',changed_t or changed_p,True)
for arm in ('A','B'):
    rows=read('t3/'+arm+'/PER_INPUT.json')
    check(arm+' per-input count',len(rows),t['groups'][arm]['inputs'])
    for kind in ('P1','P2','P3'):
        kept=[r['perturbations'][kind] for r in rows if not r['perturbations'][kind]['skipped']]
        obs=dict(inputs=len(kept),skipped=len(rows)-len(kept),changed=sum(not(r['traj_bitwise'] and r['prob_bitwise'] and r['top1_same']) for r in kept),
            top1_changes=sum(not r['top1_same'] for r in kept),nonfinite=sum(r['nonfinite'] for r in kept),max_abs_xy=max(r['max_abs_xy'] for r in kept),
            max_abs_all_parameters=max(r['max_abs_all_parameters'] for r in kept),max_abs_probability=max(r['max_abs_probability'] for r in kept))
        check(arm+':'+kind+' summary',obs,t['groups'][arm]['perturbations'][kind])
rows=read('batch/PER_COMPARISON.json')
check('changed-batch support',[b['windows'],len(rows)],[100,300])
check('changed-batch coordinate aggregation',max(r['max_xy_mm'] for r in rows),b['max_xy_mm'])
check('changed-batch flip aggregation',sum(r['top1_flip'] for r in rows),b['top1_flips'])
check('same checkpoint and model',loaded['model'],batchloaded['model'])
check('actual injection sha',loaded['injection']['sha256'],loaded['package_files']['controls_s06.py'])
check('actual adapter sha',loaded['adapter']['sha256'],loaded['package_files']['wfledger/adapter.py'])
result=dict(result='PASS',checks=checks,t3_status=t['status'],changed_batch_status=b['status'],changed_batch_max_xy_mm=b['max_xy_mm'],positive=positive,
    T3_summary=t['groups'],loaded_adapter=loaded['adapter'],injection=loaded['injection'])
with Path(a.output).open('x',encoding='utf-8') as f:json.dump(result,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},sort_keys=True))
print('VERIFIED_PROPERTIES',len(checks))
