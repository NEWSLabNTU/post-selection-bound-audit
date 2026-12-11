"""Scheduling projections from the one authorized status snapshot; no remote polling."""
from datetime import datetime,timedelta
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
source=task/'records/CL807_S06_COMPLETION_FORECAST_ONCE_RAW.txt'
lines=source.read_text(encoding='utf-8-sig').splitlines()
observed=json.loads(next(s.split(' ',1)[1] for s in lines if s.startswith('CL807_S06_ONCE_COMPLETION_FORECAST ')))
cost_path=task/'final_delivery_20261203/COST_ESTIMATE.json'
assert sha256(cost_path.read_bytes()).hexdigest()=='039978282fb01d5bc7ddeb96d2b00ddb0b8b12989a116259c844bed91d4c3879'
cost=json.loads(cost_path.read_bytes());start=datetime.fromisoformat(observed['run_started_at'])
total_seconds=cost['actions_per_seed']/observed['effective_actions_per_second']
result=dict(observation=observed,actions_per_seed=cost['actions_per_seed'],
    same_action_rate_total_hours=total_seconds/3600,
    same_action_rate_remaining_hours=(total_seconds-observed['elapsed_seconds'])/3600,
    same_action_rate_ETA=(start+timedelta(seconds=total_seconds)).isoformat(timespec='seconds'),
    assumptions='All future methods/amplitudes/versions sustain the currently observed first N1 R effective action rate; their actual speeds are not measured yet. No interruption is assumed. This is a scheduling estimate, not a confidence interval.',
    alternative_rehearsal_cost_scaled_ETA=observed.get('scaled_ETA'),
    older_unadjusted_rehearsal_ETA=observed['prior_rehearsal_ETA'],
    source_sha256=sha256(source.read_bytes()).hexdigest())
out=task/'records/S06_ETA_ONE_SHOT.json'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print('CL807_S06_ETA_ONE_SHOT',json.dumps(result,sort_keys=True))
print('CL807_S06_ETA_ARTIFACT_SHA',sha256(out.read_bytes()).hexdigest())
