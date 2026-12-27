"""Runs in tmux on 241. Waits until every process of the HP07 a05 read has ended, then runs the approved activate.sh once.
Reads /proc and nvidia-smi only; sends no signal to any process. One line per look in wait.log. Never retries."""
import datetime,hashlib,os,re,socket,subprocess,sys,time
from pathlib import Path as P
D=P('/home/thsxw/cl788/wfpdiff_cuda_wait')
ROOT=P('/home/thsxw/cl788/wfpdiff_cuda_standin')
APPROVED={
 'activate.sh':'77c73bfec11cdc86c02c8c25360a2b9e8673c022ea78470113434c113bd5db1e',
 'status.sh':'e7ba10d0b07ac877b8eeb21b1233feca53c13a2137cf9bb4deedb80a5fa90e53',
 'stage.py':'93a5b68c0486acde2745dfe1292d5ad880aa972bcb901522c60dfcc65434c35e',
 'series.py':'53d8b7225f732447d11c7d0f63db7a2eb6593a177ef5a0386d661b271f693159',
 'compare.py':'69cf5add2f5bd6ce04aae9ddfb20ea9c7c36510bec59bdfe4aff558cb1082359',
 '20261006.json':'a98146c670074a9db478914387f8f659c93b18604cec318e07f272a9193333db'}
A05=re.compile('HP07-a'+'05')
SIBLING=re.compile(r'HP07-a\d+\.code/entry\.py')
NEED_FREE_MIB=7449
PERIOD,CONFIRM=600,60
PROC=P('/proc')
def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def say(text):
    raw=(now()+' '+text+'\n').encode()
    with (D/'wait.log').open('ab',buffering=0) as f:
        f.write(raw)
        os.fsync(f.fileno())
    print(raw.decode(),end='',flush=True)
def processes():
    out={}
    for p in PROC.iterdir():
        if p.name.isdigit():
            try:out[int(p.name)]=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode('utf-8','replace')
            except OSError:pass
    return out
def smi(query):
    return subprocess.run(['nvidia-smi','-i','0','--query-'+query,'--format=csv,noheader,nounits'],check=True,capture_output=True,text=True,timeout=60,stdin=subprocess.DEVNULL).stdout
def card():
    total,used=[int(x) for x in smi('gpu=memory.total,memory.used').split(',')]
    return total,used,[int(x) for x in smi('compute-apps=pid').split()]
def look():
    """(ready, text). Ready: no a05 process, no process of another HP07 attempt, enough free memory, and a complete scan."""
    try:
        ps=processes()
        total,used,apps=card()
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        return False,'incomplete '+type(e).__name__
    a05=[i for i,c in ps.items() if A05.search(c)]
    other=[i for i,c in ps.items() if SIBLING.search(c) and i not in a05]
    whole=len(ps)>50 and os.getpid() in ps
    ready=whole and not a05 and not other and total-used>=NEED_FREE_MIB
    return ready,'a05_processes=%d other_hp07=%d gpu0_used_mib=%d gpu0_free_mib=%d gpu0_compute_pids=%s scanned=%d ready=%s'%(len(a05),len(other),used,total-used,','.join(map(str,apps)) or '-',len(ps),ready)
def mismatches():
    bad=[]
    for n,h in APPROVED.items():
        try:got=hashlib.sha256((D/'approved'/n).read_bytes()).hexdigest()
        except OSError as e:got=type(e).__name__
        if got!=h:bad.append(n+' '+got)
    return bad
def blocked():
    """Reasons not to start, checked at the beginning and again right before the start."""
    out=['digest '+x for x in mismatches()]
    if os.path.lexists(D/'STARTED'):out.append('marker exists')
    if os.path.lexists(ROOT):out.append('rehearsal folder exists')
    return out
def main():
    os.umask(0o077)
    say('start pid=%d host=%s script=%s'%(os.getpid(),socket.gethostname(),hashlib.sha256(P(__file__).read_bytes()).hexdigest()))
    bad=blocked()
    if bad:
        say('EXIT not started: '+'; '.join(bad))
        return 2
    streak=0
    while True:
        ready,text=look()
        say(text)
        streak=streak+1 if ready else 0
        if streak==2:break
        time.sleep(CONFIRM if ready else PERIOD)
    bad=blocked()
    if bad:
        say('EXIT not started: '+'; '.join(bad))
        return 2
    try:fd=os.open(D/'STARTED',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o400)
    except FileExistsError:
        say('EXIT not started: marker exists')
        return 2
    os.write(fd,('%s pid=%d\n'%(now(),os.getpid())).encode())
    os.fsync(fd)
    os.close(fd)
    say('activate begin')
    with (D/'activate.out').open('xb') as o,(D/'activate.err').open('xb') as e:
        rc=subprocess.run(['/usr/bin/bash','--noprofile','--norc',str(D/'approved/activate.sh')],cwd=D,stdin=subprocess.DEVNULL,stdout=o,stderr=e,
                          env=dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',HOME='/home/thsxw')).returncode
    say('activate rc=%d; results and any STOP stay in %s; no retry'%(rc,ROOT))
    return rc
if __name__=='__main__':
    try:rc=main()
    except BaseException as e:
        say('EXIT '+type(e).__name__)
        raise
    sys.exit(rc)
