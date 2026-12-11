"""Recover exact original log bytes and summarize the stored stop receipt offline."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
status_path=task/'records/CL807_S06_STATUS_20261204_01_RAW.txt'
evidence_path=task/'records/CL807_S06_EXIT_EVIDENCE_20261204_01_RAW.txt'
status_lines=status_path.read_text(encoding='utf-8-sig').splitlines()
lines=evidence_path.read_text(encoding='utf-8-sig').splitlines()
status=json.loads(next(s.split(' ',1)[1] for s in status_lines if s.startswith('CL807_S06_UPDATED_STATUS_ETA ')))
assert '[ssh_log] #1981 host=10.2.15.142 rc=0' in status_lines
assert '[ssh_log] #1982 host=10.2.15.142 rc=0' in lines
logs=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith('CL807_S06_ORIGINAL_LOG ')]
copied=[]
for row in logs:
    raw=row['raw_text'].encode('utf-8')
    assert len(raw)==row['bytes'] and sha256(raw).hexdigest()==row['sha256']
    name='S06_STOP_20261204_01_'+Path(row['path']).name
    out=task/'records'/name
    with out.open('xb') as f:f.write(raw)
    copied.append(dict(local=str(out),remote=row['path'],sha256=row['sha256'],bytes=len(raw)))
receipts=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith('CL807_S06_EXIT_EVIDENCE ')]
guard=next(r for r in receipts if r['path'].endswith('/N1b_a0_S.gpu.json'))
exitrec=next(r for r in receipts if r['path'].endswith('/exit.txt'))
g=guard['data'];ended=datetime.fromisoformat(g['ended'])
last=g['last_samples'][-1];source=datetime.fromtimestamp(last['source_mtime'],tz=ended.tzinfo)
summary=dict(observed_at=status['observed_at'],run_release_sha256=status['release_sha256'],
    finished_shares=status['finished_shares'],total_shares=status['total_shares'],finished_names=status['finished_share_names'],
    stopped_share=status['current_share']['name'],committed_windows=status['current_share']['committed_windows'],
    required_windows=status['current_share']['required_windows'],window_fraction=status['current_share']['committed_windows']/status['current_share']['required_windows'],
    committed_actions=status['committed_actions'],overall_action_fraction=status['overall_action_fraction'],
    parent_exit_code=status['exit_code'],child_exit_code=75,launcher_alive=status['launcher_alive'],
    guard_ended_at=g['ended'],parent_exit_record_mtime=exitrec['mtime'],stop_reason=g['reason'],
    last_recorded_timing_mtime=source.isoformat(timespec='milliseconds'),age_seconds_at_stop=(ended-source).total_seconds(),
    last_recorded_ratio=last['ratio'],last_recorded_guard_exceeded=last['guard_exceeded'],
    partial_share_forward_actions=g['actions'],partial_share_committed_actions=status['current_share']['committed_actions'],
    final_manifest_exists=status['manifest_exists'],ETA=None,
    ETA_reason='The original parent has stopped with exit 1 after child exit 75; previous running-job projections do not apply. No restart is authorized by the read-only status request.',
    root_cause_limit='The receipt establishes the stale-timing guard as the immediate stop. Why the bound MTR timing source stopped updating is not established by this read-only CL807 evidence.',
    original_log_copies=copied)
out=task/'records/S06_STOP_SUMMARY_20261204_01.json'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(summary,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print('CL807_S06_STOP_SUMMARY',json.dumps(summary,ensure_ascii=False,sort_keys=True))
print('CL807_S06_STOP_SUMMARY_SHA',sha256(out.read_bytes()).hexdigest())
