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
source(R/'entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a')
need(R.resolve(strict=True)==R and R.stat().st_uid==1000090 and stat.S_IMODE(R.stat().st_mode)==0o700)
raw=r'''"""Offline review only. No CLI. Original controller authenticates the fixed invocation,
order, final review, admission and custodian ticket before loading these bytes.
"""
import hashlib, json, os, re, resource, socket, stat, subprocess, sys, threading, time
from pathlib import Path as P
from types import SimpleNamespace as NS, ModuleType

BASE=P('/home/thsxw/cl788/wf1302b')
OUT=BASE.with_name('wf1302b_exit')
R=BASE/'review'
SEEDS=(20261006,20261007,20261008)
SIGN='d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09'
MAN='d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87'
PINS={'caller241':'2b5f647d3e94fb47c15ad7d6184d9993ce9842bad8c5fb67c5db493a21971c50',
      'verify_binding':'15902728808b2907135b821494367fbdd00c561b68171c7fd22cc1bb491020bf',
      'desktop':'e3be987a91f9038c03c9f9cf0a575147ceccbf6b65cf454a2e755b066464c95b'}
TEMPLATE='c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f'
FIELDS='seed attempt pc_session executor prelog_sha order_sha approval_sha args_sha outer_sha manifest binding issued_s expires_s watcher_armed exclusive_access_verified clear prior'.split()
PARTS={'intent':'.intent.json','child':'.child.json','terminal':'.json','consume':'.consume.json',
       'public':'.public.json','first':'.first.json','admin':'.admin.json'}
def need(ok):
    if not ok: raise ValueError('HOLD')
def sha(raw): return hashlib.sha256(raw).hexdigest()
def pin(d):
    need(type(d) is str and re.fullmatch('[0-9a-f]{64}',d))
    return d
def enc(o): return (json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def decode(raw):
    o=json.loads(raw)
    need(type(o) is dict and enc(o)==raw)
    return o
def attempt(seed):
    need(type(seed) is int and seed in SEEDS)
    return 'wf%d_a01'%seed
def directory(p):
    fd=os.open('/',os.O_PATH|os.O_DIRECTORY)
    try:
        need(p.is_absolute() and '..' not in p.parts and p.parts[1:4]==BASE.parts[1:4])
        for i,k in enumerate(p.parts[1:],1):
            nxt=os.open(k,os.O_PATH|os.O_NOFOLLOW|os.O_DIRECTORY,dir_fd=fd)
            os.close(fd)
            fd=nxt
            st=os.fstat(fd)
            if i<4:
                need(st.st_uid in (0,os.geteuid()) and not st.st_mode&0o022)
            else:
                need(p.parts[4] in (BASE.name,OUT.name))
                need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==(0o300 if k=='private' else 0o700))
        return os.dup(fd)
    finally: os.close(fd)
def read(p,digest=None,limit=16777216):
    d=directory(p.parent)
    try: fd=os.open(p.name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=d)
    finally: os.close(d)
    with os.fdopen(fd,'rb') as f:
        st=os.fstat(fd)
        modes=(0o444,) if p.name=='RECEIPT.json' else (0o400,0o600)
        need(st.st_uid==os.geteuid() and stat.S_ISREG(st.st_mode) and st.st_nlink==1)
        need(stat.S_IMODE(st.st_mode) in modes and st.st_size<=limit and (st.st_size or digest==sha(b"")))
        raw=f.read(limit+1)
        need(len(raw)==st.st_size and (digest is None or sha(raw)==pin(digest)))
        return raw
def absent(p):
    try: p.lstat()
    except FileNotFoundError: return True
    return False
def store(p,raw):
    need(p.parent==OUT)
    d=os.open(OUT,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:
        fd=os.open(p.name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=d)
        with os.fdopen(fd,'wb') as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
        os.fsync(d)
    finally: os.close(d)
    need(read(p)==raw)
    return sha(raw)
def module(name,checked):
    m=ModuleType(name)
    exec(compile(checked,name+'.py','exec',dont_inherit=True),m.__dict__)
    return m
# Additional, explicitly reviewed administrative mapping. Never replace a scientific ID.
OLD='wf20261006_a01'
OLD_TICKET='beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8'
OLD_APPROVAL='428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a'
OLD_TERMINAL='78b0cbaf1cbee8312180268655391bd61b56342caa37e807f9f1a1f682226dfc'
def stem(a):
    need(a in tuple(attempt(s) for s in SEEDS))
    return ('adm02.' if a==OLD else '')+a
def check_original():
    old=decode(read(R/(OLD+'.ticket.json'),OLD_TICKET))
    need(old['approval_sha']==OLD_APPROVAL and old['attempt']==OLD and old['seed']==SEEDS[0])
    read(R/'approval.txt',OLD_APPROVAL)
    def old_frame(suffix,h):
        x=decode(read(OUT/(OLD+suffix),h))
        need(x['attempt']==OLD)
        return x
    d=old_frame('.done.json','dbe893a15e4c84aab26718c9f62875119fa93a1e5cac365060c480ca2e5cc4ca')
    need(d['status']=='HOLD' and d['terminal_sha']==OLD_TERMINAL)
    prior=old_frame('.intent.json',d['intent_sha'])
    term=old_frame('.json',OLD_TERMINAL)
    need(prior['ticket_sha']==term['ticket_sha']==OLD_TICKET and term['intent_sha']==d['intent_sha'])
    need(prior['parent']==term['parent'] and prior['state']=='BEFORE_SPAWN' and term['state']=='NOT_INVOKED')
    need(all(term[k] is None for k in ('pid','wait_status','exit_code','signal')))
    need(old_frame('.admin.json',d['admin_sha'])['status']=='HOLD')
    ram=old_frame('.room.json','19144e285f14d4ed6fbc2e863d8a4a2f05cf933a955cd6becc5c7dad89425fd1')
    need(ram['net']<ram['required']==16*2**30)
    for k in ('public','first','child','consume'):
        need(d[k+'_sha'] is None and absent(OUT/(OLD+PARTS[k])))
def adapt_persist(m,a):
    if a!=OLD:return
    original=m.outer.persist
    def store06(dirfd,name,item):
        need(name in (OLD+'.intent.json',OLD+'.child.json',OLD+'.json') and item['attempt']==OLD)
        need(item['ticket_sha']!=OLD_TICKET)
        return original(dirfd,'adm02.'+name,item)
    m.outer.persist=store06
def view(a,part): return OUT/(stem(a)+('.room.json' if part=='room' else PARTS[part]))
def chain(a):
    hashes={}
    for k in PARTS:
        try: hashes[k+'_sha']=sha(read(view(a,k)))
        except Exception: hashes[k+'_sha']=None
    return hashes

from pathlib import Path
UID=1000090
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

def credit30(p):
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
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0

def resource30():
    need(os.getuid()==os.geteuid()==UID and socket.gethostname()=='newslab-server-241')
    p=dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True)
    c=credit30(p)
    r=available30()
    need(0<=c<=70*2**30)
    return dict(available=r,credit=c,net=r+c-94*2**30,required=16*2**30)

class Site:
    def __init__(self,seed,ticket_sha):
        self.seed,self.a,self.ticket_sha=seed,attempt(seed),pin(ticket_sha)
        self.root=BASE/'runs'/str(seed)
        self.path=R/(stem(self.a)+'.ticket.json')
        self.ticket=read(self.path,ticket_sha)
        t=self.t=decode(self.ticket)
        need(set(t)==set(FIELDS) and attempt(t['seed'])==t['attempt']==self.a)
        for k in FIELDS[4:11]: pin(t[k])
        need(t['manifest']==MAN and type(t['prior']) is list and len(t['prior'])==SEEDS.index(seed))
        need(all(type(t[k]) is str and t[k].strip() for k in ('pc_session','executor')))
        need(t['pc_session']!=t['executor'] and all(t[k] is True for k in FIELDS[13:16]))
        need(all(type(t[k]) is int for k in ('issued_s','expires_s')))
        self.live()
        self.order=read(R/'decision.txt',t['order_sha'])
        need(t['approval_sha']!=OLD_APPROVAL and ticket_sha!=OLD_TICKET)
        need(t['expires_s']-t['issued_s']==1800)
        self.deadline=time.monotonic()+min(1800,t['expires_s']-time.time())
        read(R/'approval_adm02.txt',t['approval_sha'])
        check_original()
        self.released=threading.Event()
        self.mods=NS(**{k:module(k,read(R/(k+'.py'),v)) for k,v in PINS.items()})
        self.ready,self.stop=threading.Event(),threading.Event()
        self.seen=self.bad=self.armed=False
        self.watch=threading.Thread(target=self.observe)
    def live(self):
        need(self.t['issued_s']<=time.time()<self.t['expires_s'])
        need(read(self.path,self.ticket_sha)==self.ticket)
    def save(self,k,obj):
        return store(view(self.a,k),enc(dict(obj,attempt=self.a,seed=self.seed)))
    def authenticated_snapshot_and_fixed_modules(self,name):
        need(name==self.a)
        t,m=self.t,self.mods
        table=read(BASE/'sign.json',SIGN)
        s=decode(table)
        exe,ver,h=s['python']
        need(sys.executable=='/usr/bin/python3' and P(sys.executable).resolve(strict=True)==P('/usr/bin/python3.10'))
        need(sys.version=='3.10.12 (main, Dec  2 2026, 15:13:05) [GCC 11.4.0]')
        need(sha(P(sys.executable).resolve(strict=True).read_bytes())=='badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9')
        need(exe=='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
        need(P(exe).resolve(strict=True)==P(exe+'3.10') and sha(P(exe).resolve(strict=True).read_bytes())==h)
        probe=subprocess.check_output([exe,'-IBS','-c','import sys,json;print(json.dumps([sys.executable,sys.version]))'],
            env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','CUDA_VISIBLE_DEVICES':''},timeout=20)
        need(json.loads(probe)==[exe,ver])
        self.numeric_exe=exe
        manifest=read(R/'CODE43.projected.sha256',MAN)
        code={}
        for line in manifest.decode('ascii').splitlines():
            digest,n=line.split('  ')
            code[n]=read(BASE/'code'/n,digest)
        need(len(code)==43)
        for n in ('codefiles','realbind','receipt'):
            setattr(m,n,module(n,code['cl449/'+n+'.py']))
        template=read(R/'outer.template.py',TEMPLATE)
        args=read(R/'arguments.tsv',t['args_sha'])
        outer=read(R/'outer.py',t['outer_sha'])
        need(outer==template.replace(b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS',sha(args).encode('ascii')))
        m.outer=module('outer',outer)
        adapt_persist(m,self.a)
        owners={}
        meta=None
        for seed in SEEDS:
            k=str(seed)
            a=attempt(seed)
            d=s['systems'][k]
            owners[seed]=read(BASE/'authority'/(k+'.owner.json'))
            o=decode(owners[seed])
            metadata={key:o[key] for key in ('owner','signed_at','decision_path')}
            need(all(type(v) is str and v.strip() for v in metadata.values()))
            if meta is None: meta=metadata
            need(meta==metadata and owners[seed]==enc(dict(meta,seed=seed,attempt=a,scope=m.caller241.SCOPE,
                 decision_sha256=sha(self.order),sign_sha256=SIGN,binding=d['binding'],release=d['release'])))
        d=s['systems'][str(self.seed)]
        need(t['binding']==d['binding'])
        def authority(kind):
            return read(BASE/'authority'/('%d.%s.json'%(self.seed,kind)),d[kind])
        x=NS(seed=self.seed,recheck=read(R/'RECHECK.tsv',m.caller241.TABLE),
            unbound_real=read(R/'unbound.py',m.caller241.REAL),owner=owners[self.seed],owners=owners,
            arguments=args,sign=table,binding=read(BASE/('%d.json'%self.seed),d['binding']),
            unlock=authority('unlock'),release=authority('release'),launcher=read(BASE/'launch241.py',s['launcher']),
            template=template,outer=outer,approved_outer=sha(outer),approved_arguments=sha(args),
            decision=self.order,registration=read(BASE/'plan.md',d['plan']),runtime_pins=[s['python'],s['packages']],
            approved_plan_path=str(BASE/'plan.md'),code=code,ticket=self.ticket,verified_code_manifest=MAN,
            final_unlock_hashes={i:s['systems'][str(i)]['unlock'] for i in SEEDS})
        return x,m
    def authenticated_prior_closures(self,ident):
        result=[]
        for i,row in zip(SEEDS,self.t['prior']):
            need(set(row)==set('seed digest previous terminal_sha public_sha admin_sha'.split()))
            a=attempt(row['seed'])
            need(i==row['seed'])
            done=decode(read(OUT/(stem(a)+'.done.json')))
            hashes=chain(a)
            need(done['attempt']==a and done['seed']==i and done['status']=='PENDING')
            need(all(v and done[k]==v for k,v in hashes.items()))
            need(all(hashes[k]==pin(row[k]) for k in ('terminal_sha','public_sha','admin_sha')))
            term=decode(read(view(a,'terminal')))
            admin=decode(read(view(a,'admin')))
            public=self.mods.verify_binding.decode(read(view(a,'public')))
            need(term['archive_declaration']=='DECLARED' and term['state']=='EXIT_ZERO' and term['wait_status']==0)
            need(admin['status']=='MATCHED' and public['launch_id']==a and public['status']=='SUCCESS')
            need(public['binding_sha256']==admin['binding_sha256'] and public['system']==i)
            # Inclusion by the authenticated PC certifies the external closure and lock.
            result.append(NS(**row,attempt=a,args_sha=term['args_sha'],manifest=public['code_manifest_sha256'],
                         closed=True,conflict=False,first='SUCCESS_LOCKED',status='ACCOUNTED_DECLARATION_ONLY'))
        return result
    def verify_predecessor(self,entry,ident):
        a=entry.attempt
        prev=decode(read(R/(stem(a)+'.ticket.json'),decode(read(view(a,'terminal')))['ticket_sha']))
        return (prev['attempt']==a and prev['prior']==self.t['prior'][:SEEDS.index(entry.seed)]
                and all(prev[k]==self.t[k] for k in ('approval_sha','order_sha','args_sha','outer_sha','manifest'))
                and prev['binding']==decode(read(view(a,'admin')))['binding_sha256']
                and entry.digest!=entry.previous)
    def verify_order_condition(self,ident,previous):
        rows=self.t['prior']
        return (previous==(rows[-1]['digest'] if rows else None) and len({r['digest'] for r in rows})==len(rows)
                and all(ident[k]==self.t[k] for k in ('attempt','seed','args_sha','manifest','binding','outer_sha'))
                and ident['ticket_sha']==self.ticket_sha)
    def no_unresolved_or_prior_attempt(self,ident):
        os.close(directory(BASE/'runs'))
        os.close(directory(OUT))
        for s in SEEDS[SEEDS.index(self.seed):]:
            a=attempt(s)
            if not absent(OUT/(stem(a)+'.armed.json')):return False
            if not (absent(BASE/'runs'/str(s)) and absent(OUT/(stem(a)+'.done.json'))
                    and all(absent(view(a,k)) for k in (*PARTS,'room'))): return False
        return self.t['clear'] and ident['attempt']==self.a
    def verify_actual_tree_runtime_roots_and_order(self,x,m,ident):
        self.live()
        need(socket.gethostname()==m.caller241.HOST and ident['host']==socket.gethostname())
        need(x.ticket==self.ticket and ident['registration']==sha(x.registration))
        need(self.root==P(decode(x.binding)['run_root']) and absent(self.root))
        # Original launch241 checks the actual ordered distributions before reservation.
        return (str(BASE)==m.caller241.BASE and ident['scope']==m.caller241.SCOPE
                and x.runtime_pins[0][0]==self.numeric_exe and len(x.runtime_pins[1])==166)
    def observe(self):
        try:
            path=self.root/'public'/self.a/'RECEIPT.json'
            self.ready.set()
            while not self.released.wait(.2):
                if self.stop.is_set():return
            while True:
                last=self.stop.is_set()
                try: raw=read(path,limit=65536)
                except FileNotFoundError:
                    if last: return
                    self.stop.wait(1)
                    continue
                ns=time.time_ns()
                digest=store(view(self.a,'public'),raw)
                self.save('first',dict(public_sha=digest,observed_ns=ns))
                self.seen=True
                return
        except BaseException:
            self.bad=True
    def verify_desktop_precommit_and_live_watcher(self,ident):
        self.live()
        need(self.t['watcher_armed'] and self.t['exclusive_access_verified'] and ident['ticket_sha']==self.ticket_sha)
        store(OUT/(stem(self.a)+'.armed.json'),enc(dict(attempt=self.a,seed=self.seed,
              parent=os.getpid(),ticket_sha=self.ticket_sha,armed_ns=time.time_ns())))
        self.wait_room('preintent')
        self.watch.start()
        return self.ready.wait(5) and self.watch.is_alive() and not self.bad
    def match_exclusive_exit_directory(self,path,info,ident):
        fd=directory(OUT)
        try: return os.path.samestat(info,os.fstat(fd)) and path==str(OUT) and ident['attempt']==self.a
        finally: os.close(fd)
    def remaining(self):
        return min(self.deadline-time.monotonic(),self.t['expires_s']-time.time())
    def wait_room(self,phase):
        need(phase in ('preintent','preconsume'))
        while True:
            self.live()
            need(self.remaining()>30 and not self.armed and not self.bad)
            if phase=='preconsume':need(self.watch.is_alive())
            result=subprocess.run(['/usr/bin/nvidia-smi','-i','0','--query-gpu=index,name,memory.free',
                                   '--format=csv,noheader,nounits'],capture_output=True,check=True,
                                   env={'LANG':'C','PATH':'/usr/bin:/bin'},timeout=15)
            idx,model,free=[v.strip() for v in result.stdout.decode('ascii').split(',')]
            need(idx=='0' and model==self.mods.caller241.RUNTIME['device_name'] and free.isdecimal())
            ram=resource30()
            ns=time.time_ns()
            self.live()
            need(self.remaining()>30 and 0<=ram['credit']<=70*2**30)
            if int(free)>=7449 and ram['net']>=ram['required']==16*2**30:
                return ram,int(free),ns
            time.sleep(min(15,max(0,self.remaining()-30)))
    def consume_once_with_desktop_armed(self,ident,intent_sha,parent,ticket):
        self.live()
        need(not self.armed and ticket==self.ticket and parent==os.getpid())
        raw=read(view(self.a,'intent'),intent_sha)
        intent=decode(raw)
        need(intent['state']=='BEFORE_SPAWN' and intent['parent']==parent)
        need(all(intent[k]==ident[k] for k in ('attempt','host','args','args_sha','script_sha','ticket_sha')))
        ram,free,ns=self.wait_room('preconsume')
        need(absent(self.root) and self.watch.is_alive() and not self.bad)
        need(read(view(self.a,'intent'),intent_sha)==raw)
        self.save('room',dict(**ram,measured_ns=ns,free_mib=free))
        self.live()
        need(self.remaining()>30 and not self.bad and self.watch.is_alive() and absent(self.root))
        self.save('consume',dict(intent_sha=intent_sha,parent=parent,ticket_sha=self.ticket_sha,
                  prelog_sha=self.t['prelog_sha'],consumed_ns=time.time_ns(),free_mib=int(free)))
        self.armed=True
        self.released.set()
        self.live()
        need(self.remaining()>0)
        return self.watch.is_alive() and not self.bad and absent(self.root)
    def admin(self,term):
        need(self.armed and term['attempt']==self.a and term['ticket_sha']==self.ticket_sha)
        need(type(term['wait_status']) is int and term['state'] in
             ('EXIT_ZERO','EXIT_OTHER','EXIT_TWO_ORIGIN_UNPROVED','SIGNAL'))
        raw=read(self.root/'private'/('ACCESS_'+self.a),limit=160)
        prefix=('%s DEV_READ_RESERVED %d '%(self.t['binding'],self.seed)).encode('ascii')
        need(raw.startswith(prefix) and re.fullmatch(rb'[1-9][0-9]{0,18}\n',raw[len(prefix):]))
        return dict(status='MATCHED',binding_sha256=self.t['binding'],event='DEV_READ_RESERVED',
                    time_ns=int(raw[len(prefix):]),marker_sha256=sha(raw))
    def run(self):
        terminal_sha=None
        try:
            result=self.mods.caller241.call_one(self,self.seed)
            need(result['independent_status']=='PENDING')
            terminal_sha=pin(result['server_evidence'])
        except BaseException:
            self.bad=True
        finally:
            self.stop.set()
            if self.watch.ident is not None: self.watch.join()
        state='HOLD'
        try:
            need(terminal_sha is not None)
            term=decode(read(view(self.a,'terminal'),terminal_sha))
            admin=self.admin(term)
        except Exception:
            admin={'status':'HOLD'}
        self.save('admin',admin)
        hashes=chain(self.a)
        if (not self.bad and self.seen and all(hashes.values()) and admin['status']=='MATCHED'
                and hashes['terminal_sha']==terminal_sha and term['state']=='EXIT_ZERO'
                and term['wait_status']==0 and term['archive_declaration']=='DECLARED'
                and term['child_record_sha']==hashes['child_sha'] and term['intent_sha']==hashes['intent_sha']):
            state='PENDING'
        store(OUT/(stem(self.a)+'.done.json'),enc(dict(hashes,attempt=self.a,seed=self.seed,
                                                 status=state,finished_ns=time.time_ns())))
        return state

def execute_approved(seed,ticket_sha):
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()!=0)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    os.chdir('/')
    return Site(seed,ticket_sha).run()

if __name__=='__main__':
    raise SystemExit('No standalone invocation')
'''.encode('utf8')
h='effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'
need(sha(raw)==h)
compile(raw,'entry_adm02.py','exec')
p=R/'entry_adm02.py'
with p.open('xb') as f:
    need(f.write(raw)==len(raw))
    os.fchmod(f.fileno(),0o400)
    f.flush()
    os.fsync(f.fileno())
d=os.open(R,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
try:os.fsync(d)
finally:os.close(d)
print('ADD_ONLY',p,h,sha(source(p,h)))
WFCODE
