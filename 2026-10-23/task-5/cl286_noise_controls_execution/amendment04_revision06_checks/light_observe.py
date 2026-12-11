from pathlib import Path
import json,os,time
root=Path('/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs')
out=[]
for directory in sorted(root.iterdir()):
    if not (directory/'launch.json').is_file():continue
    def read(name):
        p=directory/name
        return json.loads(p.read_bytes()) if p.exists() else None
    launch=read('launch.json');heartbeat=read('heartbeat.json') or {};terminal=read('terminal.json')
    io={};identity=None
    try:
        proc=Path('/proc',str(launch['pid']))
        row=(proc/'stat').read_text().rsplit(')',1)[1].split()
        identity=dict(pid=launch['pid'],uid=proc.stat().st_uid,start_ticks=row[19],session=int(row[3]),state=row[0])
        io={k:int(v) for k,v in (line.split(': ') for line in (proc/'io').read_text().splitlines())}
    except (FileNotFoundError,ProcessLookupError):pass
    out.append(dict(run_id=directory.name,phase=heartbeat.get('phase'),generation=heartbeat.get('generation'),
                    heartbeat_at=heartbeat.get('at'),terminal=terminal,read_GB=round(io.get('rchar',0)/1e9,2),
                    process=identity,launch=launch,
                    steps={k:{n:v for n,v in read(k+'.json').items() if n not in ('identity','evidence')} for k in 'abcdefghij' if (directory/(k+'.json')).is_file()}))
print(json.dumps(dict(at=time.time(),runs=out)))
