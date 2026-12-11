"""Combine five retained complete cases with the one resumed case; no rerun."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def records(p):return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.startswith('{')]
old=R/'p12_p9_r1_query.stdout.txt';new=R/'p12_p9_vpn_resume_query.stdout.txt';retained=[r for r in records(old) if r.get('kind')=='P12_result'];finals=[r for r in records(new) if r.get('kind')=='FINAL_RESULT'];assert len(finals)==1
v=finals[0];exit_record=json.loads((R/'p12_p9_vpn_resume_query.exit.json').read_bytes());after=json.loads((R/'p12_p9_vpn_resume.after.json').read_bytes());plan=json.loads((R/'P12_VPN_RESUME_PLAN.json').read_bytes())
assert sha(old)==plan['original_raw_sha256'] and retained==plan['adopted_completed_cases']
assert exit_record['rc']==0 and after['rc']==0 and after['unchanged'] and v['error'] is None
assert len(v['P12'])==1 and (v['P12'][0]['seed'],v['P12'][0]['amplitude_index'])==('20261008',1)
combined=retained+v['P12'];keys={(r['seed'],r['amplitude_index']) for r in combined}
assert len(combined)==len(keys)==6 and keys=={(s,a) for s in ('20261006','20261007','20261008') for a in (0,1)} and all(r['passed'] for r in combined)
assert len(v['P9'])==3 and all(r['passed'] and len(r['comparisons'])==4 and all(c['equal'] for c in r['comparisons']) for r in v['P9'])
summary=dict(at=time.time(),passed=True,P12_cases=6,retained_completed_cases=5,resumed_completed_cases=1,action_rows=sum(r['actions'] for r in combined),window_rows=sum(r['windows'] for r in combined),action_key_fields=sum(r['actions']*r['action_columns'] for r in combined),window_metadata_fields=sum(r['windows']*r['window_metadata_columns'] for r in combined),P9_comparisons=sum(len(r['comparisons']) for r in v['P9']),P12=combined,P9=v['P9'],source_outputs={str(p):sha(p) for p in (old,new)},script_sha256=sha(Path(__file__)),network_stop_record='historical only; user subsequently instructed continued work',full_sequences_restarted=0)
with (R/'P12_P9_RESUMED_RESULT.json').open('x',encoding='utf-8') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k not in ('P12','P9')},ensure_ascii=False))
