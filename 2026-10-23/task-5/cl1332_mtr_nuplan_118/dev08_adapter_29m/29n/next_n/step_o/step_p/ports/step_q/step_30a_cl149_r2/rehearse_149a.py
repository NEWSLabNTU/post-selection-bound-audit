from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    import io,base64,ast,stat,builtins
    from types import SimpleNamespace as N
    from datetime import datetime,timedelta,timezone
    pair(W/'PLAN_ENV149.md',sys.argv[2],sys.argv[3])
    p={
     "C3200": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CL149_INSTALL_30A.md",
      "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
     ],
     "C3201": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL149_INSTALL_30A.txt",
      "23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d"
     ],
     "C3205": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/review_149a.txt",
      "b00f26cd414fa280d741f6ec6ba5972bbbeb40d19b8e7c73fd69504661b46112"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C873": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/PLAN_LINK7.md",
      "561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d"
     ],
     "C876": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify_7.txt",
      "bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1"
     ],
     "C877": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INSTALL_CL149_7.sh",
      "6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e"
     ],
     "C878": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/EXPECTED_7.txt",
      "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
     ],
     "C7936": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
      "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
     ],
     "C7937": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
      "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
     ],
     "C897": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json",
      "0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"
     ]
    }
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('T5',Path.cwd(),T)
    eq('bound command','python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+str(T/p['C877'][0])+' --timeout 90',r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh --timeout 90")
    pair(T/p['C3200'][0],p['C3200'][1],p['C3201'][1])
    req=f['C877']
    out=f['C878']
    eq('LF literal',b'\r' not in req,True)
    eq('source readback length',len(f['C7936']),8172)
    eq('release and source in reply',out.splitlines()[0:4:2],[b'MT241-Q7 STATIC1 '+sha(f['C7937']).encode(),b'cl149_gate.py 8172 '+sha(f['C7936']).encode()])
    eq('origin synthetic first',f['C876'].decode().splitlines()[-1],'PASS PC 07 synthetic only')
    eq('pinned rehearsal unchanged', f['C876'].decode().splitlines()[0],f['C876'].decode().splitlines()[142])
    eq('origin payload rehearsal',f['C876'].decode().splitlines()[91],'payload only observed= True expected= True')
    eq('PC handoff first',f['C3205'].decode().splitlines()[-1],'RESULT: PASS')
    start=datetime.fromisoformat('2026-12-30T10:39:41.486+08:00')
    zone=timezone(timedelta(hours=8))
    stop=start+timedelta(hours=1)
    header=b"nvidia-smi --help >/dev/null || exit 70\nset -eu\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C\nbuiltin printf '%s\\n' '"
    suffix=b"' | /usr/bin/python3 -IBS -\n"
    eq('literal shell',req.startswith(header) and req.endswith(suffix),True)
    body=req[len(header):-len(suffix)]+b'\n'
    eq('no shell quoting break',body.count(b"'"),0)
    code=compile(body,'<actual CL149 installer>','exec')
    payload=ast.literal_eval(ast.parse(body).body[-1].exc.args[0].args[0])
    eq('actual payload',sha(base64.b64decode(payload,validate=True)),sha(f['C7936']))
    for n in (9,10):
        pat=ast.literal_eval(ast.parse(f['C7189'].decode().splitlines()[n]).body[0].value.args[0])
        eq('original wrapper rule L'+str(n+1),re.findall(pat,req.decode()),[])
    class Mem:
        O_RDONLY,O_DIRECTORY,O_NOFOLLOW,O_CLOEXEC,O_WRONLY,O_CREAT,O_EXCL,O_NONBLOCK=0,1,2,4,8,16,32,64
        environ={'CUDA_VISIBLE_DEVICES':''}
        def __init__(self,case):
            self.case=case
            self.path=['/','home','thsxw','cl829_mtr_scoring','p06_cl149_29q7_01','cl149_gate.py']
            self.active=set()
            self.made=[]
            self.data=bytearray()
            self.i=0
            self.events=[]
        def getuid(self):return 1000090
        def geteuid(self):return 1000090
        def umask(self,x):return 0o077
        def fstat(self,fd):
            level=fd-11
            return N(st_dev=2,st_ino=fd,st_mode=(stat.S_IFREG|0o600) if level==5 else (stat.S_IFDIR|0o700),
              st_uid=1000090,st_size=len(self.data),st_nlink=1,st_mtime_ns=19,st_ctime_ns=23)
        def stat(self,name,*,dir_fd,follow_symlinks):
            if follow_symlinks or self.path[dir_fd-10]!=name:raise LookupError(name)
            return self.fstat(dir_fd+1)
        def fstatvfs(self,fd):return N(f_frsize=4096,f_bavail=1024,f_files=64,f_favail=32)
        def mkdir(self,name,mode,*,dir_fd):
            if self.case=='occupied':raise FileExistsError(name)
            if (dir_fd,name,mode)!=(14,self.path[4],0o700) or self.made:raise LookupError(name)
            self.made.append(name)
        def open(self,name,flags,mode=None,*,dir_fd=None):
            level=self.path.index(name)
            if (dir_fd if dir_fd is not None else 10)!=10+level:raise LookupError(name)
            if level<=4:
                if flags!=7 or (level==4 and self.made!=[name]): raise ValueError(name)
            elif flags==62 and mode==0o600 and len(self.made)==1:self.made.append(name)
            elif flags!=70 or len(self.made)!=2:raise LookupError(name)
            self.events.append((name,flags))
            self.active.add(level+11)
            return level+11
        def fsync(self,fd):
            if fd not in self.active:raise ValueError(fd)
        def write(self,fd,v):
            if fd!=16:raise LookupError(fd)
            self.data.extend(v)
            return len(v)
        def read(self,fd,n):
            b=bytes(self.data[self.i:self.i+n])
            self.i+=len(b)
            return bytes([b[0]^1])+b[1:] if b and self.case=='bad_byte' else b
        def listdir(self,fd):
            if fd!=15:raise LookupError(fd)
            return self.made[1:]
        def close(self,fd):self.active.remove(fd)
    for case,rc in [('ok',0),('wrong_host',71),('occupied',74),('bad_byte',76)]:
        fs=Mem(case)
        ioenv=N(stdout=io.StringIO(),stderr=io.StringIO(),platform='linux',flags=N(isolated=1,no_site=1),dont_write_bytecode=True,version_info=(3,10))
        libs={'sys':ioenv,'os':fs,'hashlib':hashlib,'stat':stat,'base64':base64,
              'socket':N(gethostname=lambda:'other' if case=='wrong_host' else 'newslab-server-241'),
              'resource':N(RLIMIT_CORE=4,getrlimit=lambda k:(0,0)),
              'pwd':N(getpwuid=lambda u:N(pw_name='thsxw',pw_dir='/home/thsxw'))}
        def imp(n,*a,**kw):return libs[n]
        status=None
        try:exec(code,{'__builtins__':dict(vars(builtins),__import__=imp)})
        except SystemExit as e:status=e.code
        log(case,'opens',fs.events)
        eq(case+' rc',status,rc)
        eq(case+' stdout',ioenv.stdout.getvalue().encode(),b'' if rc else out)
        eq(case+' stderr',ioenv.stderr.getvalue(),('MT241-Q7 STOP %d\n'%rc) if rc else '')
        eq(case+' closed',len(fs.active),0)
        eq(case+' created',fs.made,fs.path[-2:] if rc in (0,76) else [])
        eq(case+' saved',sha(fs.data),sha(f['C7936'] if rc in (0,76) else b''))
    log('SUMMARY POSIX installer 1 positive 3 planned negatives. Original bytes, no gate execution, no network.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
