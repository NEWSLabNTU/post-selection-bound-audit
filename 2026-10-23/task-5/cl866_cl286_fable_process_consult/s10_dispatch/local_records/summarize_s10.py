"""Summarize fixed saved evidence, including pending append files omitted by the first inventory classifier.
No execution, source change or change to the original case predicates. A pending record is linked
to the authorized synthetic journal iff its original prefix, entry bytes, entry digest and number
match the retained journal. Preserve POSTRUN_EVIDENCE.json as produced.
"""
from pathlib import Path
import base64, hashlib, json
from datetime import datetime, timezone, timedelta

HERE=Path(__file__).resolve().parent
T5=HERE.parents[2]
PROJECT=T5/'cl286_noise_controls_execution'
S9=PROJECT/'c849/s9_ack_contract_01'
ACTIVE=PROJECT/'c849F4aS8'
sha=lambda b:hashlib.sha256(b).hexdigest()
audit=json.loads((HERE/'POSTRUN_EVIDENCE.json').read_bytes())
journal=(ACTIVE/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').read_bytes()
rows=[]
for change in audit['preservation'][str(ACTIVE)]['changes']:
    if change['classification']!='outside intended writes':continue
    name=change['name']; p=ACTIVE/name
    row={'path':name,'kind':change['kind'],'expected':'new pending append matching retained synthetic journal'}
    if change['kind']=='new' and name.startswith('task/access_log_pending/') and p.is_file():
        d=json.loads(p.read_bytes()); entry=base64.b64decode(d['entry_base64'],validate=True); offset=d['original_length']
        row['observed']={'prefix_matches':sha(journal[:offset])==d['original_sha256'],
                         'entry_digest_matches':sha(entry)==d['entry_sha256'],
                         'journal_segment_matches':journal[offset:offset+len(entry)]==entry,
                         'number_filename_matches':p.name=='%06d.json'%d['number']}
        row['matched']=all(row['observed'].values())
    else:row['matched']=False
    rows.append(row)
cases={}
for name,case in audit['cases'].items():
    cases[name]={'evidence':case['evidence'],'rc':case.get('rc')}
    if 'generations' in case:
        cases[name]['generations']=[{'generation':g['generation'],'status':g['terminal']['status'],
          'roles':len(g['spawns']),'exits':g['exit_checks'],'evidence_complete':g['evidence_complete'],
          'negative_controls':len((g.get('controls') or {}).get('negative',[])),
          'inherited':g['inherited_s9']} for g in case['generations']]
        cases[name]['report_sha256']=(case.get('result') or {}).get('report_sha256')
        cases[name]['comparison']=case.get('final_comparison')
    else:cases[name]['missing_checks']=case.get('missing_checks')
commands={}
for name,c in audit['commands'].items():
    times={}
    for side in ('before','after'):
        d=c.get(side) or {}
        if 'at' in d:times[side]=datetime.fromtimestamp(d['at'],timezone(timedelta(hours=8))).isoformat()
    commands[name]={'rc':(c.get('after') or {}).get('rc'),'times':times}
out={'cases':cases,'commands':commands,'wrapper':audit['wrapper'],
     'candidate_comparison':{'expected_all_match':True,'observed_all_match':all(r['match'] for r in audit['candidate_members']),
                             'members':len(audit['candidate_members'])},
     'preservation':[{'root':root,'unchanged_entries':value['unchanged'],'changes':len(value['changes']),
                     'unclassified':sum(c['classification']=='outside intended writes' for c in value['changes'])}
                    for root,value in audit['preservation'].items()],
     'pending_append_rows':rows,
     'aggregate_present':audit['aggregate'] is not None,
     'first_nonzero_command':audit['first_nonzero_command']}
with (HERE/'S10_EVIDENCE_SUMMARY.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps({'cases':{k:v['evidence'] for k,v in cases.items()},
                  'pending_append_rows':len(rows),'pending_all_linked':all(r['matched'] for r in rows),
                  'candidate_comparison':out['candidate_comparison'],'commands':commands}))
