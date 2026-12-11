"""New minimal delivery; historical bundles/large fixtures are neither copied nor deleted."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(source,relative,dest):
    target=dest/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
def main():
    dest=ROOT/'delivery';dest.mkdir()
    for folder in ('code','reports','server_evidence'):
        for p in (ROOT/folder).rglob('*'):
            if p.is_file():put(p,Path(folder)/p.relative_to(ROOT/folder),dest)
    for name in ('prepare_package.py','server_run.py','launch_isolated.py','read_progress.py','verify_finished_readonly.py','publish_minimal.py'):
        put(ROOT/name,name,dest)
    for p in (ROOT/'tests').glob('*.py'):put(p,Path('tests')/p.name,dest)
    for src,name in ((ROOT/'tests/regression_01/RESULT.json','D_CLI_14_CASES.json'),(ROOT/'local_accounting_run04/RESULT.json','LOCAL_ACCOUNTING_RPC.json')):
        put(src,Path('reports')/name,dest)
    evidence=ROOT/'server_evidence';plan=json.loads((evidence/'config/PLAN.json').read_text());ledger=json.loads((evidence/'bootstrap/ledger_final.json').read_text())
    entry=sha(ROOT/'code/production_cli.py')
    handoff={'schema':'task-d-real-tiny-e2e-handoff-v0.26','status':'REAL_TWO_TINY_BATCH_E2E_PASS_PRODUCTION_ENVELOPE_PENDING',
      'entry':'code/production_cli.py','entry_sha256':entry,'report':'reports/REPORT.md',
      'actual_plan':{'path':'server_evidence/config/PLAN.json','sha256':sha(evidence/'config/PLAN.json'),'mode':plan['mode']},
      'actual_final':{'path':'server_evidence/run/FINAL.json','sha256':sha(evidence/'run/FINAL.json')},
      'formal_20_plan_sha256_unchanged':'ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4',
      'actual_results':{'scenarios':4,'recordings':4,'batch_target_counts':[42,36],'eligible_ego_targets':[2,2],'scene_sdc':[2,2],
        'missing':0,'unexpected':0,'duplicates':0,'unmapped':0,'native_fileobj_h5':True,'actual_C_E_calls':True,'mock_dispatch':False,
        'recording_commits':4,'index_commits':2,'h5_commits':2,'control_file_commits':53,'all_committed':len(ledger['reservations']),
        'unsettled':sum(r['state'] in ('HELD','ACTIVE') for r in ledger['reservations']),'total_committed_bytes':70721536},
      'authorization':{k:False for k in ('production','continuation','wayformer','full_h5','training')},
      'production_unchanged':True,'isolated_scheduler_exited':True,'all_test_workers_exited':True,'C_E_files_modified':False,
      'blocked_action':'Formal production continuation, not the completed isolated E2E',
      'blocker_status':'PENDING_INTERFACE_NOT_DENIED_NOT_UNCERTAIN',
      'blockers':['E v0.12 rejects production mode and production ledger/socket; owner must add explicit reviewed external-approval envelope, not bypass isolation checks.',
        'Bind final formal executable plan/config and recheck real exact old HELD admission on isolated copy; this E2E used an empty test ledger.'],
      'dependencies':{'C':'task_C_v1_8','E':'task_E/v0_12_tiny_artifact_binding','A_sha256':'355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3',
        'server_package_files':'server_evidence/package/FILES.json','actual_server_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d26_e2e_a2'},
      'h5_preserved_on_server':True,'raw_H5_or_trajectory_pickle_downloaded':False,'production_ledger_raw_downloaded':False}
    (dest/'HANDOFF.json').write_text(json.dumps(handoff,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    files={p.relative_to(dest).as_posix():sha(p) for p in dest.rglob('*') if p.is_file()}
    (dest/'VERSION_MANIFEST.json').write_text(json.dumps({'files':files},indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in dest.rglob('*') if p.is_file()),'handoff_sha256':sha(dest/'HANDOFF.json'),'manifest_sha256':sha(dest/'VERSION_MANIFEST.json')}))
if __name__=='__main__':main()
