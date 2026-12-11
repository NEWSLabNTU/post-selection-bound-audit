from pathlib import Path
import json,datetime
R=Path(__file__).resolve().parent;rec=R/'ssh_records_retry_01'
out=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),phases=[])
for path in sorted(rec.glob('*.after.json')):
    out['phases'].append(dict(name=path.stem,record=json.loads(path.read_bytes())))
prep=rec/'03_prepare_once.stdout.txt'
if prep.exists():
    names=[]
    for line in prep.read_text(encoding='utf-8').splitlines():
        if line.startswith('P14_PREPARED '):
            try:row=json.loads(line[len('P14_PREPARED '):]);names.append(row['case'])
            except json.JSONDecodeError:pass
    out['prepared_cases']=names
for name in ('F4a','F4b','F4c','F4d','F4e','F4old','F4main'):
    p=rec/(name+'.stdout.txt')
    if p.exists():out[name]=[line for line in p.read_text(encoding='utf-8').splitlines() if line.startswith(('F4_PROGRESS ','MAIN_MODULE_PASS '))][-3:]
for path in rec.glob('*.stderr.txt'):
    if path.stat().st_size:out[path.name]=path.read_text(encoding='utf-8',errors='replace')[-2500:]
print(json.dumps(out,indent=2))
