set -eu
/usr/bin/python3 -IBS - <<'PY'
"""Q6 #10195 administrative sample only. No other process, file-backed credit or reassignment."""
import os,time,socket,json
from pathlib import Path
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
PID,TICK,PPID,UID=3296663,33203219,3296662,1000090
PLAN=14*2**30
R=Path('/proc')/str(PID)
def need(test):
    if not test:raise ValueError('unverified')
def identity():
    need(os.geteuid()==UID and socket.gethostname()=='newslab-server-241')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    s=(R/'stat').read_bytes().rsplit(b')',1)[1].split()
    need(R.stat().st_uid==UID and s[0] not in (b'Z',b'X',b'x') and int(s[19])==TICK and int(s[1])==PPID)
def sample():
    mark=time.time_ns()
    try:
        identity()
        sizes={}
        for line in (R/'status').read_text().splitlines():
            k,_,v=line.partition(':')
            if k in ('Pid','PPid'):
                need(k not in sizes and v.strip().isdigit())
                sizes[k]=int(v)
            if k in ('RssAnon','VmRSS','VmSwap'):
                n,u=v.split()
                need(k not in sizes and n.isdigit() and u=='kB')
                sizes[k]=int(n)*1024
        identity()
        need(sizes['Pid']==PID and sizes['PPid']==PPID and 0<=sizes['RssAnon']<=sizes['VmRSS'] and 'VmSwap' in sizes)
        return dict(at_ns=mark,boot=BOOT,tick=TICK,**sizes)
    except (OSError,KeyError,ValueError,IndexError):
        return dict(at_ns=mark,unverified=True)
def result(first,last):
    credit=0
    if first.get('VmSwap')==last.get('VmSwap')==0:
        credit=min(PLAN,first['RssAnon'],last['RssAnon'])
    return dict(samples=[first,last],plan_bytes=PLAN,credit_once_bytes=credit,remaining_bytes=PLAN-credit)
if __name__=='__main__':
    a=sample()
    time.sleep(3)
    print(json.dumps(result(a,sample()),separators=(',',':')))
PY
