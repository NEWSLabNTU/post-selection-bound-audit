"""Read first outputs and retain final identity/process-disposition evidence, without SSH."""
from pathlib import Path
import hashlib,json,os
R=Path(__file__).resolve().parent;T5=R.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
start=json.loads((R/'records/STEP0.json').read_bytes())
candidate=[]
for row in start['candidate_members']:
    got=sha(Path(row['path']));candidate.append(dict(path=row['path'],before=row['observed'],after=got,match=got==row['observed']))
pins=json.loads((R/'records/EXECUTION_PINS.json').read_bytes())['pins']
preservation=[dict(path=p,before=s,after=sha(R/p),match=s==sha(R/p)) for p,s in pins.items()]
rec=R/'ssh_records_retry_01'
commands=[]
for p in sorted(rec.glob('*.before.json')):
    stem=p.name[:-len('.before.json')];after=rec/(stem+'.after.json')
    commands.append(dict(stem=stem,before=json.loads(p.read_bytes()),after=json.loads(after.read_bytes()) if after.exists() else None,
      stdout_sha256=sha(rec/(stem+'.stdout.txt')),stderr_sha256=sha(rec/(stem+'.stderr.txt'))))
prepared=[]
for line in (rec/'03_prepare_once.stdout.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('P14_PREPARED '):
        row=json.loads(line[len('P14_PREPARED '):]);row.pop('archive_base64');prepared.append(row)
local=T5/'cl286_noise_controls_execution/c849F4a'
calls=json.loads((local/'records/native_calls.json').read_bytes())
guard=(R/'f4_guard.py').read_text(encoding='utf-8').splitlines()
error=(rec/'F4a.stderr.txt').read_text(encoding='utf-8',errors='replace')
summary=dict(candidate_members=candidate,pins=preservation,commands=commands,prepared=prepared,local_native_calls=calls,
 local_native_after=json.loads((local/'records/native.after.json').read_bytes()),
 primary_return=(R/'records/RUN_S7_RETRY_01.exit.txt').read_text(encoding='utf-8-sig').strip(),
 error=error,guard_source=guard,os_devnull=repr(os.devnull),
 interpreter_note='The exception arose in the audit hook while subprocess opened DEVNULL, before Windows Popen could create this SSH child.',
 local_execution_files=[dict(path=str(p.relative_to(local)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(local.rglob('*')) if p.is_file()])
with (R/'records/RETRY_CLOSEOUT.json').open('x',encoding='utf-8') as f:json.dump(summary,f,indent=2)
assert all(r['match'] for r in candidate+preservation)
print(json.dumps(dict(candidate_members=len(candidate),unchanged=True,prepared_cases=[r['case'] for r in prepared],phases=[(r['stem'],r['after']['rc'] if r['after'] else None) for r in commands],local_native_labels=[r['label'] for r in calls],os_devnull=repr(os.devnull),primary_return=summary['primary_return']),indent=2))
