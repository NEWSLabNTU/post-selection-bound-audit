"""Extract only final aggregate and expressly required audit records, preserving STOP03 evidence."""
import argparse,base64,hashlib,json,re
from pathlib import Path,PurePosixPath
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('stdout');a=ap.parse_args()
allowed={'RUN_STATE.md','INPUT_SUMMARY.json','RUNTIME_BINDINGS.json','INPUT_PROCESS_ACCESS.jsonl','STORAGE_POLICY.json',
         'SUPP04_DEPLOYMENT_AUDIT.json','FINAL_AUDIT_SUPP04.json'}
for seed in [20261007,20261008]:
    allowed.update(['gate_%d.json'%seed,'summary_%d.json'%seed,'WOMD_TRUTH_ACCESS_%d.jsonl'%seed,
                    'ledger_%d/SUMMARY.json'%seed,'scores_%d/SUMMARY.json'%seed])
out=P/'aggregate_results_supp04';out.mkdir(exist_ok=True);count=0
for line in Path(a.stdout).read_text(encoding='utf-8').splitlines():
    if not line.startswith('AGGREGATE_FILE '):continue
    item=json.loads(line.split(' ',1)[1]);name=item['name'];rel=PurePosixPath(name)
    assert not rel.is_absolute() and '..' not in rel.parts
    launch=re.fullmatch(r'LAUNCH_2026100[78]_(gate|ledger|score|stats)(_resume_[0-9]+)?\.json',name)
    trace=re.fullmatch(r'TRACEBACK_seed_2026100[78]_(gate|ledger|score|stats)_resume_[0-9]+\.log\.txt',name)
    assert name in allowed or launch or trace or (len(rel.parts)==1 and name.startswith(('DONE_','STOP_')))
    data=base64.b64decode(item['base64']);assert hashlib.sha256(data).hexdigest()==item['sha256']
    dest=out.joinpath(*rel.parts);dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:f.write(data)
    count+=1
print('Verified final aggregate/audit artifacts:',count)
