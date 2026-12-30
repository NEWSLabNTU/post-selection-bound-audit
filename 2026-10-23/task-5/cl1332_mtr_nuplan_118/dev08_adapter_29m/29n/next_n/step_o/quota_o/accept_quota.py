"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C8600": [
  "cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md",
  "2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8"
 ],
 "C8601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt",
  "1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2"
 ],
 "C8606": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py",
  "e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7"
 ],
 "C8607": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/scope_q.py",
  "be0386b044962386a34bc46ebc84801d4c594f28372006a094c2e0e3e85259d5"
 ],
 "C8608": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/records/scope_q.txt",
  "9be923f5cd5c582d7522f8cb808720a78cc52e1a59222bddab6d6c7c24e937f3"
 ],
 "C6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "C6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "C6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "C6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "C6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "C6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "C6438": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/HANDOFF_P12_O.md",
  "aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679"
 ],
 "C6440": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/records/accept_capacity_o.txt",
  "cfc6a1d375505d78e5496b93e1c8a5962e9be7aa15ce07140ae4f6323b024d6a"
 ],
 "C8400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "C8401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/accept_quota.txt').open('x',encoding='utf-8') as out:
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
    for k,n,h in (('C8610','PLAN_QUOTA_O.md',sys.argv[2]),('C8611','CLAIMS_PLAN_QUOTA_O.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8610','C8611')
    pair('C8600','C8601')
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
        Q=mod('C8606')
        R=mod('C6443')
        J=mod('C6294')
        MB=1<<20
        GB=1<<30
        uid=1000090
        home=(uid,'/home/thsxw',55,40)
        placement=sha(b'placement')
        outputs=sha(b'approved directories and inherited charging domains')
        sample=dict(version=1,state='sample_only',start_ns=100,end_ns=122,host_bytes=111*GB,
            hard_headroom_bytes=100*GB,usable_bytes=95*GB,visible_levels=dict(memory=1,cpu=1,pids=1),
            affinity_count=2,quota_microcores=2000000,pid_headroom=7,
            soft_limits=dict(AS=-1,CPU=-1,NPROC=500,NOFILE=1024))
        d=dict(sample=sample,affinity=[5,6],placement=placement,host='newslab-server-241',uid=uid,
               home=dict(root=home[1],device=55,inode=40,free_bytes=16*MB,free_inodes=37),
               effective_quota=None,commitments=None)
        # Model only the two calls to volume. No original sampler invocation.
        refs=(sha(b'first'),sha(b'last'))
        def fd_case(change='ok'):
            events=[]
            def start(p,mode):
                events.append(('open',p,mode))
                return 27
            st=NS(st_mode=0o40700,st_uid=uid,st_dev=55,st_ino=40)
            def stat(p,follow_symlinks):
                if p!=home[1] or follow_symlinks:raise AssertionError('path')
                return st
            def fs(fd):
                events.append(('stat',fd))
                return NS(f_flag=int(change=='readonly'),f_frsize=4096,f_bavail=4096,f_favail=37,
                          f_blocks=9000,f_files=500)
            io=NS(open=start,close=lambda fd:events.append(('close',fd)),
                O_RDONLY=1,O_CLOEXEC=2,O_DIRECTORY=4,O_NOFOLLOW=8,
                geteuid=lambda:uid+int(change=='principal'),getuid=lambda:uid,stat=stat,
                path=NS(samestat=lambda a,b:a is b and change!='swapped'),ST_RDONLY=1,
                fstat=lambda fd:st,fstatvfs=fs)
            def read_bound(fd,phase):
                events.append(('evidence',fd,phase))
                return 'malformed' if change=='ref' else refs[phase]
            def mock_collect(read,affinity,limits,clock,who,volume):
                for i in range(1 if change=='missing' else 2):
                    if volume()!=(55,40,4096,4096,37,9000,500):raise AssertionError('wrong callback')
                return d
            try:
                a,r=Q.same_fd(mock_collect,None,None,None,None,lambda:(uid,),
                    None if change=='unavailable' else read_bound,io=io)
            finally:
                if events and events[-1]!=('close',27):raise AssertionError('descriptor retained')
            return a is d,r,events
        yes('A.fd',fd_case(),(True,refs,[('open',home[1],15),('stat',27),('evidence',27,0),
                                       ('stat',27),('evidence',27,1),('close',27)]))
        yes('A.no-provider',fd_case('unavailable')[1],(None,None))
        for key,why in [('principal','principal'),('swapped','identity'),('readonly','readonly'),
                        ('ref','reference'),('missing','phase')]:
            no('A.'+key,why,lambda:fd_case(key))
        caps=['user','group','project','policy']
        v={'user':[14*MB,25],'group':[12*MB,'verified-no-tighter'],
           'project':['verified-no-tighter',23],'policy':[13*MB,31]}
        parts=dict(host=d['host'],home=list(home),placement=placement,outputs=outputs,
                   sampled_ns=122,expires_ns=152,evidence=sha(b'trusted'),coverage=caps,
                   basis='before-pending',mode='components',values=v,refs=list(refs))
        direct=dict(parts,refs=None,mode='assured',values=[12*MB,23])
        expected=dict(home=home,placement=placement,sampled_ns=122,evidence=parts['evidence'],
                      coverage='all-applicable',bytes=('remaining',12*MB),inodes=('remaining',23))
        def part(z=parts):return Q.quota(d,z,outputs,132,refs=refs)
        def floor(z=direct):return Q.quota(d,z,outputs,132)
        yes('B.by-class',part(),expected)
        yes('B.assured',floor(),expected)
        yes('B.clip',floor(dict(direct,values=[50*MB,90])),
            dict(expected,bytes=('remaining',16*MB),inodes=('remaining',37)))
        yes('B.zero',floor(dict(direct,values=[0,0])),dict(expected,bytes=('remaining',0),inodes=('remaining',0)))
        no('B.missing','missing',lambda:floor(None))
        no('B.unbound','external',lambda:floor(parts))
        no('B.no-provider','endpoints',lambda:Q.quota(d,parts,outputs,132,refs=(None,None)))
        for k in caps:
            x=deepcopy(parts)
            x['values'][k][0]=None
            no('B.unknown.'+k,'unverified '+k,lambda:part(x))
        for k,bad,reason in [('host','other','scope'),('placement',sha(b'other'),'scope'),
                ('outputs',sha(b'different'),'scope'),('sampled_ns',121,'generation'),
                ('expires_ns',132,'generation'),('basis','net','coverage'),('coverage',caps[:-1],'coverage'),
                ('refs',list(reversed(refs)),'endpoints'),('evidence','0'*64,'coverage')]:
            no('B.'+k,reason,lambda:part(dict(parts,**{k:bad})))
        no('B.bad-root','scope',lambda:part(dict(parts,home=[uid,'/wrong',55,40])))
        no('B.missing-cap','components',lambda:part(dict(parts,values={k:v[k] for k in caps[:-1]})))
        no('B.boolean','floor',lambda:floor(dict(direct,values=[True,17])))
        no('B.unknown-inodes','floor',lambda:floor(dict(direct,values=[100,None])))
        row=dict(installation=[13*MB,13*MB,66,66],worker=[0,0,0,0],
                 supervision=[MB,0,4,0],retention=[MB,0,2,0],temporary=[MB,0,2,0])
        dense=dict(row,worker=[3*MB,0,3,0])
        nd=Q.charge('NDPNet',row)
        dt=Q.charge('DenseTNT',dense)
        yes('C.ndp',nd,(3*MB,8))
        yes('C.dense',dt,(6*MB,11))
        yes('C.installation',Q.charge('NDPNet',dict(row,installation=[13*MB,12*MB,66,65])),(4*MB,9))
        tiny={k:[0,0,0,0] for k in row}
        tiny['supervision']=[1,0,1,0]
        yes('C.dense-floor',Q.charge('DenseTNT',tiny),(MB,8))
        for k,bad,why in [('supervision',[0,0,4,0],'supervision'),('worker',[1,0,0,0],'ndp worker'),
                          ('retention',[MB,0,2,3],'accounting'),('temporary',[MB,0,None,0],'quantity')]:
            no('C.'+k,why,lambda:Q.charge('NDPNet',dict(row,**{k:bad})))
        no('C.omit','parts',lambda:Q.charge('DenseTNT',{k:v for k,v in row.items() if k!='temporary'}))
        pending=(sha(b'older'),2*GB,GB,3*MB,4)
        raw=(json.dumps(d,separators=(',',':'))+'\n').encode()
        c=dict(raw_sha256=sha(raw),placement=placement,home=home,same_scope=True,
               scope_evidence=sha(b'only'),sampled_ns=122,expires_ns=162,quota=None,
               spare_cpu_ids=(5,6),available=91*GB,spare_microcores=2000000,spare_tasks=7,
               commitment_evidence=sha(b'pending'),commitments=(pending,))
        def project(proof=direct):
            x=Q.attach(d,c,proof,outputs,132)
            return R.project(J,d,x,132)[1]
        env=project()
        yes('D.net',(env.scratch,env.inodes,env.expires_ns,c['quota']),(9*MB,19,152,None))
        yes('D.same',R.project(J,d,Q.attach(d,c,parts,outputs,132,refs=refs),132)[1],env)
        no('D.replace','existing quota',lambda:Q.attach(d,dict(c,quota=expected),direct,outputs,132))
        no('D.expired','expired control',lambda:Q.attach(d,dict(c,expires_ns=132),direct,outputs,132))
        def need(cell,pair):
            return J.Need(cell,16*GB,GB,GB,GB,13*GB,86400,scratch=pair[0],inodes=pair[1])
        def blocked(values):
            pair=(need('NDPNet',nd),need('DenseTNT',dt))
            a=J.assessment(sample,project(dict(direct,values=values)),pair,132)
            return [t[1] for t in a['options']]
        yes('D.both',blocked([12*MB,23]),[(),(),()])
        yes('D.byte-minus',blocked([12*MB-1,23]),[('scratch',),(),()])
        yes('D.node-minus',blocked([12*MB,22]),[('inodes',),(),()])
        eq('counts',counts,dict(A=7,B=24,C=9,D=7))
        eq('total',sum(counts.values()),47)
    try:cases()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finish()
print('PC-only synthetic. Original output under records.')
