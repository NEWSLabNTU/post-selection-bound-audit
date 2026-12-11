"""Own-worker progress metadata only; never read a prediction or H5 payload."""
from pathlib import Path
import datetime,json,os,subprocess
root=Path('/home/thsxw/cl131/cl286_rehearsal241_02')
run=root/'preflight_runs/20261120T181959-1795169999241916000'
launch=json.loads((run/'launch.json').read_bytes())
proc=Path('/proc',str(launch['pid']))
stat=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert proc.stat().st_uid==launch['uid']==os.getuid()
assert stat[19]==str(launch['start_ticks']) and int(stat[3])==launch['session']
assert Path('/proc/sys/kernel/random/boot_id').read_text().strip()==launch['boot_id']
files=[]
for entry in (proc/'fd').iterdir():
    try:
        name=os.readlink(entry)
        if not name.startswith('/home/thsxw/cl131/'):continue
        info=(proc/'fdinfo'/entry.name).read_text()
        files.append(dict(fd=int(entry.name),path=name,fdinfo=info,bytes=entry.stat().st_size))
    except (FileNotFoundError,ProcessLookupError):pass
status={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in (proc/'status').read_text().splitlines() if line.startswith(('VmRSS:','VmHWM:','VmSwap:','Threads:'))}
memory={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in Path('/proc/meminfo').read_text().splitlines() if line.startswith(('MemTotal:','MemAvailable:','SwapTotal:','SwapFree:'))}
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),pid=launch['pid'],
                     start_ticks=stat[19],session=int(stat[3]),state=stat[0],
                     uptime_seconds=float(Path('/proc/uptime').read_text().split()[0]),clock_ticks=os.sysconf('SC_CLK_TCK'),
                     phase=json.loads((run/'heartbeat.json').read_bytes())['phase'],
                     wchan=(proc/'wchan').read_text(),status=status,system_memory=memory,
                     io_pressure=Path('/proc/pressure/io').read_text(),memory_pressure=Path('/proc/pressure/memory').read_text(),
                     nice=os.getpriority(os.PRIO_PROCESS,launch['pid']),
                     io_priority=subprocess.check_output(['ionice','-p',str(launch['pid'])],text=True).strip(),
                     open_file_metadata=files,payload_bytes_read_by_probe=0)))
