"""Record the observed SSH reset from existing local files only; no server call."""
from pathlib import Path
import datetime,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
raw=R/'p12_p9_r1_query.stdout.txt';rows=[json.loads(l) for l in raw.read_text(encoding='utf-8').splitlines() if l.startswith('{')]
complete=[r for r in rows if r.get('kind')=='P12_result'];progress=[r for r in rows if r.get('kind')=='P12_progress'];begins=[r for r in rows if r.get('kind')=='P12_begin']
ex=json.loads((R/'p12_p9_r1_query.exit.json').read_bytes());after=json.loads((R/'p12_p9_r1.after.json').read_bytes());before=json.loads((R/'p12_p9_r1.before.json').read_bytes())
tz=datetime.timezone(datetime.timedelta(hours=8))
names=['p12_p9_query.stdout.txt','p12_p9_query.stderr.txt','p12_p9_query.exit.json','p12_path_raw.stdout.txt','p12_path.source.json','p12_query_r1.diff','p12_query_r1.reason.json','p12_p9_r1_query.stdout.txt','p12_p9_r1_query.stderr.txt','p12_p9_r1_query.exit.json','p12_p9_r1.before.json','p12_p9_r1.after.json']
result=dict(status='STOPPED_INCOMPLETE_SSH_CONNECTION_RESET',written_at=datetime.datetime.now(tz).isoformat(),exit_at=datetime.datetime.fromtimestamp(ex['at'],tz).isoformat(),ssh_rc=ex['rc'],stderr=(R/'p12_p9_r1_query.stderr.txt').read_text(encoding='utf-8').strip(),P12_completed=complete,P12_completed_cases=len(complete),P12_completed_action_rows=sum(r['actions'] for r in complete),P12_completed_window_rows=sum(r['windows'] for r in complete),P12_completed_action_fields=sum(r['actions']*r['action_columns'] for r in complete),P12_completed_window_metadata_fields=sum(r['windows']*r['window_metadata_columns'] for r in complete),last_progress=progress[-1] if progress else None,last_case_begin=begins[-1] if begins else None,final_results_received=sum(r.get('kind')=='FINAL_RESULT' for r in rows),P9_results_received=sum(r.get('kind')=='P9_result' for r in rows),query_driver_elapsed_seconds=ex['at']-before['at'],scripts_unchanged=after['unchanged'],remote_state_after_disconnect='not queried; unknown; do not infer absence or completion',additional_remote_queries_after_failure=0,reruns_after_failure=0,later_tests_started=False,first_five_results_retained=True,raw_files={str(R/n):sha(R/n) for n in names},local_synthetic_roots={str(B/n):(B/n).exists() for n in ('p2c540_01','p3c540_01')},requested_next_ruling='Whether to permit read-only process diagnosis and a new query limited to the incomplete sixth case plus P9; do not rerun the five completed cases or any old a-j preflight.')
with (R/'STOP_CL540_STAGE2.json').open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
table='| Seed | Amplitude index | Windows | Action rows | Seconds | Result |\n|---|---|---:|---:|---:|---|\n'
for row in complete:table+='| '+row['seed']+' | '+str(row['amplitude_index'])+' | '+str(row['windows'])+' | '+str(row['actions'])+' | '+format(row['seconds'],'.3f')+' | PASS |\n'
with (C/'P12_COMPLETED_TABLE.txt').open('x',encoding='utf-8') as f:f.write(table)
print(json.dumps({k:v for k,v in result.items() if k not in ('raw_files','P12_completed')},ensure_ascii=False,indent=2))
