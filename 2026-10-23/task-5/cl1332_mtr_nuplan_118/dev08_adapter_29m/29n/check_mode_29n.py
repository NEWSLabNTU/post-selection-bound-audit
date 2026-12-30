"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7616": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "C7606": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C7607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5839": [
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt",
  "49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647"
 ],
 "C7614": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_original_js.txt",
  "d6ec29927c0cfe56e74e5b7e5ffd8752c000a2508852367c532d7cabacb80dd1"
 ],
 "C7615": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_local_js_r2.txt",
  "a97f2fd09691f88066fdef22d5a5c711f7ab4c28e2399d715580048577fcc3f4"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/check_mode_29n.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in (('C7635','PLAN_CAPACITY_29N.md',sys.argv[2]),('C7636','CLAIMS_PLAN_CAPACITY_29N.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C7635','C7636')
    import ast,types,io,contextlib,stat,ctypes,builtins
    pair('C7630','C7631')
    pins['C5838']=["cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py","dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab"]
    mapping,=[node.value for node in ast.parse(raw('C5838')).body if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='pins']
    count=len(ast.literal_eval(mapping))
    eq('static input dictionary count',count,10)
    eq('original static review',lines('C5839')[-1],'ACCEPTED_CHECK '+str(count))
    x=raw('C7614')
    eq('drafting key alone',x.replace(b'load("new:P06_DISKS_29I.sh")',b'load("b:"+load(\'nD\').C7606[0])').rstrip()==raw('C7615').rstrip(),True)
    script=raw('C7616').decode('ascii')
    old=raw('C7606').decode('utf8')
    eq('shell start',script.splitlines()[:2],old.splitlines()[:2])
    eq('interpreter',script.splitlines()[2],old.splitlines()[2].split(" -c '")[0]+" - <<'CAPACITY_29N'")
    eq('literal ending',script.splitlines()[-1],'CAPACITY_29N')
    code='\n'.join(script.splitlines()[3:-1])+'\n'
    eq('same original identity function', code.split('# 29N.')[0].strip()==raw('C7607').decode().split('def _one(')[0].strip(),True)
    wrapper=raw('C3895').decode('utf-8-sig')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('wrapper restrictions',sorted(pats),['DENY','RM'])
    eq('actual text hits',[k for k,v in pats.items() if v.search(script)],[])
    tree=ast.parse(code)
    # No shell, no backend. Supply fake pwd for the Windows import boundary.
    mains=tree.body[-1]
    eq('sole main block',isinstance(mains,ast.If) and ast.literal_eval(mains.test.comparators[0])=='__main__',True)
    box=types.SimpleNamespace
    def pc_import(name,*a,**kw):
        if name=='pwd':return box()
        return builtins.__import__(name,*a,**kw)
    ns={'__name__':'draft','__builtins__':dict(vars(builtins),__import__=pc_import)}
    exec(compile(tree,'candidate','exec'),ns)
    main=compile(ast.Module(body=[mains],type_ignores=[]),'entry','exec')
    eq('home/evo',ns['PARENTS'],dict(home='/home/thsxw/cl829_mtr_scoring/dev0607_26',evo='/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26'))
    eq('first anchor',ns['CONTROL'],'/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3')
    eq('own anchor',ns['candidates']('/mnt/disk1/thsxw'),['/mnt/disk1/thsxw'])
    eq('foreign tree excluded',ns['candidates']('/mnt/disk1/another'),[])
    eq('machine root alone',ns['candidates']('/'),['/'])
    def mount(i,p,fs='ext4',opts='rw',root='/'):
        return f'{i} 0 8:{i} {root} {p} {opts} - {fs} /dev/sd{i} rw,usrquota\n'
    for label,change in [('network',dict(fs='nfs4')),('ro',dict(opts='ro')),('bind subtree',dict(root='/other'))]:
        eq('filter '+label,ns['local_mounts']([mount(3,'/mnt/disk1',**change)]),{})
    def trial(**z):
        def use(k,d):return z.get(k,d)
        snap=[0]
        times=iter([100,1000000100])
        paths={1:'/home',2:'/mnt/evo',3:'/mnt/disk1',4:'/mnt/disk2'}
        body=''.join(mount(i,p) for i,p in paths.items())+mount(3,'/mnt/disk3')
        def opened(name,*a,**kw):
            if name!='/proc/self/mountinfo':raise ValueError()
            snap[0]+=1
            return io.StringIO(body)
        def number(fd):
            for i,p in paths.items():
                if fd==p or fd.startswith(p+'/'):return i
            return 0
        def fstat(fd):
            i=number(fd)
            if fd==ns['CONTROL']:i=use('control',1)
            return box(st_dev=i,st_ino=(use('inode',1) if i==1 and snap[0]==2 else 1))
        def access(name,mode,*,dir_fd,**kw):
            return number(dir_fd)!=use('denied',0)
        def vf(fd):
            return box(f_flag=0,f_bavail=10 if snap[0]==1 else 9,f_frsize=4096,f_files=100,f_favail=use('inodes',7))
        def identity(io,num):
            i=int(num.split(':')[1])
            parent={1:1,2:use('evo',2),3:use('extra',3),4:1}[i]
            return ('/fixture/'+str(i),parent,parent,parent,parent)
        def sectors(name):
            return '0 0 0 0 0 0 %d 0 0 0 0'%(5 if snap[0]==1 else 5+use('delta',1))
        calls=[]
        class Get:
            def __call__(self,mode,source,uid,q):
                calls.append((mode,uid))
                q._obj.valid=use('valid',15)
                q._obj.fields[:]=(40,32,1024,20,9,use('used',5),0,0)
                return use('qrc',0)
        ns['sys']=box(platform='linux')
        ns['os']=box(uname=lambda:box(nodename=use('host','newslab-server-241')),getuid=lambda:29,geteuid=lambda:29,
            O_PATH=1,O_DIRECTORY=2,O_NOFOLLOW=4,O_CLOEXEC=8,W_OK=2,X_OK=1,ST_RDONLY=1,
            open=lambda n,flags,dir_fd=None:n if dir_fd is None else dir_fd.rstrip('/')+'/'+n,close=lambda fd:None,
            major=lambda i:8,minor=lambda i:i,fstat=fstat,access=access,fstatvfs=vf,fsencode=lambda p:p.encode(),
            stat=lambda p,**kw:box(st_mode=stat.S_IFBLK,st_rdev=int(p[-1])))
        ns['pwd']=box(getpwuid=lambda i:box(pw_name=use('user','thsxw')))
        ns['ctypes']=box(CDLL=lambda _:box(quotactl=Get()),c_int=ctypes.c_int,c_char_p=ctypes.c_char_p,POINTER=ctypes.POINTER,byref=ctypes.byref)
        ns['Linux'].text=staticmethod(sectors)
        ns.update(_identity=identity,open=opened,time=box(time_ns=lambda:next(times),monotonic_ns=lambda:snap[0]*10**9,sleep=lambda s:None),__name__='__main__')
        f=io.StringIO()
        rc=0
        with contextlib.redirect_stdout(f):
            try:exec(main,ns)
            except SystemExit as exc:rc=exc.code
        return rc,json.loads(f.getvalue()),calls
    rc,v,calls=trial()
    eq('complete entry', (rc,v.get('kind')),(0,'P06_CAPACITY_29N_ONLY'))
    eq('only UID GET on fake block nodes',set(calls),{(0x80000700,29)})
    eq('direct home and extra, aliases and sibling removed',(v['distinct'],len(v['extra']),v['positive_extra'],v['unresolved']),(True,1,1,0))
    unit=dict(status='UID_QUERY',byte_ceiling=31744,inode_ceiling=4)
    row=dict(available_bytes=[40960,36864],available_inodes=[7,7],wx=True,quota_options=['usrquota'],uid_quota=[unit,unit],upper_bytes=31744,upper_inodes=4,written_sectors=1,bytes_per_hour_ceil=1843200,rate_ok=True)
    eq('whole public payload',v,dict(kind='P06_CAPACITY_29N_ONLY',wall_ns=[100,1000000100],interval_ns=1000000000,
        distinct=True,home=row,evo=row,extra=[row],unresolved=0,positive_extra=1,
        commitment_clearance=False,quota_clearance=False,authorization=False))
    for key,val in [('host','other'),('user','other'),('evo',1),('denied',2),('control',2),('inode',3),('delta',-1)]:
        eq('entry reject '+key,trial(**{key:val})[:2],(5,dict(kind='HOLD',reason='unverified_capacity')))
    for key,val in [('qrc',-1),('valid',7)]:
        r=trial(**{key:val})[1]['home']
        eq('unknown '+key,(r['uid_quota'][0],r['upper_bytes'],r['upper_inodes']),(dict(status='UNVERIFIED',byte_ceiling=None,inode_ceiling=None),36864,7))
    for key,val in [('used',9),('inodes',0),('denied',3),('extra',2)]:
        r=trial(**{key:val})[1]
        eq('extra not usable '+key,(r['positive_extra'],r['unresolved']),(0,int(key=='denied')))
    eq('write over line',trial(delta=5426)[1]['home']['rate_ok'],False)
    eq('write under line',trial(delta=5425)[1]['home']['rate_ok'],True)
    eq('no exposed identity',any(k in json.dumps(v) for k in ('/','thsxw','fixture','8:3','controller','wwid')),False)
    raw('C7616')
    me()
    log('RESULT: PASS')
print('PC capacity fixtures only')
