"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C7695": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt",
  "8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19"
 ],
 "C7696": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C7692": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
  "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
 ],
 "C7693": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in",
  "f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_member_r2.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for k,n,h in (('C7850','PLAN_SOFTWARE_29N.md',sys.argv[2]),('C7851','CLAIMS_PLAN_SOFTWARE_29N.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C7850','C7851')
    import ast,builtins,types,stat,posixpath
    pair('C7600','C7601')
    new=raw('C7696').decode('ascii')
    old=raw('C5460').decode('ascii')
    eq('original prefix',new.splitlines()[:4],old.replace('P06_DELTA_PY','P07_VERSION_PY').splitlines()[:4])
    eq('end and only here',(new.splitlines()[-1],new.splitlines().count('P07_VERSION_PY')),('P07_VERSION_PY',1))
    wrapper=raw('C3895').decode('utf8')
    rules={s.targets[0].id:re.compile(ast.literal_eval(s.value.args[0])) for s in ast.parse(wrapper).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None) in ('DENY','RM')}
    eq('wrapper keys',sorted(rules),['DENY','RM'])
    eq('forbidden', [k for k,v in rules.items() if v.search(new)],[])
    box=types.SimpleNamespace
    def take(name,*a,**kw):
        if name=='pwd':return box()
        return builtins.__import__(name,*a,**kw)
    ns=dict(__name__='fake',__builtins__=dict(vars(builtins),__import__=take))
    source='\n'.join(new.splitlines()[4:-1])
    exec(compile(source,'version07','exec'),ns)
    pinned=ns['INNER']
    eq('original table equals 07 report',pinned==json.loads(next(r[8:] for r in lines('C7695') if r.startswith('TARGETS '))),True)
    def lit(src,k):
        n,=[s.value for s in ast.parse(src).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==k]
        return ast.literal_eval(n)
    eq('same anchor',ns['ANCHOR'],lit('\n'.join(old.splitlines()[4:-1]),'ANCHOR'))
    eq('original roles',sorted(pinned),sorted(lit(raw('C4607'),'INNER')))
    eq('07 only',len(pinned),15)
    table=lines('C5040')[1721:1746]
    for key in ['C7692','C7693']:
        binding=json.loads(raw(key))['fixed']
        for name,(p,h) in pinned.items():
            rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
            eq(key+' '+name+' 07 path and version',(p,h),(binding['bundle']+'/'+rel,binding['members'][rel]))
            eq(key+' '+name+' deployment table',sum(r.split()==[h,'bundle_s07/candidate_01/'+rel] for r in table),1)
    eq('no control or outer collection',any(x in new for x in ('dev0607_control/','/cl131/','bundle_s06','listdir','scandir','__import__','os.walk')),False)
    # The exact 15-member table has been checked above. Fixtures exchange only the expected file bytes.
    data={p:('fixture-'+name).encode() for name,(p,h) in pinned.items()}
    expect={n:sha(data[p]) for n,(p,h) in pinned.items()}
    ns['INNER']={n:[p,expect[n]] for n,(p,h) in pinned.items()}
    class FS:
        O_PATH,O_CLOEXEC,O_DIRECTORY,O_NOFOLLOW,O_RDONLY,O_NONBLOCK=1,2,4,8,16,32
        def __init__(self,issue):
            self.issue=issue
            self.fds={}
            self.visited=[]
            self.pos={}
            self.ids={}
            self.changed=pinned['mtr_binding'][0]
            self.buf=data.copy()
            if issue in pinned:
                path=pinned[issue][0]
                self.buf[path]=b'!'+data[path][1:]
        def uname(self):return box(nodename='wrong' if self.issue=='host' else 'newslab-server-241')
        def getuid(self):return 101
        geteuid=getuid
        def path(self,n,d):return n if d is None else posixpath.join(self.fds[d],n)
        def info(self,p):
            inode=self.ids.setdefault(p,500+len(self.ids))
            mode=stat.S_IFREG if p in data else stat.S_IFDIR
            if p==ns['ROOT']:inode=45501673+int(self.issue=='anchor')
            if p==self.changed:
                if self.issue=='symlink':mode=stat.S_IFLNK
                if self.issue=='alias':inode=self.ids[pinned['access_io'][0]]
            return box(st_ino=inode,st_dev=2065,st_uid=101,st_mode=mode,st_mtime_ns=1,st_ctime_ns=2,st_size=len(self.buf.get(p,b'')))
        def stat(self,n,dir_fd=None,follow_symlinks=False):
            p=self.path(n,dir_fd)
            s=self.info(p)
            if self.issue=='changed' and p==self.changed and len(self.visited)==15:s.st_ctime_ns+=1
            return s
        def open(self,n,flags,dir_fd=None):
            p=self.path(n,dir_fd)
            if p in data:
                if flags!=58:raise OSError('flags')
                self.visited.append(p)
            elif flags!=15 or not all((p=='/' or any(path.startswith(p+'/') for path in data),)):raise OSError('directory')
            fd=7+len(self.fds)
            self.pos[fd]=0
            self.fds[fd]=p
            return fd
        def fstat(self,fd):return self.info(self.fds[fd])
        def read(self,fd,n):
            p=self.fds[fd]
            start=self.pos[fd]
            self.pos[fd]+=n
            if self.issue=='short' and p==self.changed:return b''
            return self.buf[p][start:start+n]
        def close(self,fd):self.fds.pop(fd)
    def trial(issue=None):
        ns['pwd']=box(getpwuid=lambda i:box(pw_name='wrong' if issue=='user' else 'thsxw'))
        fs=FS(issue)
        r=ns['outcome'](fs)
        eq('no handles '+str(issue),len(fs.fds),0)
        if issue is None:eq('exactly once',sorted(fs.visited),sorted(data))
        return r
    want=dict(kind='P07_STATIC_ONLY',seed=20261007,hashes=expect,installation_verified=False,loaded=False,authorization=False)
    eq('07 complete',trial()==(0,want),True)
    for issue in pinned:
        eq('one byte '+issue,trial(issue),(5,dict(kind='HOLD',reason='inner_digest')))
    for issue,why in [('host','host'),('user','account'),('anchor','anchor'),('alias','source_alias'),('symlink','not_regular'),('short','short'),('changed','path_change')]:
        eq(issue,trial(issue),(5,dict(kind='HOLD',reason=why)))
    raw('C7696')
    me()
    log('RESULT: PASS')
