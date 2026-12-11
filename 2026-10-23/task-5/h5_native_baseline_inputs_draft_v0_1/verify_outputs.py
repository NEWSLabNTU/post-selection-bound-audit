"""One local parse/reconciliation check, not a native/SDK or H5 test."""
import ast
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(name):return json.loads((HERE/name).read_text(encoding='utf-8'))
def write_new(name,obj):
    with (HERE/name).open('x',encoding='utf-8',newline='\n') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2,sort_keys=True,allow_nan=False);f.write('\n')

ast.parse((HERE/'summarize_inputs.py').read_text(encoding='utf-8'))
sources=j('INPUT_MANIFEST.json')['inputs']
assert all(h(Path(x['path']))==x['sha256']==x['end_sha256'] for x in sources)
initial=j('FILES.json')['files']
assert all(h(HERE/x['path'])==x['sha256'] and (HERE/x['path']).stat().st_size==x['bytes'] for x in initial)
summary=j('SUMMARY.json')
splits={}
for split in ('train','dev'):
    reg=j('PARTIAL_REGISTRY_'+split.upper()+'.json')
    assert reg['approved'] is False and reg['production_authorized'] is False
    rows=[s for r in reg['recordings'] for s in r['scenes']]
    assert all(s['recording_id']==r['recording_id'] for r in reg['recordings'] for s in r['scenes'])
    keys=[(s['recording_id'],s['actual_anchor_timestamp_us']) for s in rows]
    assert len(keys)==len(set(keys))
    n=sum(len(s['target_ids']) for s in rows if s['target_ids'] is not None)
    assert n==summary[split]['registered_targets_known_subtotal']
    assert len(rows)==summary[split]['scenes']
    assert all(len(s['target_ids'])==len(set(s['target_ids']))==s['registered_target_count'] for s in rows if s['target_ids'] is not None)
    assert sum(s['source']['sha256'] is not None for s in rows)==summary[split]['source_sha_covered_anchors']
    splits[split]={'recordings':len(reg['recordings']),'anchors':len(rows),'registered_targets_known_subtotal':n,
                   'registered_target_total':summary[split]['registered_target_total'],
                   'source_sha_covered_anchors':summary[split]['source_sha_covered_anchors']}
assert splits['train']['anchors']==69149 and splits['train']['registered_target_total']==705826
assert splits['dev']['anchors']==2915 and splits['dev']['registered_target_total'] is None
rec=j('RECORDING_SUMMARY.json')['rows']
for split in ('train','dev'):
    rr=[r for r in rec if r['split']==split]
    assert len(rr)==splits[split]['recordings']
    assert sum(r['scenes'] for r in rr)==splits[split]['anchors']
    assert sum(r['registered_targets_known_subtotal'] for r in rr)==splits[split]['registered_targets_known_subtotal']
issues=j('ISSUES.json')['lists']
issue_counts={k:len(issues.get(k,[])) for k in ('duplicate_anchor','duplicate_target','duplicate_source_path',
               'missing_anchor','extra_anchor','conflict','missing_source_artifact')}
candidate=ROOT/'autobot_native_baseline_h5_candidate_v0_2'
cm=json.loads((candidate/'FILES.json').read_text(encoding='utf-8'))
candidate_checks=[{'path':name,'expected_sha256':sha,'actual_sha256':h(candidate/name)} for name,sha in cm['files'].items()]
assert all(x['expected_sha256']==x['actual_sha256'] for x in candidate_checks)
receipt={'status':'LOCAL_METADATA_RECONCILIATION_ONLY','exit_code':0,'splits':splits,
    'issues_counts':issue_counts,'input_files_sha_reverified':len(sources),
    'original_H5_candidate_manifest_sha256':h(candidate/'FILES.json'),
    'original_H5_candidate_files_unchanged':candidate_checks,
    'source_scene_read':False,'server_connection':False,'H5_execution':False,'budget_execution':False,
    'scope_note':'Registered expected target IDs are verified against existing A and conversion metadata; not actual H5/native target measurements.'}
write_new('FINAL_PARSE_CHECK.json',receipt)
write_new('DELIVERY_FILES.json',{'status':'DRAFT_NOT_EXECUTION_AUTHORIZATION',
    'files':[{'path':p.name,'sha256':h(p),'bytes':p.stat().st_size} for p in sorted(HERE.iterdir())
             if p.is_file() and p.name!='DELIVERY_FILES.json']})
print(json.dumps({k:v for k,v in receipt.items() if k!='original_H5_candidate_files_unchanged'},sort_keys=True))
print('DELIVERY_FILES_SHA256='+h(HERE/'DELIVERY_FILES.json'))
