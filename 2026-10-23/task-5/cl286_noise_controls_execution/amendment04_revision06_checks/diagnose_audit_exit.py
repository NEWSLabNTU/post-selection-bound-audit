from pathlib import Path
import json,time
from remote import execute

script=r'''
from pathlib import Path
import datetime,json
root=Path('/home/thsxw/cl131/cl286_rehearsal241_02/audit')
out=[]
for path in sorted(root.glob('*.command.json')):
    record=json.loads(path.read_bytes())
    if record['rc']==0:continue
    prefix=path.name[:-len('.command.json')]
    parts=[]
    for candidate in sorted(root.glob(prefix+'.*')):
        if candidate==path:continue
        with candidate.open('rb') as stream:
            stream.seek(max(0,candidate.stat().st_size-2500))
            tail=stream.read().decode('utf-8','replace')
        parts.append(dict(name=candidate.name,bytes=candidate.stat().st_size,tail=tail))
    out.append(dict(path=str(path),modified=datetime.datetime.fromtimestamp(path.stat().st_mtime).astimezone().isoformat(),record=record,files=parts))
print(json.dumps(out))
'''
result=json.loads(execute('audit_nonzero_exit_'+time.strftime('%Y%m%dT%H%M%S'),script))
print(json.dumps([dict(path=row['path'],modified=row['modified'],rc=row['record']['rc'],files=row['files']) for row in result]))
