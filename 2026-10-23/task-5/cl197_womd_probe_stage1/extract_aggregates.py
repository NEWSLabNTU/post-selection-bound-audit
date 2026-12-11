"""Extract explicitly allowlisted aggregate/required audit artifacts from an SSH log."""
import argparse,base64,hashlib,json
from pathlib import Path,PurePosixPath
HERE=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('stdout');args=ap.parse_args()
allowed={'RUN_STATE.md','INPUT_SUMMARY.json','RUNTIME_BINDINGS.json','INPUT_PROCESS_ACCESS.jsonl','STORAGE_POLICY.json'}
allowed.update(['STOP03_AUDIT.json','STOP03_SCORE_TRACEBACK.txt'])
for seed in [20261007,20261008]:
    allowed.update(['gate_%d.json'%seed,'summary_%d.json'%seed,'LAUNCH_%d.json'%seed,
        'WOMD_TRUTH_ACCESS_%d.jsonl'%seed,'ledger_%d/SUMMARY.json'%seed])
    allowed.update('LAUNCH_%d_%s.json'%(seed,stage) for stage in ['gate','ledger','score','stats'])
out=HERE/'aggregate_results';out.mkdir(exist_ok=True)
count=0
for line in Path(args.stdout).read_text(encoding='utf-8').splitlines():
    if not line.startswith('AGGREGATE_FILE '):continue
    row=json.loads(line[len('AGGREGATE_FILE '):]);name=row['name'];rel=PurePosixPath(name)
    assert not rel.is_absolute() and '..' not in rel.parts
    assert name in allowed or (len(rel.parts)==1 and name.startswith(('DONE_','STOP_')))
    data=base64.b64decode(row['base64']);assert hashlib.sha256(data).hexdigest()==row['sha256']
    dest=out.joinpath(*rel.parts);dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:f.write(data)
    count+=1
print('Verified aggregate/audit files extracted:',count)
