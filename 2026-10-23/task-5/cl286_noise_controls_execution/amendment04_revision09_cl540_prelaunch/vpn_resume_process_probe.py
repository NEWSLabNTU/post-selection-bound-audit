"""Read-only process diagnosis for the original SSH-stdin query; no signals."""
from pathlib import Path
import datetime,json,os,subprocess,sys,time
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
# Query launch epoch is supplied from the saved original local record.
begin=float(sys.argv[1]);end=float(sys.argv[2])
clock_ticks=os.sysconf('SC_CLK_TCK')
btime=next(int(l.split()[1]) for l in Path('/proc/stat').read_text().splitlines() if l.startswith('btime '))
done=subprocess.run(['ps','-u',str(os.getuid()),'-o','pid='],capture_output=True,text=True,check=True)
matches=[]
for text in done.stdout.split():
    pid=int(text)
    if pid==os.getpid():continue
    try:
        root=Path('/proc')/str(pid);cmd=root.joinpath('cmdline').read_bytes().split(b'\0');cmd=[v.decode('utf-8','replace') for v in cmd if v]
        if cmd[:3]!=[PY,'-B','-'] or len(cmd)!=3:continue
        fields=root.joinpath('stat').read_text().rsplit(')',1)[1].split();started=btime+int(fields[19])/clock_ticks
        if not begin-10<=started<=end+10:continue
        matches.append(dict(pid=pid,command=cmd,state=fields[0],parent_pid=int(fields[1]),process_group=int(fields[2]),session=int(fields[3]),start_ticks=fields[19],started_epoch=started,status=root.joinpath('status').read_text(),io=root.joinpath('io').read_text(),fd0=os.readlink(root/'fd/0'),fd1=os.readlink(root/'fd/1'),fd2=os.readlink(root/'fd/2')))
    except (FileNotFoundError,ProcessLookupError):continue
print(json.dumps(dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),criteria=dict(uid=os.getuid(),exact_argv=[PY,'-B','-'],start_epoch_interval=[begin-10,end+10]),matching_processes=matches,signals_sent=0,remote_files_written=0),ensure_ascii=True))
