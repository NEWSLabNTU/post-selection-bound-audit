from pathlib import Path
import hashlib,ast,shutil,difflib,json
D=Path(__file__).resolve().parent
X=D.parent
T=X.parents[1]
C=X/'cl1311_mt241_local_r2/code'
J=X/'cl1311_mtr139_r2'
P=X/'cl1324_mt/custody139/auto139'
out=D/'review2'
out.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(base,manifest):
 for row in (base/manifest).read_text().splitlines():
  h,n=row.split()
  assert sha(base/n)==h,n
assert sha(C/'FILES.tsv')=='738866f14dc92e93fce3d9b74a67082f1f2706f16ea6076b1a602c80d458e66b'
verify(C,'FILES.tsv')
verify(J,'PACKAGE.sha256')
assert sha(P/'parent.py')=='b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe'
delta=[]
def put(name,s,old=None):
 p=out/name;p.parent.mkdir(parents=True,exist_ok=True)
 if p.suffix=='.py':ast.parse(s)
 p.write_bytes(s.encode())
 if old:delta.extend(difflib.unified_diff(old.read_text().splitlines(True),s.splitlines(True),str(old.relative_to(T)),name))
 return sha(p)
def replace(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
policy="""def room30(p,now,free,busy,ram,credit,minimum,work):
    for k in ('from_ns','expires_ns','duration_ns','host_bytes'):
        if type(p[k]) is not int or p[k]<=0:return False
    if not (p['from_ns']<=now and now+p['duration_ns']<p['expires_ns']):return False
    if p['mode'] not in ('shared','exclusive','group_idle') or p['exclusive'] is not (p['mode']=='exclusive'):return False
    if busy and p['mode']!='shared':return False
    if p['cpu_io_ok'] is not True or p['priority_clear'] is not True:return False
    if p['mode']=='group_idle':
        if p['peak_mib'] is not None or p['margin_mib'] is not None or free<max(32000,minimum):return False
    elif not all(type(p[k]) is int and p[k]>0 for k in ('peak_mib','margin_mib')) or free<max(minimum,p['peak_mib']+p['margin_mib']):return False
    if not 0<=credit<=70*2**30:return False
    return ram>=p['host_bytes']+work-credit

def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

"""
site=C/'site241.py'
s=site.read_text()
s=s[:s.index('def gpu():')]+policy+"""def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        return sum(banks.values())
    except (OSError,KeyError,ValueError):return 0

"""+s[s.index('class Site'):]
s=s[:s.index('    def gpu0_released')]+"""    def gpu0_released(self):
        p=self.priority()
        require((p['run'],p['seed'],p['gpu'])==(RUN,self.seed,GPU))
        require(all(digest(p[k]) for k in ('priority_proof','resource_proof')))
        require(p['mode']!='exclusive')
        require(p['mode']=='group_idle' or digest(p['peak_proof']))
        require(p['host_bytes']>=self.release['memory_bytes'])
        if not self.current() or p['expires_ns']>self.release['expires_ns']:return False
        if shutil.disk_usage(ROOT).free<self.release['free_bytes']:return False
        def q(arg):
            return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',arg,'--format=csv,noheader,nounits'],
                env={'PATH':'/usr/bin'},text=True,timeout=10).strip()
        samples=[]
        for i in range(2):
            if i:time.sleep(1)
            u,d,f,t=map(str.strip,q('--query-gpu=uuid,driver_version,memory.free,utilization.gpu').split(','))
            require(u==GPU and d=='610.57.04')
            busy=bool(q('--query-compute-apps=pid')) or int(t)>0
            credit=credit30(p)
            ram=available30()
            now=time.time_ns()
            if not room30(p,now,int(f),busy,ram,credit,0,94*2**30):return False
            samples.append([now,int(f),int(t),busy,ram,credit])
        self.admission=dict(priority=self.release['priority_sha'],mode=p['mode'],samples=samples)
        return True
"""+s[s.index('    def hp07_and_wfo_clear'):]
s=replace(s,"p['exclusive'] is True and time.time_ns()<p['expires_ns']","p['mode'] in ('shared','exclusive','group_idle') and p['exclusive'] is (p['mode']=='exclusive') and p['from_ns']<=time.time_ns()<p['expires_ns']")
s=replace(s,"ROOT/'GPU0.priority.json'","ROOT/(str(self.seed)+'.GPU0.priority.json')")
s=replace(s,"pack(dict(grant=grant,live=hashed(f)))","pack(dict(grant=grant,live=hashed(f),admission=self.admission))")
s=replace(s,"require(type(r['expires_ns']) is int and time.time_ns()<r['expires_ns'])","require(type(r['expires_ns']) is int)")
s=replace(s,"    if role=='predict' and not (site.gpu0_released()", "    if not site.current():return 'queued'\n    if role=='predict' and not (site.gpu0_released()")
s=replace(s,"(self.role=='pair' or (self.lease_current()", "(self.pair_ready() if self.role=='pair' else (self.lease_current()")
s=replace(s,'    def priority(self):',"""    def pair_ready(self):
        p=self.release
        credit=credit30(p)
        ram=available30()
        now=time.time_ns()
        require(type(p['duration_ns']) is int and p['duration_ns']>0 and digest(p['resource_proof']))
        if not (p['priority_clear'] is True and p['cpu_io_ok'] is True and self.current()
                and now+p['duration_ns']<p['expires_ns'] and shutil.disk_usage(ROOT).free>=p['free_bytes']
                and ram>=p['memory_bytes']+94*2**30-credit):return False
        self.admission=dict(mode='cpu',at_ns=now,available=ram,credit=credit)
        return True
    def priority(self):""")
s=replace(s,'    return run_one(site,seed,role)',"    if role=='pair' and not site.pair_ready():return 'queued'\\n    return run_one(site,seed,role)")
ctl=C/'controller.py'
cc=replace(ctl.read_text(),"            require(site.grant_current(req,grant) is True)","            if not site.grant_current(req,grant):return 'queued'")
cc=replace(cc,"pack(dict(request=req,grant=grant,time_ns=time.time_ns()))","pack(dict(request=req,grant=grant,time_ns=time.time_ns(),admission=site.admission))")
cc=replace(cc,"        require(digest(grant) and site.verify_binding_capacity_and_isolation(req,grant) is True)","""        require(digest(grant))
        if not site.current():return 'queued'
        if role=='pair' and not site.pair_ready():return 'queued'
        if role=='predict' and not site.gpu0_released():return 'queued'
        require(site.verify_binding_capacity_and_isolation(req,grant) is True)""")
pins=[]
for line in (C/'FILES.tsv').read_text().splitlines():
 h,n=line.split()
 if n in ('site241.py','controller.py'):h=put('code/'+n,s if n=='site241.py' else cc,C/n)
 else:
  target=out/'code'/n;target.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(C/n,target)
 pins.append(h+'\t'+n)
source=put('code/FILES.tsv','\n'.join(pins)+'\n')
b=X/'cl1315_mt/bind_parent.py'
put('bind_parent.py',replace(b.read_text(),sha(C/'FILES.tsv'),source),b)
verify(out/'code','FILES.tsv')

# 139 future 08 only. No changes to live 07 custody or science gates.
shared=policy+"""def assess30(p,query,uuid,initial):
    import time
    samples=[]
    for i in range(2):
        if i:time.sleep(1)
        row=query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu')
        index,u,driver,free,util=map(str.strip,row.split(','))
        need((index,u,driver)==('0',uuid,'580.105.08'))
        busy=bool(query('--query-compute-apps=pid')) or int(util)>0
        now=time.time_ns()
        ram=available30()
        local=dict(p)
        if not initial:local['duration_ns']=1
        need(p['mode'] in ('shared','exclusive'))
        need(room30(local,now,int(free),busy,ram,0,12288,0))
        samples.append([row,now,busy,ram])
    return dict(mode=p['mode'],samples=samples)
"""
pa=(P/'parent.py').read_text()
pa=replace(pa,'def resources():',shared+'\ndef resources(p):')
pa=pa[:pa.index('    row=query(',pa.index('def resources(p)'))]+"""    row=assess30(p,query,'GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6',True)
"""+pa[pa.index('    fast,home=disk'):]
pa=replace(pa,"        self.window=z[","        self.slot=parse(evidence)['resource']['schedule']\n        self.window=z[")
pa=replace(pa,'        site=resources()',"""        site=resources(self.slot)
        site['resource_sha']=parse(read(RES/'approval.pins'))['resource']""")
put('future139/parent.py',pa,P/'parent.py')
cu=(P/'custody.py').read_text()
cu=replace(cu,"resource='RESERVED_08',valid_from=lo,valid_until=hi))","""resource='RESERVED_08',valid_from=lo,valid_until=hi,schedule=grant['schedule']))
    sched=grant['schedule']
    need(sched['from_ns']==lo*10**9 and sched['expires_ns']==hi*10**9)
    need(all(digest(sched[k]) for k in ('resource_proof','peak_proof','priority_proof')))""")
put('future139/custody.py',cu,P/'custody.py')
sj=(J/'site139.py').read_text()
sj=replace(sj,'def gpu_idle():',shared+"""
def gpu_idle(s,initial=False):
    if s=='08':
        path=HOME/'MT139-CL1311-07-a01.CL1324'/'reserved'
        data=read(path/'received')['resource']
        h=read(path/'approval.pins')['resource']
        need(digest(encode(data))==h and data['run']==name(s))
        if not initial:need(read(base(s)/'START.json')['site']['gpu']['resource_sha']==h)
        def query(arg):return cmd('nvidia-smi','-i','0',arg,'--format=csv,noheader,nounits')
        return dict(assess30(data['schedule'],query,GPU,initial),resource_sha=h)""")
sj=replace(sj,'gpu=gpu_idle()','gpu=gpu_idle(s,True)')
put('future139/site139.py',sj,J/'site139.py')
ctrl=replace((J/'control.py').read_text(),"if phase=='produce':gpu_idle()","if phase=='produce':gpu_idle(s)")
ctrl=replace(ctrl,"    create(top/'CLOSED.json'", "    if s=='08':gpu_idle(s)\n    create(top/'CLOSED.json'")
put('future139/control.py',ctrl,J/'control.py')
put('delta.diff',''.join(delta))
for name in ('code/site241.py','future139/parent.py','future139/site139.py'):
 tree=ast.parse((out/name).read_text())
 ns={}
 exec(compile(ast.Module([next(k for k in tree.body if getattr(k,'name',None)=='room30')],[]),name,'exec'),ns)
 p=dict(mode='shared',exclusive=False,from_ns=1,expires_ns=100,duration_ns=40,peak_mib=12000,margin_mib=2000,host_bytes=5*2**30,cpu_io_ok=True,priority_clear=True)
 for free,now,ok in [(15000,2,True),(13000,2,False),(15000,101,False)]:
  got=ns['room30'](p,now,free,True,75*2**30,29059829232,12288,94*2**30)
  assert got==ok
  print(name,free,now,got)
print('source',source)
