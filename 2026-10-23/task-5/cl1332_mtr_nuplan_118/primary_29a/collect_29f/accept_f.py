"""P06 29F, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_f.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    from types import SimpleNamespace as Obj, ModuleType
    from functools import partial
    from io import StringIO
    import copy,stat,traceback

    def raw(k):
        path,pin=pins[k]
        buf=(T/path).read_bytes()
        eq(k+' bytes',sha(buf),pin)
        return buf

    def program(k):
        if k not in ('C4407','C4606','C4607'):raise AssertionError('ordinary callbacks only')
        m=ModuleType(k)
        exec(compile(data[k],k,'exec'),m.__dict__)
        return m

    def check(ok,reason):
        if not ok:raise AssertionError(reason)

    def rejected(label,fn,kind,why):
        try:fn()
        except kind as e:observed=str(e)
        else:observed='ACCEPTED'
        eq(label,observed,why)

    def disk_case(fault=''):
        # In-memory responses for every system-facing call, including openat and clocks.
        class Fake:
            O_PATH=1
            O_DIRECTORY=2
            O_NOFOLLOW=4
            O_CLOEXEC=8
            W_OK=2
            X_OK=1
            ST_RDONLY=1
            def __init__(self):
                self.round=0
                self.path=self
                self.fds={}
                self.count=0
                self.visits=[]
                self.reads=[]
                self.pauses=[]
                a='/sys/devices/pci-A/ata1/host0/block/x'
                b='/sys/devices/pci-B/nvme/c1/ns'
                self.leaves=[a+'/x1',b]
                self.links={
                    '/sys/dev/block/8:1':a+'/x1','/sys/dev/block/8:0':a,
                    '/sys/dev/block/259:0':b,a+'/device':'/sys/devices/pci-A/ata1/host0/d1',
                    a+'/device/subsystem':'/sys/bus/scsi',b+'/device':'/sys/devices/pci-B/nvme/c1',
                    b+'/device/subsystem':'/sys/class/nvme'}
                self.attrs={a+'/x1/dev':'8:1',a+'/x1/partition':'1',a+'/dev':'8:0',
                            a+'/device/type':'0',a+'/device/wwid':'naa.'+'1'*16,
                            b+'/dev':'259:0',b+'/device/transport':'pcie',b+'/wwid':'eui.'+'2'*16}
                if fault=='virtual':self.links['/sys/dev/block/259:0']='/sys/devices/virtual/block/dm-0'
                if fault=='shared':self.attrs[b+'/wwid']='eui.'+'1'*16
                if fault=='unknown':self.attrs[b+'/wwid']='eui.'+'0'*16
                if fault=='transport':self.attrs[b+'/device/transport']='tcp'

            def open(self,part,flags,dir_fd=None):
                check(flags==15,'directory flags')
                if dir_fd is None:
                    check(part=='/','root')
                    path='/'
                else:
                    check('/' not in part and part not in ('','.','..'),'component')
                    path=self.fds[dir_fd].rstrip('/')+'/'+part
                    check(any((s+'/').startswith(path+'/') for s in targets),'unexpected directory')
                if (fault=='home' and path==home) or (fault=='control' and path==ctrl):
                    raise FileNotFoundError
                self.count+=1
                self.fds[self.count]=path
                return self.count

            def close(self,fd):self.fds.pop(fd)
            def fstat(self,fd):
                p=self.fds[fd]
                self.visits.append(p)
                dev={home:101,evo:202,ctrl:202 if fault=='control_disk' else 101}[p]
                return Obj(st_dev=dev,st_ino=targets.index(p)+11)
            def access(self,name,mode,dir_fd,effective_ids):
                check(name=='.' and mode==3 and effective_ids and self.fds[dir_fd] in (home,evo),'access')
                return not (fault=='permission' and self.fds[dir_fd]==evo)
            def fstatvfs(self,fd):
                n={home:[45,41],evo:[82,77]}[self.fds[fd]][self.round]
                return Obj(f_flag=0,f_bavail=n,f_frsize=4096)
            def major(self,dev):return {101:8,202:259}[dev]
            def minor(self,dev):return {101:1,202:0}[dev]
            def realpath(self,path,strict):
                check(strict,'realpath')
                return self.links[path]
            def text_file(self,path,mode,encoding):
                check((mode,encoding)==('r','ascii'),'attribute mode')
                a,b=self.leaves
                if path==b+'/partition':raise FileNotFoundError
                if path in [a+'/stat',b+'/stat']:
                    self.reads.append((self.round,path))
                    numbers={a+'/stat':[50,54],b+'/stat':[62,61 if fault=='rollback' else 69]}
                    value='1 2 3 4 5 6 '+str(numbers[path][self.round])+' 8 9 10 11'
                elif path==b+'/wwid' and self.round and fault=='changed':
                    value='eui.'+'3'*16
                else:value=self.attrs[path]
                return StringIO(value+'\n')
            def now(self):return [100,200][self.round]
            def pause(self,seconds):
                self.pauses.append(seconds)
                self.round+=1

        fake=Fake()
        d.sys=Obj(platform='linux')
        d.os=fake
        d.open=fake.text_file
        d.Linux.now=staticmethod(fake.now)
        d.Linux.pause=staticmethod(fake.pause)
        given=dict(route)
        if fault=='scope':given['control']='UNASSIGNED'
        def run():
            packet=recv.source_part(given,'disks','fixture',partial(d.disks,interval_s=0.0000001))
            return packet['body']
        return run,fake

    def software_case(fault=''):
        env=dict(i.split('=',1) for i in export.split()[1:])
        if fault=='environment':env['OMP_NUM_THREADS']='2'
        fake=Obj(platform='linux',executable=python,orig_argv=[python,'-B','fixture'],
                 flags=Obj(dont_write_bytecode=True),path=['fixture']+env['PYTHONPATH'].split(':'),
                 modules={'access_io':object()} if fault=='preloaded' else {})
        visits=[]
        calls=[]
        package={bundle+'/'+p for p in inside.values()}
        def resolve(p,strict):
            check(strict and (p==bundle or p in package),'unknown module path')
            if fault=='bundle' and p==bundle:raise FileNotFoundError
            if fault=='member' and p==bundle+'/packing_gate.py':raise FileNotFoundError
            return p
        def metadata(p,follow_symlinks):
            check(not follow_symlinks and (p==bundle or p in package),'metadata')
            visits.append(p)
            return Obj(st_mode=stat.S_IFDIR if p==bundle else stat.S_IFREG)
        r.os=Obj(path=Obj(realpath=resolve),stat=metadata,environ=env)
        r.sys=fake
        def observe(p):
            calls.append(p)
            check(p==bundle,'wrong measure input')
            if fault=='dependency':raise ImportError('synthetic only')
            result=copy.deepcopy(reference)
            if fault=='origin':result['modules']['access_io']['real']='different'
            if fault=='hash':result['modules']['wfledger.radii']['sha256']='0'*64
            if fault=='import':fake.modules['registered_scores']=object()
            return result
        source=data['C3201']+(b' ' if fault=='source' else b'')
        callback=partial(r.runtime_observed,first_template=data['C3206'],witness_bytes=source,
                         witness=Obj(measure=observe))
        def run():return recv.source_part(route,'runtime_observed','fixture',callback)['body']
        return run,visits,calls,package

    try:
        pins['C4609']=(str(W/'PLAN_P06_29F.md'),sys.argv[2])
        pins['C4610']=(str(W/'CLAIMS_PLAN_P06_29F.txt'),sys.argv[3])
        pair('C4609','C4610')
        data={k:raw(k) for k in pins if k not in ('C4609','C4610')}
        bindings=json.loads(data['C4406'])['bindings']
        for k in ('C3201','C3323','C3206'):
            eq('29D '+k,sha(data[k]),bindings[Path(pins[k][0]).name])
        recv,d,r=map(program,('C4407','C4606','C4607'))
        pre=json.loads(data['C3323'])['scope_only']
        first=json.loads(data['C3206'])
        spec=first['spec_template']
        bundle,ctrl,python=spec['bundle'],spec['control'],pre['interpreter']
        home,evo=pre['parents']['home'],pre['parents']['evo']
        targets=(home,evo,ctrl)
        route=dict(parents=pre['parents'],control=ctrl,bundle=bundle)
        export=next(s for s in first['worker_template'].splitlines() if s.startswith('export '))
        eq('scope',(spec['step'],spec['mode'],spec['seed'],spec['split']),('01_s06_f3','f3',20261006,'dev'))
        run,fake=disk_case()
        observed=run()
        a,b=fake.leaves
        def expected(role,n,secs):
            dev,label,p={'home':(101,b'1',home),'evo':(202,b'2',evo)}[role]
            return dict(resolved=p,directory=True,writable=True,searchable=True,st_dev=dev,
                        underlying=[sha(label*16)],f_bavail=n,f_frsize=4096,write_sectors=secs)
        want=dict(control=ctrl,control_dev=101,rounds=[
            dict(at_ns=100,parents=dict(home=expected('home',45,50),evo=expected('evo',82,62))),
            dict(at_ns=200,parents=dict(home=expected('home',41,54),evo=expected('evo',77,69)))])
        eq('F1 complete body',observed==want,True)
        eq('F1 ordered targets and bounded stat reads',
           (fake.visits==list(targets)*2,fake.reads==[(i,p+'/stat') for i in [0,1] for p in [a,b]],
            fake.pauses,len(fake.fds)),(True,True,[0.0000001],0))
        for role,answer in [('home',(167936,2048)),('evo',(315392,3584))]:
            x,y=[point['parents'][role] for point in observed['rounds']]
            eq('F1 '+role+' available and written bytes',(y['f_bavail']*y['f_frsize'],
               (y['write_sectors']-x['write_sectors'])*512),answer)
        negatives=[
            ('F1','rollback','counter_wrap'),('F1','changed','device_change'),
            ('F2','shared','shared_device'),('F2','unknown','physical_id'),
            ('F2','virtual','unsupported_stack'),('F2','transport','not_direct'),
            ('F3','home','home_parent_missing'),('F3','permission','parent_permission'),
            ('F3','scope','scope'),('F3','control_disk','control_device'),('F3','control','control_missing')]
        for group,fault,why in negatives:
            run,fake=disk_case(fault)
            rejected(group+' '+fault,run,d.Missing,why)
            eq(group+' '+fault+' open handles',len(fake.fds),0)
            if fault=='scope':eq('F3 out of scope directory opens',fake.count,0)
        inside={n:n+'.py' for n in ('scoring_entries','access_io','f3_inputs','mtr_binding',
                                    'preconditions','order_gate','packing_gate','registered_scores')}
        inside['wfledger']='wfledger/__init__.py'
        for n in ('scoring','storage','history','ledger','radii','packing'):
            inside['wfledger.'+n]='wfledger/'+n+'.py'
        def record(p,h):return dict(path=p,real=p,sha256=h)
        modules={n:record(bundle+'/'+p,spec['members'][p]) for n,p in inside.items()}
        for n in ('cl149_gate','cl131','cl131.common','cl131.scoring','numpy','h5py'):
            modules[n]=record('/synthetic/'+n,'e'*64)
        reference=dict(host='fixture',python=record(python,'f'*64),modules=modules,
                       versions=dict(python='sim1',numpy='sim2',h5py='sim3'))
        run,visits,calls,package=software_case()
        eq('F4 measured after absent control',run()==reference,True)
        eq('F4 scoped files and only one fake measurement',
           (len(visits),set(visits)==package|{bundle},calls==[bundle]),(16,True,True))
        negatives_sw=[
            ('F4','environment','interpreter_environment',0),('F4','source','witness_source',0),
            ('F4','bundle','bundle_missing',0),('F4','member','package_incomplete',0),
            ('F5','preloaded','business_preloaded',0),('F5','import','business_imported',1),
            ('F5','dependency','measure_incomplete',1),('F5','origin','deployed_origin',1),
            ('F5','hash','deployed_origin',1)]
        for group,fault,why,times in negatives_sw:
            run,visits,calls,package=software_case(fault)
            rejected(group+' '+fault,run,r.Missing,why)
            eq(group+' '+fault+' fake measurement count',len(calls),times)
        eq('single changes',(len(negatives),len(negatives_sw)),(11,9))
        log('Two independent callbacks, synthetic OS and fake witness only. No real collector I/O or original measure.')
        for k in pins:raw(k)
        me()
        log('RESULT: PASS')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('P06 29F in-memory acceptance')
