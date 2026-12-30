"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DIR_PREP_29I.md",
  "e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7"
 ],
 "C5401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DIR_PREP_29I.txt",
  "5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5"
 ],
 "C5307": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "C5309": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C5300": [
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "C5301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "C5313": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt",
  "0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C4245": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "C4301": [
  "cl_mainline_coord_resume_20261226/takeover/records/receive29i_a.txt",
  "c6b1f8718b96a2276294f5753de34849deb6be70baf4623d72d55d9db453628d"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4400": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C4401": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5402": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_dirs.py",
  "fd74f2cd10839dfcd7ead1d0d17449d2385cabafb7272778f57fe40a50a9f1b6"
 ],
 "C5403": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_dirs.txt",
  "1a57a9ac18d2ffc3de6975f05c0e6ce9adc7313eb6a0d105cf6a16c2f33c14f6"
 ],
 "C5404": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_dirs.txt').open('x',encoding='utf-8') as out:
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
    import ast, io, stat
    from types import SimpleNamespace as NS
    me()
    for k,name,h in (("C5406","PLAN_DIRS_29I.md",sys.argv[2]),("C5407","CLAIMS_PLAN_DIRS_29I.txt",sys.argv[3])):
        pins[k]=[str((W/name).relative_to(T)),h]
    pair('C5406','C5407')
    pair('C5400','C5401')
    eq("local step",lines('C5403')[-1],"RESULT: PASS")
    src=raw("C5404")
    log("request byte length",len(src))
    source=src.decode('ascii')
    config=json.loads(raw("C4807"))["branches"]
    old=json.loads(raw("C5307"))["results"]
    routes=dict(config["disks"]["parents"],control=config["disks"]["control"])
    fixed=[]
    for role,depth in (("home",3),("evo",3),("control",4)):
        pieces=routes[role].split("/")[1:]
        fixed.append((role,pieces[:depth],pieces[depth:],tuple(old[role]["anchor"])))
    eq("tails",[t for k,b,t,v in fixed],[["dev0607_26"],["cl829_mtr_scoring","dev0607_26"],["dev0607_control","01_s06_f3"]])
    prefix="nvidia-smi --help >/dev/null 2>&1 || exit $?\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\nexec "+config["runtime_observed"]["interpreter"]+" -IBS -X utf8 -c '\n"
    def envelope(x):
        return x.startswith(prefix) and x.count("'")==2 and x.endswith("\n'\n") and "\r" not in x
    eq('P1 envelope',envelope(source),True)
    eq('P1 cache flag removed',envelope(source.replace(' -IBS ',' -IS ',1)),False)
    body=source[len(prefix):-2]
    tree=ast.parse(body)
    plan=ast.literal_eval(tree.body[1].value)
    eq('P1 canonical parent, tail and anchor from prior response',plan==tuple(fixed),True)
    eq('P1 changed step',ast.literal_eval(ast.parse(body.replace('01_s06_f3','02_s06_full',1)).body[1].value)==tuple(fixed),False)
    def scope(x):
        a=ast.parse(x)
        calls=[ast.unparse(z.func) for z in ast.walk(a) if isinstance(z,ast.Call)]
        return ([z.name for z in ast.walk(a) if isinstance(z,ast.alias)]==['json','os','stat','sys']
            and set(c for c in calls if c.startswith('os.'))=={'os.stat','os.open','os.fstat','os.access','os.close','os.getuid','os.geteuid','os.getgid','os.getegid','os.umask','os.mkdir','os.environ.get'}
            and calls.count('os.mkdir')==1 and 'os.mkdir(name, 0o700, dir_fd=fd)' in x
            and not set(calls).intersection({'open','exec','eval','__import__','compile'})
            and 'os.O_NOFOLLOW' in x and 'follow_symlinks=False' in x)
    eq('P1 operation allow list',scope(body),True)
    eq('P1 added enumeration',scope(body+'\nos.listdir(".")\n'),False)
    eq('P1 change mode',scope(body.replace('os.mkdir(name, 0o700','os.mkdir(name, 0o755',1)),False)
    eq('P1 follow a link',scope(body.replace('follow_symlinks=False','follow_symlinks=True',1)),False)
    payload=compile(body,'<exact-PC-memory-only>','exec',dont_inherit=True)
    targets=[tuple(base+tail[:i]) for _,base,tail,_ in fixed for i in range(1,len(tail)+1)]
    roots=[tuple(row[1]) for row in fixed]
    def entry(dev,ino):
        return NS(st_dev=dev,st_ino=ino,st_mode=stat.S_IFDIR|0o700,st_uid=1700)
    class Memory:
        O_PATH=1
        O_DIRECTORY=2
        O_NOFOLLOW=4
        O_CLOEXEC=8
        W_OK=2
        X_OK=1
        def __init__(self,fault):
            self.fault=fault
            self.environ={'USER':'other' if fault=='account' else 'thsxw'}
            self.tree={():entry(1,1)}
            self.fds={}
            self.changes=[]
            self.mask=None
            self.guards=[]
            self.nextfd=4
            for _,base,tail,(dev,ino) in fixed:
                for i in range(1,len(base)):
                    self.tree.setdefault(tuple(base[:i]),entry(1,100+len(self.tree)))
                self.tree[tuple(base)]=entry(dev,ino)
            parent=self.tree[roots[-1]]
            if fault=='anchor':parent.st_ino+=1
            if fault=='device':parent.st_dev+=1
            if fault=='owner':parent.st_uid+=1
            if fault=='setgid':parent.st_mode|=stat.S_ISGID
            if fault=='link':self.tree[('mnt','evo')].st_mode=stat.S_IFLNK|0o777
            if fault=='present':self.tree[targets[3]]=entry(parent.st_dev,907)
            if fault=='dangling':
                self.tree[targets[3]]=entry(parent.st_dev,908)
                self.tree[targets[3]].st_mode=stat.S_IFLNK|0o777
        def getuid(self):return 1700
        def geteuid(self):return 1701 if self.fault=='euid' else 1700
        def getgid(self):return 1700
        def getegid(self):return 1700
        def umask(self,v):self.mask=v
        def path(self,d,n):
            if n=='/' and d is None:return ()
            if not n or '/' in n or n in ('.','..'):self.guards.append('component')
            return self.fds[d][0]+(n,)
        def stat(self,n,*,dir_fd,follow_symlinks):
            if follow_symlinks is not False:self.guards.append('link')
            p=self.path(dir_fd,n)
            if p not in self.tree:raise FileNotFoundError()
            return self.tree[p]
        def open(self,n,flags,*,dir_fd):
            if flags!=15:self.guards.append('flags')
            p=self.path(dir_fd,n)
            obj=self.tree[p]
            fd=self.nextfd
            self.nextfd+=1
            self.fds[fd]=p,obj
            if self.fault=='swapped' and p==roots[2]:self.tree[p]=entry(obj.st_dev,obj.st_ino+1)
            return fd
        def access(self,n,mode,*,dir_fd,effective_ids):
            if (n,mode,effective_ids)!=('.',3,True):self.guards.append('access')
            return not (self.fault=='access' and self.fds[dir_fd][0]==roots[2])
        def fstat(self,fd):return self.fds[fd][1]
        def close(self,fd):del self.fds[fd]
        def mkdir(self,n,mode,*,dir_fd):
            p=self.path(dir_fd,n)
            if self.mask!=0o077 or mode!=0o700:self.guards.append('permissions')
            if p in self.tree or (p==targets[2] and self.fault=='race'):raise FileExistsError()
            if p==targets[4] and self.fault=='space':raise OSError(28,'full')
            node=entry(self.tree[p[:-1]].st_dev,900000+len(self.changes))
            self.changes.append(p)
            self.tree[p]=node
            if p==targets[1]:
                if self.fault=='mount':node.st_dev+=1
                if self.fault=='mode':node.st_mode|=4
                if self.fault=='newowner':node.st_uid+=1
            if p==targets[-1] and self.fault=='final':
                x=self.tree[targets[0]]
                self.tree[targets[0]]=entry(x.st_dev,x.st_ino+1)
    cases=[
        ('P1-P6','ok','CREATED','final',5,5),
        ('P2','account','ACCOUNT','identity',0,0),('P2','euid','IDENTITY','identity',0,0),
        ('P2','anchor','ANCHOR','preflight',0,0),('P2','device','ANCHOR','preflight',0,0),
        ('P2','owner','OWNER','preflight',0,0),('P2','access','ACCESS','preflight',0,0),
        ('P2','setgid','INHERIT','preflight',0,0),
        ('P3','present','EXISTS','preflight',0,0),('P3','dangling','EXISTS','preflight',0,0),
        ('P3','link','NOT_DIRECTORY','preflight',0,0),('P3','swapped','CHANGED','preflight',0,0),
        ('P4','race','CONFLICT','mkdir',2,2),('P4','space','OS_28','mkdir',4,4),
        ('P5','mount','VOLUME','verify',2,1),('P5','mode','PRIVATE','verify',2,1),
        ('P5','newowner','PRIVATE','verify',2,1),('P6','final','CHANGED','final',5,5)]
    for prop,fault,want,stage,count,nverified in cases:
        env=Memory(fault)
        output=io.BytesIO()
        def finish(code):raise SystemExit(code)
        modules={'os':env,'sys':NS(exit=finish,stdout=NS(buffer=output)),'json':json,'stat':stat}
        def provide(name,*args):return modules[name]
        built={k:__import__('builtins').__dict__[k] for k in ('__build_class__','Exception','OSError','FileNotFoundError','FileExistsError','str','dict','len','all','enumerate','reversed')}
        built['__import__']=provide
        rc=None
        try:exec(payload,{'__name__':'pc_simulation','__builtins__':built})
        except SystemExit as exc:rc=exc.code
        b=output.getvalue()
        f=json.loads(b)
        label=prop+' '+fault
        eq(label+' exit/state/phase/made/verified',(rc,f['state'],f['phase'],f['made'],len(f['verified'])),(0 if fault=='ok' else 1,want,stage,count,nverified))
        eq(label+' exact attempted successes and retention',env.changes==targets[:count] and all(v in env.tree for v in env.changes),True)
        eq(label+' unsafe effects and unclosed handles',(env.guards,len(env.fds)),([],0))
        eq(label+' exact frame',set(f)=={'origin','state','phase','role','level','made','verified'} and f['origin']=='P06_29I_241_DIRS_118' and b==(json.dumps(f,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
        if fault=='ok':
            keys=['home1','evo1','evo2','control1','control2']
            eq('P6 identities',all(f['verified'][k]==[env.tree[t].st_dev,env.tree[t].st_ino] for k,t in zip(keys,targets)),True)
    eq('executed in memory',len(cases),18)
    raw('C5404')
    me()
    log('RESULT: PASS')
print('P06 DIRS PC-only static and memory cases')
