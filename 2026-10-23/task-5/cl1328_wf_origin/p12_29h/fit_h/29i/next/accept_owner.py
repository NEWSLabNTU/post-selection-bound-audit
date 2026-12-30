"""Only the new WF owner wiring. Local fake roles, synthetic report and child exits.
No call reaches the reader, generation, fitting, sampling or legacy launch path."""
import ast,copy,hashlib,importlib,os,subprocess,sys
from pathlib import Path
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
def prepared():
    deps=read(109)
    old=read(121)
    src=read(122)
    ck('sole source delta',True,old.replace('resolve().parents[4]','resolve().parent.parents[4]')==src)
    sys.path.insert(0,str(D))
    import owner_next_r2 as z
    ck('root',True,z.ROOT==T and Path(z.__file__).resolve()==D/'owner_next_r2.py')
    rows=[r.split('\t') for r in deps.splitlines()[1:] if r.split('\t')[0] in ('common','wf_pinned_common','wf_owner')]
    ck('declared WF dependency count',25,len(rows))
    expected={p:h for role,i,p,h in rows}
    expected.update(dict(PINS[str(j)] for j in (59,103,104)))
    ck('all declared and three keeper dependencies',True,expected==z.PROGRAMS and len(expected)==28)
    nodes=ast.parse(src)
    ck('single measured invocation',1,sum(isinstance(a,ast.Call) and isinstance(a.func,ast.Attribute) and a.func.attr=='wayformer' for a in ast.walk(nodes)))
    ck('no old four, fit or worker issue',[],[a.func.attr for a in ast.walk(nodes)
       if isinstance(a,ast.Call) and isinstance(a.func,ast.Attribute) and a.func.attr in ('four','fit','Popen','read_cell')])
    ck('all software hashes',28,len(z.software()))
    os.environ.update({key:'1' for key in z.THREADS})
    os.environ['CUDA_VISIBLE_DEVICES']=''
    return z

def virtual_worker(z):
    m,c,keeper=z.load()
    ck('actual measured module',True,Path(m.__file__).resolve()==T/PINS['108'][0])
    ck('actual origins',True,keeper.__module__==z.PREFIX+'entry_i' and c.wf is m.w.wf_modules()[0])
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
    # Never simulate the host using a live OS identity. Substitute only the OS context boundary.
    z._context=lambda:None
    markers=[]
    def claim():
        markers.append('claim')
        return z.from_authority(data,roles)
    def virtual_read(self):
        if not self._keeper.take_scope(*args):raise AssertionError('keeper')
        markers.append('read-boundary')
        self._anchors=()
        return {'cell':'Wayformer','axis':()}
    c.Origin.read_cell=virtual_read
    def fake_job(take,fit,report):
        if fit is not m.fitted:raise AssertionError('wrong fit')
        markers.append('meter')
        raw,view,side=take()
        if type(view) is not c.Origin or raw['axis']!=() or side is not None:raise AssertionError('bad boundary')
        markers.append('synthetic-return')
        return 'done'
    m._job=fake_job
    # Real wayformer, exact Origin class, single module. No original _job or read_cell body.
    job=z.Worker(claim)
    ck('one measured invocation','done',job.run({}))
    refused('closed worker','WF_FRESH',lambda:job.run({}))
    ck('no preclaim or second path',['meter','claim','read-boundary','synthetic-return'],markers)
    print('RESULT: PASS',file=o,flush=True)

def supervisor(z):
    for j,code in enumerate((0,9)):
        line='positive' if j==0 else 'nonzero'
        out=R/(line+'.txt')
        err=R/(line+'.err')
        with out.open('xb') as a,err.open('xb') as b:
            child=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(Path(__file__).resolve()),line],
                                   stdin=subprocess.DEVNULL,stdout=a,stderr=b)
            def report(pid):
                ck(line+' child identity',True,pid==child.pid)
                return dict(terminal='pending-external-exit',completed=['AB','none','A','B'],
                            failure_class=None,failed_stages=[],unmeasured=[],resource_error=None,sample_misses=0,
                            stages={k:dict(status='ok',samples=2,misses=0,seconds=1.,tree_peak_rss_bytes=9)
                                    for k in z.SECTIONS})
            parent=z.Supervisor(child,report)
            result=parent.finish()
            ck(line+' actual wait',(code,code,code),(child.returncode,parent.returncode,result['worker_exit']))
            ck(line+' external exit','ok' if not j else 'incomplete',result['terminal'])
            refused(line+' no second receive','WF_WAIT_USED',parent.finish)
        ck(line+' empty stderr',0,len(err.read_bytes()))
        ck(line+' original child last line','RESULT: PASS' if not j else 'synthetic exit 9',out.read_text(encoding='utf8').splitlines()[-1])
    ck('measured stages',19,len(z.SECTIONS))
    print('Scope: synthetic receipts only. Real local child exits, no study process, no site.',file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    if len(sys.argv)==1:
        with (R/'owner.txt').open('x',encoding='utf8',newline='\n') as o:supervisor(prepared())
    elif sys.argv[1:] == ['positive']:
        o=sys.stdout
        virtual_worker(prepared())
    elif sys.argv[1:] == ['nonzero']:
        print('synthetic exit 9')
        raise SystemExit(9)
    else:raise SystemExit(3)
