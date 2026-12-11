"""Read-only exact fixture-root and planned-output inventory; no recursion."""
from pathlib import Path
import datetime,json,os,sys
request=json.load(sys.stdin);rows=[]
for name in request['paths']:
    p=Path(name)
    if not p.is_absolute() or not p.is_relative_to('/home/thsxw/cl131/cl286_noise_controls_execution'):
        raise ValueError('outside named task root')
    try:
        s=p.lstat();row=dict(path=name,exists=True,mode=s.st_mode)
    except FileNotFoundError:row=dict(path=name,exists=False)
    rows.append(row)
print(json.dumps(dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),paths=rows)))
