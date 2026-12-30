"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "C6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "C6139": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "C6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "C6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "C6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "C6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "C6309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/HANDOFF_29O.md",
  "e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C8406": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C8407": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_capacity_o.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in (('C8410','PLAN_CAPACITY_O.md',sys.argv[2]),('C8411','CLAIMS_PLAN_CAPACITY_O.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8410','C8411')
    pair('C8400','C8401')
    import ast,types,traceback
    from copy import deepcopy
    from types import SimpleNamespace as NS
    data={k:raw(k) for k in pins if k not in ('C8400','C8401') and not pins[k][0].split('/')[-1].startswith(('PLAN_','CLAIMS_PLAN_'))}
    def mod(k):
        m=types.ModuleType(k)
        exec(compile(data[k],k+'.py','exec',dont_inherit=True),m.__dict__)
        return m
    counts={}
    def yes(tag,value,want):
        eq(tag,value,want)
        key=tag.split('.')[0]
        counts[key]=counts.get(key,0)+1
    def no(tag,why,fn):
        try:fn()
        except ValueError as exc:observed=str(exc)
        else:observed='ACCEPT'
        yes(tag,observed,why)
    def finish():
        for k,b in data.items():eq('post '+k,sha((T/pins[k][0]).read_bytes()),pins[k][1])
        me()
        log('RESULT: PASS')
    def cases():
        import builtins,shlex
        b=mod('C6294')
        bridge=mod('C8407')
        req=data['C8406']
        src=req.decode('ascii')
        lines=src.splitlines()
        yes('A.original',req.splitlines(True)[:102]==data['C6139'].splitlines(True)[:102],True)
        yes('A.request',bridge.REQUEST,sha(req))
        positions=[(i,j) for i,row in enumerate(req.splitlines(),1) for j,c in enumerate(row,1) if c==39]
        argument=b'\n'.join(req.splitlines()[6:]).split(b' -IBS -c ',1)[1]
        boundaries=[i for i,c in enumerate(argument) if c==39]
        yes('A.byte form',(b'\r' in req,positions,src.endswith("'\n"),boundaries),
            (False,[(5,29),(5,30),(7,89),(167,49)],True,[0,len(argument)-1]))
        words=shlex.split('\n'.join(lines[6:]))
        yes('A.header',(len(words),words[0],words[2:4]),(5,'exec',['-IBS','-c']))
        guards={x.targets[0].id:ast.literal_eval(x.value.args[0]) for x in ast.parse(data['C3895']).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('DENY','RM')}
        yes('A.guards',{k:re.findall(v,src) for k,v in guards.items()},{'DENY':[],'RM':[]})
        code=compile(words[4],'synthetic-remote','exec',dont_inherit=True)
        G=1<<30
        M=1<<20
        uid=1000090
        root='/home/thsxw'
        ctr='/sys/fs/cgroup'
        mount='1 2 0:3 / /sys/fs/cgroup rw - cgroup2 cgroup rw'
        group='0::/fake'
        fs={'/proc/meminfo':'MemAvailable: '+str(80*G//1024)+' kB',
            '/proc/self/mountinfo':mount,'/proc/self/cgroup':group,
            ctr+'/cgroup.subtree_control':'memory cpu pids'}
        fs.update({ctr+'/fake/'+k:v for k,v in {'cpu.max':'200000 100000','pids.max':'10',
                'pids.current':'4','memory.max':str(81*G),'memory.high':str(79*G),'memory.current':str(3*G)}.items()})
        soft={'AS':-1,'CPU':-1,'NPROC':500,'NOFILE':1024}
        pool=[0,7,12]
        key=sha(json.dumps([(uid,3,3,(1,4)),group,[mount]],separators=(',',':')).encode())
        sample=dict(version=1,state='sample_only',start_ns=100,end_ns=103,host_bytes=80*G,
                    hard_headroom_bytes=78*G,usable_bytes=76*G,visible_levels=dict(memory=1,cpu=1,pids=1),
                    affinity_count=3,quota_microcores=2000000,pid_headroom=6,soft_limits=soft)
        want=dict(sample=sample,affinity=pool,placement=key,host='newslab-server-241',uid=uid,
                  home=dict(root=root,device=6,inode=77,free_bytes=4*M,free_inodes=22),
                  effective_quota=None,commitments=None)
        def wire(x):return (json.dumps(x,separators=(',',':'))+'\n').encode()
        def run(fault='ok'):
            import io
            loglines=[]
            counter=dict(opened=0,pool=0,place=0)
            def fd(path,mode):
                if path!=root or mode!=15:raise AssertionError('scope')
                counter['opened']+=1
                return counter['opened']
            def status(i):
                return NS(st_dev=8 if fault=='device' and i==2 else 6,st_ino=77,st_mode=0o40700,st_uid=uid)
            def disk(i):
                return NS(f_flag=int(fault=='readonly'),f_frsize=4096,f_bavail=(1280 if i==1 else 1024),
                          f_favail=(-1 if fault=='nodes' else 22 if i==1 else 28),f_blocks=1600,f_files=99)
            def cpu(p):
                counter['pool']+=1
                return {0,7} if fault=='affinity' and counter['pool']==2 else {12,7,0}
            def read(p,mode,**kw):
                if p=='/proc/self/cgroup':
                    counter['place']+=1
                    if fault=='placement' and counter['place']==4:return io.StringIO('0::/other')
                return io.StringIO(fs[p])
            os=NS(O_RDONLY=1,O_CLOEXEC=2,O_NOFOLLOW=4,O_DIRECTORY=8,ST_RDONLY=1,W_OK=2,X_OK=1,
                 open=fd,close=lambda f:None,fstat=status,fstatvfs=disk,stat=lambda p,**kw:status(counter['opened']),
                 path=NS(realpath=lambda p,**kw:p,samestat=lambda a,z:(a.st_dev,a.st_ino)==(z.st_dev,z.st_ino)),
                 getuid=lambda:uid,geteuid=lambda:uid+int(fault=='uid'),getgid=lambda:3,getegid=lambda:3,
                 getgroups=lambda:[4,1],uname=lambda:NS(nodename=want['host']),access=lambda *a,**kw:True,
                 sched_getaffinity=cpu)
            resource=NS(getrlimit=lambda k:(soft[k],soft[k]),**{'RLIMIT_'+k:k for k in soft})
            fake=dict(os=os,time=NS(time_ns=iter(range(100,110)).__next__),resource=resource)
            def local(name,*a,**kw):
                return fake[name] if name in fake else builtins.__import__(name,*a,**kw)
            env={'__name__':'__main__','__builtins__':dict(vars(builtins),__import__=local,open=read,print=loglines.append)}
            rc=0
            try:exec(code,env)
            except SystemExit as e:rc=e.code
            return rc,loglines,counter['opened']
        rc,output,nfd=run()
        yes('B.main',(rc,nfd,len(output)),(0,2,1))
        rawout=(output[0]+'\n').encode()
        yes('B.full',json.loads(rawout),want)
        for fault in ('uid','affinity','placement','device','nodes','readonly'):
            rc,rows,_=run(fault)
            yes('B.'+fault,(rc,[json.loads(row) for row in rows]),(1,[dict(state='unverified',error='ValueError')]))
        meta=dict(host='10.4.42.241',rc=0,n=27,request_sha256=sha(req),stdout_sha256=sha(rawout),stderr_sha256=sha(b''))
        d=bridge.receive(req,rawout,b'',meta,0,27)
        yes('C.full',d,want)
        for k,v in [('rc',1),('n',28),('request_sha256',sha(b'wrong')),('stdout_sha256',sha(b'other'))]:
            no('C.'+k,'transport',lambda:bridge.receive(req,rawout,b'',dict(meta,**{k:v}),0,27))
        no('C.wrapper','transport',lambda:bridge.receive(req,rawout,b'',meta,1,27))
        no('C.stderr','transport',lambda:bridge.receive(req,rawout,b'x',dict(meta,stderr_sha256=sha(b'x')),0,27))
        no('C.extra','frame',lambda:bridge.frame(rawout+b'\n'))
        no('C.duplicate cpu','affinity',lambda:bridge.frame(wire(dict(want,affinity=[0,7,7]))))
        no('C.quota','independence',lambda:bridge.frame(wire(dict(want,effective_quota=5))))
        home=(uid,root,6,77)
        quota=dict(home=home,sampled_ns=103,placement=key,evidence=sha(b'quota'),coverage='all-applicable',
                   bytes=('remaining',3*M),inodes=('remaining',20))
        row=(sha(b'older'),5*G,2*G,M,4)
        control=dict(raw_sha256=sha(rawout),placement=key,home=home,same_scope=True,scope_evidence=sha(b'scope'),
                    sampled_ns=103,expires_ns=400,quota=quota,spare_cpu_ids=(0,12),available=75*G,
                    spare_microcores=2500000,spare_tasks=9,commitment_evidence=sha(b'book'),commitments=(row,))
        def project(**kw):return bridge.project(b,d,{**control,**kw},110)
        s,e,aff=project()
        expected=b.Envelope(103,400,75*G,(row[:3],),8*G,2000000,6,2*M,16,True)
        yes('D.project',(s,e,aff),(sample,expected,(0,12)))
        unlimited=dict(quota,bytes=('verified-unlimited',None),inodes=('verified-unlimited',None))
        ue=project(quota=unlimited)[1]
        yes('D.certified no cap',(ue.scratch,ue.inodes),(3*M,18))
        for k,v,why in [('home',(uid,root,6,78),'scope'),('placement',sha(b'other'),'scope'),
                        ('same_scope',False,'scope'),('expires_ns',110,'generation'),
                        ('sampled_ns',99,'generation'),('spare_cpu_ids',(0,11),'cpu ids'),
                        ('commitment_evidence',None,'accounting'),('commitments',(row,row),'commitment')]:
            no('D.'+k,why,lambda:project(**{k:v}))
        for k,v,why in [('sampled_ns',102,'quota scope'),('coverage','partial','quota scope'),
                        ('bytes',('unknown',None),'quota bytes'),('inodes',('remaining',False),'quota inodes'),
                        ('bytes',('remaining',M-1),'reserved disk')]:
            no('D.quota.'+k+'.'+why,why,lambda:project(quota={**quota,k:v}))
        needs=tuple(b.Need(k,16*G,6*G,5*G,3*G,2*G,86400,scratch=M,inodes=8) for k in ('NDPNet','DenseTNT'))
        def limits(**kw):
            x,y,_=project(**kw)
            return [(k,v) for k,v,delta in b.assessment(x,y,needs,110)['options']]
        good=[(('NDPNet','DenseTNT'),()),(('NDPNet',),()),(('DenseTNT',),())]
        yes('E.joint',limits(),good)
        for k,v,why in [('commitments',((row[0],5*G+1,*row[2:]),),'rss'),('spare_cpu_ids',(0,),'microcores'),
                        ('spare_tasks',5,'tasks'),('quota',dict(quota,bytes=('remaining',3*M-1)),'scratch'),
                        ('quota',dict(quota,inodes=('remaining',19)),'inodes')]:
            yes('E.'+why,limits(**{k:v}),[(good[0][0],(why,)),*good[1:]])
        eq('counts',counts,dict(A=5,B=8,C=10,D=15,E=6))
        eq('total',sum(counts.values()),44)
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finish()
print('PC-only synthetic. Original output under records.')
