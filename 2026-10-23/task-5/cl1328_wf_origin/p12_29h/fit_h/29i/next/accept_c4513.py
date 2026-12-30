"""C4513 new Wayformer-only adapter. No real source, read, fit, target or result.
Fake state is injected only in this test. The child uses the exact shared worker.
"""
import ast,copy,hashlib,os,sys
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'
PINS={
 "59": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py",
  "fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0"
 ],
 "103": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py",
  "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"
 ],
 "104": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py",
  "327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"
 ],
 "108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "109": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "121": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next.py",
  "b1f0a3abd7ee76904cbe29529338c69af5ace6506c64480d551c909f3034880b"
 ],
 "122": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "126": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "129": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_c4513.py",
  "5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5"
 ]
}
def ck(k,w,g):
    ok=w==g
    print(k,'expected',w,'observed',g,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def refused(k,w,f):
    why='unexpected acceptance'
    try:f()
    except (PermissionError, ValueError) as error:why=str(error)
    ck(k,w,why)
def read(i):
    f,h=PINS[str(i)]
    b=(T/f).read_bytes()
    ck('ordinary '+str(i),h,hashlib.sha256(b).hexdigest())
    return b.decode('utf8')

def fake(bound):
    z,c,keeper,s=bound
    data=dict(scope='toy',pid=37,executable='toy-py',lock='L',manifest='M',build='B')
    codes=dict(history='H',storage='S',ledger='Q',adapter='A')
    pins=dict(stage='ST',excluded='EX',F='CF',cache='C')
    c.SCOPE='toy'
    c.w.CODE_LOCK='L'
    c.R=dict(manifest_pin='M',build='B',code=codes,pins=pins)
    c.process=lambda:(37,'toy-py')
    def no_files(*a,**k):raise AssertionError('unexpected data access')
    c._bytes=c.verify_code=no_files
    roles=dict(stage=dict(stage='ST',build='B'),excluded=dict(excluded='EX',build='B'),
               configuration=dict(F='CF',manifest='M'))
    for n in ('history-index','history'):roles[n]=dict(cache='C',history='H',storage='S')
    for n in ('ledger-header','ledger-index','trajectory'):
        roles[n]=dict(F='CF',cache='C',ledger='Q',storage='S',adapter='A')
    args=('toy',37,'toy-py','L','M','B',c.ROLES)
    z._context=lambda:None
    return data,roles,args


def synthetic_driver():
    sys.path.insert(0,str(D))
    import owner_c4513 as operator
    bound=operator.bindings()
    z,c,keeper,s=bound
    m=s.meter
    data,roles,args=fake(bound)
    markers=[]
    token=object()
    choice=os.environ['SYNTHETIC_WF_C4513']
    def claim():
        markers.append('claim')
        return z.from_authority(data,roles)

    def simulated_take(self):
        if not self._keeper.take_scope(*args):raise AssertionError('keeper')
        markers.append('read-boundary')
        self._anchors=()
        return {'cell':'Wayformer','axis':()}

    def simulated_job(take,fit,report):
        if fit is not m.fitted:raise AssertionError('fit')
        markers.append('meter')
        raw,view,side=take()
        if type(view) is not c.Origin or raw['axis']!=() or side is not None:
            raise AssertionError('scope')
        if markers!=['meter','claim','read-boundary']:raise AssertionError('sequence')
        report.update(terminal='pending-external-exit',completed=['AB','none','A','B'],
                      failure_class=None,failed_stages=[],unmeasured=[],resource_error=None,sample_misses=0,
                      stages={k:dict(status='ok',samples=2,misses=0,seconds=1.,tree_peak_rss_bytes=9)
                              for k in z.SECTIONS})
        out={key:(token,SimpleNamespace(fixed=token,profiled=token)) for key in z.COUNT}
        if choice=='omit_profiled':del out['B'][1].profiled
        markers.append('returned')
        return out

    def retain(result):
        markers.append('retained')
        if any(v[0] is not token for v in result.values()):raise AssertionError('identity')
        return choice!='decline'
    c.Origin.read_cell=simulated_take
    m._job=simulated_job
    operator.bindings=lambda:bound
    rc=operator.worker(claim,retain)
    expected=['meter','claim','read-boundary','returned']
    if choice!='omit_profiled':expected.append('retained')
    if markers!=expected:return 23
    if not operator._used:return 24
    # No second worker call even in the test. The process is the unit of custody.
    return rc


def run():
    deps=read(109)
    old=read(121)
    src=read(122)
    ck('root delta only',True,old.replace('resolve().parents[4]','resolve().parent.parents[4]')==src)
    body=read(129)
    core=read(126).splitlines()
    tree=ast.parse(body)
    attrs=[v.func.attr for v in ast.walk(tree) if isinstance(v,ast.Call) and isinstance(v.func,ast.Attribute)]
    ck('no second supervisory or fitting path',[],[v for v in attrs if v in (
        'four','Supervisor','Worker','FirstCell','wayformer','fit','after_wait','supervise','Popen','read_cell')])
    ck('single run and direct retained result',1,body.count('result = run(c.Origin(self.keeper(consume)))'))
    ck('uses unmodified write guard',1,body.count('sys.addaudithook(z._audit)'))
    ck('no alternate guard or open',[],[v for v in attrs if v in ('fdopen','dup','dup2','open','_Guard')])
    ck('shared stream order',[84,100,104],[next(j for j,l in enumerate(core,1) if s in l)
       for s in ("admin = os.fdopen(fd, 'wb')","        owner(run)","with admin as stream:")])
    os.environ.update({k:'1' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')})
    os.environ['CUDA_VISIBLE_DEVICES']=''
    sys.path.insert(0,str(D))
    import owner_c4513 as operator
    bound=operator.bindings()
    z,c,keeper,s=bound
    ck('shared import',True,Path(s.__file__).resolve()==T/PINS['126'][0] and
       Path(s.meter.__file__).resolve()==T/PINS['108'][0] and z.ROOT==T and operator.ROOT==T)
    rows=[r.split('\t') for r in deps.splitlines()[1:] if r.split('\t')[0] in ('common','wf_pinned_common','wf_owner')]
    ck('declared WF dependency count',25,len(rows))
    expected={p:h for role,i,p,h in rows}
    expected.update(dict(PINS[str(j)] for j in (59,103,104)))
    ck('all declared and three keeper dependencies',True,expected==z.PROGRAMS and len(expected)==28)
    ck('sole set of administrative stages',19,len(s.LABELS))
    data,roles,args=fake(bound)
    def obtain(r):
        return keeper(lambda:z.from_authority(data,r)).take_scope(*args)
    ck('all independently given roles agree',True,obtain(roles))
    for key in roles:
        cut={n:v for n,v in roles.items() if n!=key}
        refused('missing '+key,'WF_MISSING_ROLE',lambda:obtain(cut))
        bad=copy.deepcopy(roles)
        bad[key][next(iter(bad[key]))]='other'
        refused('changed '+key,'WF_SCOPE_SOURCE',lambda:obtain(bad))
    refused('unexpected authority field','WF_NO_CURRENT',
            lambda:z.from_authority(dict(data,x=True),roles))
    refused('unproved unknown field','WF_SOURCE_EVIDENCE',
            lambda:z.from_authority(data,dict(roles,configuration=dict(roles['configuration'],x=3))))
    ck('read only event',None,z._audit('open',('dummy','r',os.O_RDONLY)))
    refused('write event','WF_WRITE',lambda:z._audit('open',('dummy','w',os.O_WRONLY)))
    for event in ('socket.connect','subprocess.Popen','os.rename'):
        refused('synthetic event '+event,'WF_NO_EGRESS',lambda:z._audit(event,()))

    for case,exitcode in [('accepted',0),('decline',1),('omit_profiled',1)]:
        os.environ['SYNTHETIC_WF_C4513']=case
        receipt=s.supervise('Wayformer',Path(__file__).resolve())
        ck(case+' real worker exit',exitcode,receipt['worker_exit'])
        ck(case+' receipt','incomplete' if exitcode else 'ok',receipt['terminal'])
        ck(case+' only admin fields',sorted('terminal worker_exit stages sample_misses unmeasured failed_stages'.split()),sorted(receipt))
        ck(case+' reached return boundary',list(s.LABELS),list(receipt['stages']))
        ck(case+' missing failed and misses',([],[],0),(receipt['unmeasured'],receipt['failed_stages'],receipt['sample_misses']))
        ck(case+' only projected fake stages',True,all(row==dict(seconds=1.,tree_peak_rss_bytes=9,misses=0,status='ok') for row in receipt['stages'].values()))
    print('Exact shared worker and supervisor. Artificial role/OS context, read and job boundary, no research input.',file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    if len(sys.argv)==1:
        with (R/'c4513.txt').open('x',encoding='utf8',newline='\n') as o:run()
    elif sys.argv[1:]==['--p12-meter-worker','Wayformer']:
        raise SystemExit(synthetic_driver())
    else:raise SystemExit(3)
