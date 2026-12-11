from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent;T=C.parent;W=T.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,v):p.write_bytes((json.dumps(v,indent=2)+'\n').encode())
before=json.loads((C/'INPUT_HASHES_BEFORE.json').read_bytes())
after={p:sha(W/p) for p in before}
for p in before:
    if not p.endswith('RELEASE_PROCEDURE_AMENDMENT_04.md'):assert before[p]==after[p]
put(C/'INPUT_HASHES_AFTER.json',after)
old=(C/'RELEASE_PROCEDURE_BEFORE.md').read_bytes()
new=(T/'RELEASE_PROCEDURE_AMENDMENT_04.md').read_bytes()
rules=(C/'ADDED_OPERATOR_RULES.md').read_bytes()
assert new.count(rules)==1 and new.replace(rules,b'',1)==old
desktop=T/'amendment04_work/revision04_fixture/remaining_results.json'
d=json.loads(desktop.read_bytes())
assert d['passed'] and len(d['assertions'])==97 and all(a['passed'] for a in d['assertions'])
assert len(d['not_run_link_cases'])==3
pending=T/'access_log_pending'
assert pending.is_dir() and not list(pending.iterdir())
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
cfg=json.loads((Path(identity['task_root'])/'amendment04/config.json').read_bytes())
data=cfg['paths']['data']
remote=identity['remote_work']
assert not data.startswith(remote+'/') and data!=remote
defect=dict(id='R05-SYNTHETIC-CONTINUATION-OUTSIDE-REHEARSAL',classification='confirmed source/config path mapping; unsafe write not executed',
    remote_work=remote,bound_data=data,expected_synthetic_outputs=remote+'/preflight_runs/<run-id>/h_attempts/<attempt>/rehearsal/synthetic_outputs',
    actual_continuation_destination=data+'/continuation/<directory-freeze-binding-token>/<role>.result.json',
    code_chain=['cl286_preflight.py:517 sets only roles.output_data','cl286_preflight.py:596 calls run_role',
                'cl286_truth.py:679 always calls persist_role_result in finally, including result=None',
                'cl286_truth.py:88-97 selects cfg.paths.data and writes continuation payload there'],
    proposed_smallest_change='Pass an explicit synthetic continuation output root, bound beneath the current disposable preflight attempt, into persistence; retain the production DATA default and read-only prediction input paths for real runs. Review/test before any change.',
    production_code_changed=False,write_executed=False,
    response='Stopped only verified own PID 1452416 during preflight a before h; runs 2 and 3 share this path and are not independent.')
put(C/'OBSERVED_ISOLATION_DEFECT.json',defect)
latest=sorted((C/'remote_observations').glob('*.json'))[-1]
final=json.loads((C/'FINAL_REMOTE_CHECKS.json').read_bytes())
assert all(not r['same_process'] and not r['group_present'] and not r['starter_present'] for r in final['runs'])
summary=dict(input_count=len(before),unchanged_protected_inputs=len(before)-1,procedure_only_two_rules_added=True,
    desktop_assertions=97,desktop_passed=True,removed_link_cases=3,planned_server_runs=3,completed_planned_runs=0,
    actual_remote_attempts=2,fixture_failed_remote_attempts=1,operator_stopped_baseline_attempts=1,
    blockers=['native Windows reconnect evidence path exceeds MAX_PATH','synthetic role continuation output still selects production DATA'],
    remote_processes_remaining=0,real_pending_empty=True,latest_observation=str(latest),
    truth_sentinel_counts={r['run_id']:r['sentinel_calls'] for r in final['runs']},
    sentinel_limit='Interrupted baseline has no final PREFLIGHT report/counter; both attempts remained at a, no h attempts or role markers exist.',
    gpu_policy='nice19 and idle I/O verified for running candidate; no GPU step reached')
put(C/'FINAL_SUMMARY.json',summary)
put(C/'WORK_STATUS.json',dict(status='stopped_as_dispatched',active_controller_pid=None,active_remote_pid=None,**summary))
print(json.dumps(summary))
