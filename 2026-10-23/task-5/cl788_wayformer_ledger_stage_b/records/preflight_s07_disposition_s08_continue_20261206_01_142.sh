#!/usr/bin/env bash
set -eu
bash --noprofile --norc /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle/runmeta/step1_142_cl788.sh
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
R=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
def h(p):
    d=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):d.update(b)
    return d.hexdigest()
def rd(p):return json.loads(p.read_bytes())
def ref(p):return dict(path=str(p),sha256=h(p))
def alive(record):
    if record is None:return False
    p=Path('/proc')/str(record['pid'])
    try:return [v.decode() for v in (p/'cmdline').read_bytes().split(b'\0') if v]==record['command']
    except FileNotFoundError:return False
results={}
for seed in (20261007,20261008):
    w=R/f'seed_{seed}';scope=f'S{str(seed)[-2:]}_SCOPE'
    launch=rd(w/(scope+'.launch.json'));terminal=rd(w/(scope+'.terminal.json'))
    if alive(launch):raise ValueError('old scope still active')
    if terminal['status']!='stopped':raise ValueError('old stop differs')
    result=dict(old_launch=ref(w/(scope+'.launch.json')),old_terminal=ref(w/(scope+'.terminal.json')),
        terminal=terminal,scope_alive=False,formal=ref(w/'formal/INDEX.json'),
        formal_complete=rd(w/'formal/COMPLETE.json'),formal_step=rd(w/'formal.step.json'),
        final_checkpoint=rd(w/'final_checkpoint.json'),model_check=ref(w/'model_check.json'),
        certificate_attempts=[p.name for p in w.glob('certificate_r7_a[0-9][0-9]')],
        delivery_exists=(w/'DELIVERY.json').exists())
    if result['formal']['sha256']!=result['formal_complete']['ledger_sha256']:raise ValueError('formal index/complete differ')
    if seed==20261007:
        a=w/'certificate_r7_a01'
        if alive(rd(a/'launch.json')):raise ValueError('07 certificate still active')
        result.update(certificate=ref(a/'ledger/INDEX.json'),comparison=ref(a/'compare/RECEIPT.json'),
            packing=rd(a/'compare/RECEIPT.json'),audit=rd(a/'SERIAL_AUDIT.json'),
            access_check_exists=(a/'access_check.json').exists(),certificate_terminal=ref(a/'terminal.json'))
    else:
        result.update(formal_ready=rd(w/'S08_FORMAL_READY.json'),segmented_release=ref(w/'S08_SEGMENTED_RELEASE.json'))
    results[str(seed)]=result
print('CL788_DISPOSITION_CONTINUATION_PREFLIGHT',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),seeds=results),sort_keys=True),flush=True)
PY
