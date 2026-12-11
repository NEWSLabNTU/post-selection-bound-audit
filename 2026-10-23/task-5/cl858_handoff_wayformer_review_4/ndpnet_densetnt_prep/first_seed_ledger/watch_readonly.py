"""Foreground read-only status polling; never launches or changes remote jobs."""
import datetime,json,subprocess,sys,time
from pathlib import Path
root=Path(__file__).resolve().parent
helper=root.parent/'ndpnet'/'formal'/'remote_118.py'
script=root/'status_current_01.sh'
while True:
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    record=root/('watch_'+stamp+'.txt')
    result=subprocess.run([sys.executable,'-X','utf8',str(helper),'shell',str(record),str(script)],capture_output=True,text=True)
    raw=record.read_text(encoding='utf-8',errors='replace') if record.exists() else ''
    lines=raw.splitlines()
    terminal=('SEED_COMPLETE' in raw or '.complete.json\n' in raw or 'FAILED_SEED' in raw or 'SERIAL_COMPLETE' in raw)
    print(json.dumps({'observed_utc':stamp,'ssh_exit':result.returncode,'record':str(record),'terminal_evidence_to_review':terminal}),flush=True)
    if result.returncode or terminal:
        print(raw,flush=True)
        sys.exit(result.returncode)
    for _ in range(10):
        time.sleep(60)