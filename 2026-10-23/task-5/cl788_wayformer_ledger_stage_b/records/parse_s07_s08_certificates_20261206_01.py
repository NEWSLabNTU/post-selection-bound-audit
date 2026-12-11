"""Parse one saved observation and estimate unfinished certificate predictions only."""
from pathlib import Path
from datetime import datetime
import json
D=Path(__file__).parent
lines=(D/'S07_S08_CERTIFICATES_20261206_01_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
rows=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith('CL788_CERTIFICATE_STATUS ')]
if len(rows)!=1:raise ValueError('one original certificate observation required')
r=rows[0];summary=dict(observed_at=r['at'],seeds={})
for seed,s in r['seeds'].items():
    cs=s['certificates'];c=cs[-1] if cs else None
    v=dict(scope_alive=s['scope_alive'],scope_terminal=s['scope_terminal'],delivered_access_check=s.get('delivered_access_check'),
        certificate_launch=c['launch'] if c else None,certificate_parent_alive=c['parent_alive'] if c else None,
        certificate_terminal=c['terminal'] if c else None,certificate_progress=c['ledger'] if c else None,
        audit=c['audit'] if c else None,packing=c['packing'] if c else None,original_stderr=s.get('original_stderr_tail'),
        scope_stdout_tail=s.get('scope_stdout_tail'))
    if c:
        p=c['ledger'];marker=p['complete'];v['index_matches_complete']=bool(marker and p.get('INDEX.json',{}).get('sha256')==marker['ledger_sha256'])
        v['action_percent']=100*p['actions']/p['expected_actions']
        speed=p['commit_rates']['3600']['committed_actions_per_second']
        eta=(p['expected_actions']-p['actions'])/speed if marker is None and speed>0 else None
        v['recent_hour_actions_per_second']=speed;v['eta_prediction_seconds']=eta
        v['eta_prediction_finish']=datetime.fromtimestamp(r['snapshot_epoch']+eta).astimezone().isoformat(timespec='seconds') if eta is not None else None
    summary['seeds'][seed]=v
with (D/'S07_S08_CERTIFICATES_20261206_01_SUMMARY.json').open('x',encoding='utf-8') as f:json.dump(summary,f,sort_keys=True,indent=2);f.write('\n')
print('OBSERVED_AT',summary['observed_at'])
for seed,s in summary['seeds'].items():
    print(seed,json.dumps({k:v for k,v in s.items() if k not in ('scope_stdout_tail','certificate_launch')},sort_keys=True))
    print(seed,'CERTIFICATE_LAUNCH',json.dumps(s['certificate_launch'],sort_keys=True))
    print(seed,'SCOPE_STDOUT_TAIL',s['scope_stdout_tail'])
