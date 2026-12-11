#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
p=Path('/tmp3/thsxw_wf/cl807/s06_resume_memory_v5/attempt01');target=Path('/tmp3/thsxw_wf/cl807/production_s20261006_r1')
cfg=p.parent/'CONTINUATION_S06_MIG_MEMORY_v5.json'
assert sha256(cfg.read_bytes()).hexdigest()=='232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be','continuation differs'
launch=json.loads((p/'launch.json').read_bytes());proc=Path('/proc')/str(launch['pid']);alive=False
try:alive=(proc/'stat').read_text().split(') ',1)[1].split()[19]==str(launch['pid_start_ticks']) and [v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v]==launch['command']
except FileNotFoundError:pass
def exitcode(name):
    q=p/name
    return int(q.read_text()) if q.is_file() else None
mp=target/'records/PRODUCTION_PREDICTION_MANIFEST.json';operation=p/'manifest'
started=json.loads((operation/'EXECUTION_STARTED.json').read_bytes());child=Path('/proc')/str(started['pid']);childinfo=None
try:
    c=[v.decode() for v in (child/'cmdline').read_bytes().split(b'\0') if v]
    if c and c[-1]=='manifest' and str(cfg) in c:
        st=(child/'stat').read_text().split(') ',1)[1].split()
        childinfo=dict(pid=started['pid'],state=st[0],parent_pid=st[1],cpu_ticks=int(st[11])+int(st[12]),io=(child/'io').read_text().strip())
except FileNotFoundError:pass
print('CL807_S06_MANIFEST_WAIT_STATUS',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),launcher_alive=alive,total_exit_code=exitcode('exit.txt'),manifest_exit_code=exitcode('manifest_exit.txt'),manifest_exists=mp.is_file(),manifest_bytes=mp.stat().st_size if mp.is_file() else None,manifest_operation_completed=(operation/'EXECUTION_COMPLETED.json').is_file(),manifest_child=childinfo),sort_keys=True),flush=True)
PY
