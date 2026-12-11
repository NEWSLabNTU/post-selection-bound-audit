#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path
import time
root=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03/records')
files={}
for name in ('rehearsal_B10.json','rehearsal_RANK.json','production_B10.json','production_RANK.json','b10_rehearsal.gpu.json','b10_production.gpu.json','b10_production.gpu.before.json','gpu_chain_01/exit.txt'):
    p=root/name
    if p.is_file():
        files[name]=dict(mtime=p.stat().st_mtime,time=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(),bytes=p.stat().st_size)
        if name.endswith('.gpu.json'):
            doc=json.loads(p.read_bytes())
            files[name]['gpu']={k:doc.get(k) for k in ('started','ended','status','wall_seconds','actions','forward_seconds')}
        if name.endswith('.before.json'):
            doc=json.loads(p.read_bytes());pid=doc['pid'];files[name]['pid']=pid
            try:
                files[name]['process_stat']=(Path('/proc')/str(pid)/'stat').read_text()
                files[name]['command']=(Path('/proc')/str(pid)/'cmdline').read_bytes().replace(b'\0',b' ').decode()
            except FileNotFoundError:files[name]['process_exited']=True
show=dict(at=datetime.now().astimezone().isoformat(),now=time.time(),files=files)
print('CL807_RANK_TIMING',json.dumps(show,sort_keys=True),flush=True)
CL807_PY
