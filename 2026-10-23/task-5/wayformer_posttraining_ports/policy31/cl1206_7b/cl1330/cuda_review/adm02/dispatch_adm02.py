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
exec(compile(source(R/'entry_adm02.py','effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),'entry.py','exec'),vars(entry))
need(len(sys.argv)==4)
seed=int(sys.argv[1])
a=entry.attempt(seed)
ticket_sha,approval_sha=map(entry.pin,sys.argv[2:])
ticket=sys.stdin.buffer.readline(65536)
approval=sys.stdin.buffer.read(1048576)
need(sha(ticket)==ticket_sha and sha(approval)==approval_sha)
t=entry.decode(ticket)
need(set(t)==set(entry.FIELDS) and t['approval_sha']==approval_sha and t['seed']==seed and t['attempt']==a)
need(t['issued_s']<=time.time()<t['expires_s'] and t['expires_s']-t['issued_s']==1800)
need(t['order_sha']=='a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22')
need(t['pc_session']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f' and t['executor']=='01a26fb5-7104-7da0-8102-6bb476b7b4fa')
need(t['args_sha']=='d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b')
need(t['outer_sha']=='008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb')
os.close(entry.directory(R))
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        os.fchmod(f.fileno(),0o400)
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(R,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
    need(source(p,sha(b))==b)
entry.check_original()
need(approval_sha!=entry.OLD_APPROVAL and ticket_sha!=entry.OLD_TICKET)
sock=R/(entry.stem(a)+'.sock')
need(entry.absent(sock) and entry.absent(R/(entry.stem(a)+'.ticket.json')))
if seed==20261006:put(R/'approval_adm02.txt',approval)
else:need(source(R/'approval_adm02.txt',approval_sha)==approval)
put(R/(entry.stem(a)+'.ticket.json'),ticket)
site=entry.Site(seed,ticket_sha)
c=site.mods.caller241
x,m=site.authenticated_snapshot_and_fixed_modules(a)
ident=c.bind(x,m)
c.prior_gate(site,x,ident)
need(site.verify_actual_tree_runtime_roots_and_order(x,m,ident))
job="import os,sys,socket,hashlib,stat,json,time\nfrom pathlib import Path as P\nfrom types import SimpleNamespace as NS\ndef need(v):\n    if not v:raise ValueError('HOLD')\ndef sha(b):return hashlib.sha256(b).hexdigest()\nB=P('/home/thsxw/cl788/wf1302b')\nR=B/'review'\nO=B.with_name('wf1302b_exit')\ndef source(p,h):\n    st=p.lstat()\n    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)\n    b=p.read_bytes()\n    need(sha(b)==h)\n    return b\nneed(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)\nneed(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)\nos.umask(0o077)\nentry=NS(__name__='wf_entry')\nexec(compile(source(R/'entry_adm02.py','effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),'entry.py','exec'),vars(entry))\nseed=int(sys.argv[1])\nticket_sha=entry.pin(sys.argv[2])\nneed(len(sys.argv)==3)\nstatus=entry.execute_approved(seed,ticket_sha)\nraise SystemExit(0 if status=='PENDING' else 1)"
env=dict(PATH='/usr/bin:/bin',HOME=str(R),TMPDIR=str(R),TMUX_TMPDIR=str(R),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='')
argv=['/usr/bin/tmux','-S',str(sock),'-f','/dev/null','new-session','-d','-s',a,'-c',str(R),
      '/usr/bin/python3','-IBS','-c',job,str(seed),ticket_sha]
entry.subprocess.run(argv,check=True,env=env,stdin=entry.subprocess.DEVNULL)
for _ in range(150):
    need(entry.absent(O/(entry.stem(a)+'.done.json')))
    p=O/(entry.stem(a)+'.armed.json')
    if not entry.absent(p):
        time.sleep(.15)
        r=entry.decode(entry.read(p))
        need(r['attempt']==a and r['ticket_sha']==ticket_sha and r['seed']==seed)
        print('WF241 ARMED',a,ticket_sha)
        break
    time.sleep(.2)
else:raise ValueError('unconfirmed HOLD')
