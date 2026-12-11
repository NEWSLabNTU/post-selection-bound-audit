from pathlib import Path
import hashlib,json,tarfile,sys
T=Path(__file__).resolve().parents[3]
P=T/'cl770_cl417_eval_implementation/cl770_real_entry_integration_01'
B=P/'records/cpu_20261202_r01_binding'
O=Path(__file__).parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_bytes())
checks=[]
def check(name,value):
    checks.append({'check':name,'pass':bool(value)})
    if not value: raise AssertionError(name)
manifest=read(P/'DELIVERY_MANIFEST_REAL_ENTRY_01.json')
for k,v in manifest['files'].items(): check('delivery '+k,sha(P/k)==v)
rb=read(B/'verified_readback.json')
for k,v in rb['files'].items(): check('readback '+k,sha(B/'raw_target'/k)==v)
check('readback count',len(rb['files'])==rb['file_count']==9912)
lock=read(P/'IMPLEMENTATION_LOCK_REAL_ENTRY_01.json')
binding=read(P/'records/input_bindings.json')['dependency_copies']
for k,v in lock['unchanged_original_dependencies'].items():check('upstream '+k,sha(T/binding[k]['source'])==sha(P/'upstream'/k)==v)
for k,v in lock['changed_or_new_entry_sources'].items():check('new source '+k,sha(P/k)==v['after'])
frozen=read(B/'frozen_requests.json')
check('package',sha(B/'package.tar.gz')==frozen['package_sha256'])
check('plan',sha(B/'acceptance_plan.json')==frozen['plan_sha256'])
with tarfile.open(B/'package.tar.gz','r:gz') as tf:
    members={m.name:m for m in tf.getmembers() if m.isfile()}
    check('archive inventory',set(members)==set(frozen['input_scope']))
    for name,m in members.items():
        data=tf.extractfile(m).read()
        p=B/'acceptance_plan.json' if name=='records/acceptance_plan.json' else P/name
        check('archive source '+name,hashlib.sha256(data).hexdigest()==sha(p))
raw=B/'raw_target/target_acceptance'
summary=read(raw/'summary.json')
summary['cases']=summary['case_results']
plan=read(B/'acceptance_plan.json')
check('case identities',[r['case'] for r in summary['cases']]==[r['case'] for r in plan['cases']])
for row in summary['cases']:
    check('case result '+row['case'],row==read(raw/(row['case']+'.result.json')) and row['result']=='PASS')
check('check recount',sum(len(r['checks']) for r in summary['cases'])==290)
check('completed recount',len(summary['cases'])==summary['completed']==summary['planned']==23 and summary['pass_'])
for p in P.glob('CLAIMS_*_2.txt'):
    s=p.read_text(encoding='utf8'); check('document receipt '+p.name,s.rstrip().endswith('RESULT: PASS'))
result={'result':'PASS','manifest_files':len(manifest['files']),'raw_files':len(rb['files']),'original_sources':len(lock['unchanged_original_dependencies']),'archive_files':len(members),'cases':len(summary['cases']),'assertions':sum(len(r['checks']) for r in summary['cases']),'checks':len(checks),'limitations':'Independent local byte/count verification, not a second target run; generated inputs only.','details':checks}
(O/'AUDIT_BYTES.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False))
