set -eu
umask 077
/usr/bin/python3 -IBS -  <<'WFCODE'
import os,sys,socket,hashlib,stat,json,time
from pathlib import Path as P
from types import SimpleNamespace as NS
def need(v):
    if not v:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
B=P('/home/thsxw/cl788/wf1302b')
R=B/'review'
O=B.with_name('wf1302b_exit')
def source(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
os.umask(0o077)
entry=NS(__name__='wf_entry')
exec(compile(source(R/'entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'),'entry.py','exec'),vars(entry))
S=R/'mux_fixture'
S.mkdir(mode=0o700)
sock=S/'synthetic.sock'
a='wf_06_mux_only'
job="import os,sys,socket,hashlib,stat,json,time\nfrom pathlib import Path as P\nfrom types import SimpleNamespace as NS\ndef need(v):\n    if not v:raise ValueError('HOLD')\ndef sha(b):return hashlib.sha256(b).hexdigest()\nB=P('/home/thsxw/cl788/wf1302b')\nR=B/'review'\nO=B.with_name('wf1302b_exit')\ndef source(p,h):\n    st=p.lstat()\n    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)\n    b=p.read_bytes()\n    need(sha(b)==h)\n    return b\nneed(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)\nneed(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)\nos.umask(0o077)\nentry=NS(__name__='wf_entry')\nexec(compile(source(R/'entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'),'entry.py','exec'),vars(entry))\nseed=int(sys.argv[1])\nticket_sha=entry.pin(sys.argv[2])\nneed(len(sys.argv)==3)\nv=P('/proc/self/cmdline').read_bytes().split(b'\\x00')\nneed(v[1:3]==[b'-IBS',b'-c'] and seed==20261006 and sha(v[3])==ticket_sha)\nwith (R/'mux_fixture'/'result').open('xb') as f:\n    f.write((ticket_sha+' '+str(len(v[3]))+' '+str(os.getpid())+'\\n').encode())\n    f.flush()\n    os.fsync(f.fileno())"
ticket_sha=sha(job.encode())
seed=20261006
env=dict(PATH='/usr/bin:/bin',HOME=str(S),TMPDIR=str(S),TMUX_TMPDIR=str(S),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='')
argv=['/usr/bin/tmux','-S',str(sock),'-f','/dev/null','new-session','-d','-s',a,'-c',str(S),
      '/usr/bin/python3','-IBS','-c',job,str(seed),ticket_sha]
entry.subprocess.run(argv,check=True,env=env,stdin=entry.subprocess.DEVNULL)
for _ in range(150):
    if not entry.absent(S/'result'):
        time.sleep(.15)
        h,size,pid=entry.read(S/'result').decode().split()
        print('SYNTHETIC MUX observed',h,size,'expected',ticket_sha,len(job.encode()),'pid',pid)
        need(h==ticket_sha and int(size)==len(job.encode()) and int(pid)>1)
        break
    time.sleep(.2)
else:raise ValueError('HOLD')
WFCODE
