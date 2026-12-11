import hashlib,json,time
from pathlib import Path
r=Path('outputs/power_capacity_audit_v1');r.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
files=['PROTOCOL.md','power.py','capacity.py','SF_utils.py','WF_utils.py','SF_wf_dataset.py','WF_wf_dataset.py','scenario_utils.py','nuplan_scenario_queries.py','nuplan_scenario.py']
reg=dict(schema=1,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),scientific_sources_SHA256={n:sha(r/n) for n in files},source_scope_SHA256=sha(Path('outputs/local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json')),partition_SHA256=sha(Path('outputs/data_expansion_audit_v1/NEW_DATA_PARTITION.json')),scope='User-authorized CPU-only old-data power and new-capacity counts; sealed count-only amendment',capacity_queries_started=False,cap_before_count_distribution=20,spacing_seconds=15,model_operations_allowed=False,new_labels_allowed=False)
p=r/'REGISTRATION.json'
assert not p.exists(),'Never overwrite original preregistration'
p.write_text(json.dumps(reg,indent=2),encoding='utf-8')
remote='/root/autodl-tmp/power_capacity_audit_v1'
j=[dict(action='put',local=str((r/n).resolve()),remote=remote+'/'+n) for n in files+['REGISTRATION.json']]
j.append(dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python '+remote+'/capacity.py > '+remote+'/capacity.log 2>&1'))
for n in ['CAPACITY.json','development_anchors.csv']:j.append(dict(action='get',local=str((r/n).resolve()),remote=remote+'/'+n))
Path('work/power_capacity_run.json').write_text(json.dumps(j),encoding='utf-8')
print('REGISTERED_BEFORE_CAPACITY_COUNTS',sha(p))
