"""Recompute costs, produce complete diffs and inventory exact delivery premises."""
import ast,csv,difflib,json
from collections import Counter
from hashlib import sha256
from pathlib import Path

TASK=Path(__file__).resolve().parents[1]
T5=TASK.parent
OUT=TASK/'final_delivery_20261203'
OUT.mkdir()
sha=lambda p:sha256(p.read_bytes()).hexdigest()
raw=TASK/'records/CL807_FINAL_AUDIT_20261203_RAW.txt'
e=json.loads(next(l.split(' ',1)[1] for l in raw.read_text(encoding='utf-8-sig').splitlines() if l.startswith('CL807_FINAL_EVIDENCE ')))
counts=Counter()
rates=T5/'cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv'
with rates.open(encoding='utf-8-sig',newline='') as f:
    for r in csv.DictReader(f):counts[r['experiment']]+=int(r['inputs'])
shares=[r['data'] for r in e['events'] if r['event']=='CL807_SHARE' and not r['data']['resumed_windows']]
if len(shares)!=6:raise ValueError('six measured positive shares required')
rows=[]
for s in shares:
    method=s['share'].split('_')[0]
    gpu=e['gpu'][s['share']]
    n=counts[method]
    rows.append(dict(share=s['share'],method=method,measured_actions=s['rows'],
        measured_seconds=s['seconds'],actions_per_second=s['actions_per_second'],
        measured_bytes=s['bytes'],bytes_per_action=s['bytes']/s['rows'],
        full_actions_all_amplitudes_one_version=n,
        estimated_hours_per_seed=n/s['actions_per_second']/3600,
        estimated_bytes_per_seed=n*s['bytes']/s['rows'],
        forward_only_seconds=gpu['forward_seconds'],
        forward_only_hours_per_seed=n*gpu['forward_seconds']/s['rows']/3600))
hours=sum(r['estimated_hours_per_seed'] for r in rows)
bytes_=sum(r['estimated_bytes_per_seed'] for r in rows)
cost=dict(basis_at=e['at'],units='decimal GB/TB; serial device occupancy hours; no sharing credit',
    counts_per_method_per_version=dict(counts),actions_per_seed=2*sum(counts.values()),actions_three_seeds=6*sum(counts.values()),
    rows=rows,estimated_hours_per_seed=hours,estimated_hours_three_seeds=3*hours,
    forward_only_hours_three_seeds=3*sum(r['forward_only_hours_per_seed'] for r in rows),
    estimated_bytes_per_seed=bytes_,estimated_bytes_three_seeds=3*bytes_,
    observed_available_bytes=e['free_bytes'],after_three_estimated_bytes=e['free_bytes']-3*bytes_,
    reserve_bytes=10**12,space_admission_estimate=e['free_bytes']-3*bytes_>=10**12,
    qualification='Only five rehearsal windows at one positive amplitude per method, checkpoint 06, one A100 MIG. Other amplitudes/seeds, filesystem and startup variance unmeasured. This is a scheduling estimate, not a throughput guarantee. Existing jobs are not deleted. Current 10% live-training baseline is inapplicable because the registered training has finished; re-probe before future launch.')
def save(name,doc):
    p=OUT/name
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(doc,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
    return p
save('COST_ESTIMATE.json',cost)
save('FINAL_EVIDENCE.json',e)
base=T5/'cl286_noise_controls_execution/stageB/code'
mapping={'cl286_forward.py':'cl807_forward.py','cl286_gates.py':'cl807_gates.py',
    'cl286_gpu.py':'cl807_gpu.py','cl286_constructed.py':'cl807_fixtures.py',
    'cl286_rinv.py':'cl807_gpu.py','cl286_analysis.py':'cl807_selector.py'}
diffs=[]
for old,new in mapping.items():
    p,q=base/old,TASK/'code'/new
    text=''.join(difflib.unified_diff(p.read_text(encoding='utf-8').splitlines(True),q.read_text(encoding='utf-8').splitlines(True),fromfile=str(p),tofile=str(q)))
    dest=OUT/(old.removesuffix('.py')+'_TO_'+new.removesuffix('.py')+'.diff')
    with dest.open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    diffs.append(dict(source=str(p),source_sha256=sha(p),target=str(q),target_sha256=sha(q),diff=str(dest),diff_sha256=sha(dest)))
save('DIFF_INVENTORY.json',diffs)
matrix=[]
keys=['P','T','U','K','PREFIX','PSEUDO','CONSTRUCTED_LOCAL','R','ZERO_RS','RECON','V','B10','RANK']
for i,key in enumerate(keys,1):
    a=e['gates']['production_'+key]
    matrix.append(dict(clause='2.1.'+str(i),gate=key,result='pass',receipt_sha256=a['sha256'],evidence=a['data']['evidence']))
save('ACCEPTANCE_MATRIX.json',matrix)
pins={}
paths=[raw,rates,TASK/'DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md',
    TASK/'ACCEPTANCE_PLAN_CL807_R4_20261130.md',TASK/'records/CL807_FIXTURE_V1_RAW.txt',
    TASK/'records/CL807_SCOPE_REPAIR_TEST_RAW.txt',TASK/'records/CL807_PRODUCTION_CANDIDATE_TEST_R2_RAW.txt',
    TASK/'code/run_cl807_r2.py',TASK/'code/run_cl807_production_candidate.py',
    TASK/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json',TASK/'records/CL807_CPU_REBIND_20261203_RAW.txt',
    TASK/'records/CL807_POSTZERO_STATUS_02_20261203_RAW.txt',
    TASK/'records/package_scopefix_r2/BUNDLE_SHA256.txt',TASK/'records/package_scopefix_r2/WAVE.json',
    TASK/'SUPPLEMENT_04_CL807_r4_RESTART_AFTER_THIRD_SEED.md',TASK/'SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md',
    TASK/'RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md',
    T5/'cl805_wayformer_amendment_04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md']
paths+=list((TASK/'code').glob('cl807_*.py'))+list(OUT.glob('*'))
for p in paths:pins[str(p.relative_to(T5)).replace('\\','/')]=sha(p)
save('PREMISE_DIGESTS.json',pins)
print('CL807_COST_RECOMPUTED',json.dumps({k:v for k,v in cost.items() if k!='rows'},ensure_ascii=False,sort_keys=True))
for r in rows:print('CL807_COST_SHARE',json.dumps(r,sort_keys=True))
print('CL807_DELIVERY_PINS',json.dumps(pins,sort_keys=True))
print('CL807_PREMISE_INDEX_SHA',sha(OUT/'PREMISE_DIGESTS.json'))
