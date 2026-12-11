"""Summarize one saved read-only certificate observation, with scoped ETA."""
from pathlib import Path
from datetime import datetime
import json
D=Path(__file__).parent
lines=(D/'S07_S08_CERTIFICATES_20261206_02_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
rows=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith('CL788_CERTIFICATE_STATUS ')]
if len(rows)!=1:raise ValueError('one original certificate observation required')
r=rows[0];summary=dict(observed_at=r['at'],seeds={})
for seed,s in r['seeds'].items():
    c=s['certificates'][-1] if s['certificates'] else None
    v=dict(scope_alive=s['scope_alive'],scope_terminal=s['scope_terminal'],delivered_access_check=s.get('delivered_access_check'),
        certificate_launch=c['launch'] if c else None,certificate_parent_alive=c['parent_alive'] if c else None,
        certificate_terminal=c['terminal'] if c else None,certificate_progress=c['ledger'] if c else None,
        audit=c['audit'] if c else None,packing=c['packing'] if c else None,original_stderr=s.get('original_stderr_tail'))
    if c:
        p=c['ledger'];marker=p['complete'];v['index_matches_complete']=bool(marker and p.get('INDEX.json',{}).get('sha256')==marker['ledger_sha256'])
        v['action_percent']=100*p['actions']/p['expected_actions']
        v['recent_hour_actions_per_second']=p['commit_rates']['3600']['committed_actions_per_second']
        speed=v['recent_hour_actions_per_second']
        running=c['parent_alive'] and not (c['terminal'] and c['terminal'].get('status')=='stopped')
        eta=(p['expected_actions']-p['actions'])/speed if marker is None and running and speed>0 else None
        v['eta_prediction_seconds']=eta
        v['eta_prediction_finish']=datetime.fromtimestamp(r['snapshot_epoch']+eta).astimezone().isoformat(timespec='seconds') if eta is not None else None
        v['eta_scope']='Window prediction commits only, using last-hour committed action count; excludes final index, serial audit, comparison/access_check and any investigation.'
        v['completed_worker_receipts']=len(c['parallel_worker_results'])
    summary['seeds'][seed]=v
with (D/'S07_S08_CERTIFICATES_20261206_02_SUMMARY.json').open('x',encoding='utf-8') as f:json.dump(summary,f,sort_keys=True,indent=2);f.write('\n')
print('OBSERVED_AT',summary['observed_at'])
for seed,v in summary['seeds'].items():print(seed,json.dumps(v,sort_keys=True))
