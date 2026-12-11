set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import socket


T = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20')
R = T/'run-root'
SEEDS = ('20261006','20261007','20261008')
PHASES = (*SEEDS,'joint')
SUPERVISOR = 494827
EXPECTED_CONTROLLER = 494830
PLAN = 'fa845cb56cb66b898b756263cedd42ecd04251f6a061ce3ca109cce5261eccd2'
RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'


def current(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def jsonl(raw):
    return [json.loads(x) for x in raw.splitlines(keepends=True) if x.endswith(b'\n')] if raw else []


def ref(path, raw=None):
    try:
        if raw is not None:
            return {'path':str(path),'sha256':sha256(raw).hexdigest(),'bytes':len(raw)}
        if not path.is_file() or path.resolve(strict=True) != path:
            return None
        digest, count = sha256(), 0
        with path.open('rb') as f:
            for blob in iter(lambda:f.read(1<<20),b''):
                digest.update(blob)
                count += len(blob)
        return {'path':str(path),'sha256':digest.hexdigest(),'bytes':count}
    except FileNotFoundError:
        return None


def proc(pid, token):
    p=Path('/proc')/str(pid)
    try:
        fields=(p/'stat').read_text().rsplit(')',1)[1].split()
        argv=(p/'cmdline').read_bytes().split(b'\0')
    except (FileNotFoundError,ProcessLookupError):
        return {'pid':pid,'alive':False}
    return {'pid':pid,'alive':fields[0] not in ('Z','X') and token.encode() in argv,
            'state':fields[0],'start_ticks':int(fields[19]),'cpu_ticks':int(fields[11])+int(fields[12])}


def summary(row,names):
    return {k:row[k] for k in names if k in row}


assert socket.gethostname()=='newslab-server-241'
registry=T/'control/ADMISSION.jsonl'
araw=current(registry)
ad=jsonl(araw)
adm=next((e for e in ad if e['event']=='admitted'),None)
if adm is not None:
    assert adm['pid']==EXPECTED_CONTROLLER and adm['mode']=='real' and adm['approval']['sha256']==PLAN
states_raw=current(R/'run/STATUS.json')
states=json.loads(states_raw)['seeds'] if states_raw else {}
sv=proc(SUPERVISOR,str(T))
ct=proc(EXPECTED_CONTROLLER,str(T/'control/formal_serial_controller.py'))
rcraw=current(T/'audit/reader.exit')
rc=int(rcraw.strip()) if rcraw and rcraw.endswith(b'\n') else None
terminal=rc is not None or (not sv['alive'] and not ct['alive'])
out={'host':socket.gethostname(),'time_taipei':datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
     'boot_id':Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
     'supervisor':sv,'controller':ct,'reader_exit':rc,'terminal':terminal,
     'registry':ref(registry,araw) if araw is not None else None,
     'run_state':ref(R/'run/STATUS.json',states_raw) if states_raw is not None else None,
     'admission':adm,'terminal_registry':next((e for e in reversed(ad) if e['event'] in ('complete','held')),None),
     'phases':{},'access':{}}
for label in PHASES:
    relevant=[e for e in ad if e.get('phase')==label]
    start=next((e for e in relevant if e['event']=='child_started'),None)
    end=next((e for e in relevant if e['event']=='child_exit'),None)
    refusal=next((e for e in relevant if e['event']=='refusal'),None)
    evidence=next((e for e in relevant if e['event']=='match_manifest_evidence'),None)
    h=T/'history'/f'{label}.jsonl'
    hraw=current(h)
    history=jsonl(hraw)
    assert not history or (start is not None and all(r['pid']==start['pid'] and r['mode']=='real' for r in history))
    p={'start':start,'exit':end,'refusal':refusal,'manifest_match':evidence,'state':states.get(label),
       'history':ref(h,hraw) if hraw is not None else None,
       'history_events':[summary(r,('event','pid','ordinal','time','state','category','stage','exit_code',
                                     'clean_refusal','regular_file','operation','path_identity','release_sha256'))
                         for r in history]}
    if start and not end:
        p['live_process']=proc(start['pid'],str(T/'tools/formal_evo_entry.py'))
    capture=T/'capture'/f'{label}.out'
    if capture.is_file():
        with capture.open('rb') as f:
            first=f.readline(4096)
        if first.endswith(b'\n') and b'"formal_evo_reserve"' in first:
            w=json.loads(first)
            p['override']=summary(w,('pid','archived_evo_reserve_bytes','effective_evo_reserve_bytes',
                                     'environment','environment_sha256','entry','entry_sha256'))
    out['phases'][label]=p
for seed in SEEDS:
    path=R/'run'/f'ACCESS_{seed}.jsonl'
    raw=current(path)
    data=jsonl(raw)
    row={'present':raw is not None,'complete_records':len(data),'record':ref(path,raw) if raw is not None else None}
    if data:
        assert len(data)==1 and data[0]['seed']==int(seed)
        row.update(summary(data[0],('seed','time','attempt','purpose','source_identity')))
    out['access'][seed]=row

if terminal:
    receipts=['run/STOP.json','run/RELEASE.json','joint/DONE','joint/SHA256SUMS.txt','joint/READINGS.json',
              'joint/RESULTS.csv','joint/FORECASTS.csv','joint/ENDPOINT_AGGREGATES.json','joint/INTEGRITY.json',
              'joint/PROJECTION_SIGN_FAILURE.json']
    receipts += [f'seed/{s}/{n}' for s in SEEDS for n in ('INPUT_STATUS.json','SHA256SUMS.txt',
                                                         'SEED_AGGREGATES.json','ENDPOINT_AGGREGATES.json')]
    out['products']={key:ref(R/key) for key in receipts}
    out['administrative_files']={str(p.relative_to(T)):ref(p) for p in (
        T/'audit/reader.exit', T/'capture/controller.out', T/'capture/controller.err',
        *(T/'capture'/f'{label}.{suffix}' for label in PHASES for suffix in ('out','err')))}
    stop=current(R/'run/STOP.json')
    if stop:
        out['bounded_stop']=summary(json.loads(stop),('stage','category','type','time','unexpected',
                                                     'stop_recorded','state_recorded'))
    out['post_s4_due']=bool(rc==0 and out['products']['joint/DONE'] and
                           out['terminal_registry'] and out['terminal_registry']['event']=='complete')
print(json.dumps(out,sort_keys=True,separators=(',',':')))
PY
