"""Only the new metadata adapter, unbound template and purely in-memory external seam.
Do not call C4513, open a provider on disk, invoke real authorization or load a cell.
"""
import ast,hashlib,sys
from types import ModuleType,SimpleNamespace
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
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
 ],
 "137": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/records/wf_c4513.tsv",
  "2a5ce67003f9ac21505358ba1e4ad9094875a29be5316adfa79010d6b2bd84d2"
 ],
 "149": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29j/wf_worker_j.py",
  "77c5be73588c74d011476bbbf68b190df9f1d84cdd18a89f0bee43fc97ea93a7"
 ],
 "150": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29j/review_j.py",
  "7b3ffbb83f04f4f5bdf8b536bcaf385b356b1aff0c5941ed1879b842d7b9c9f3"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(k,w,g):
    print(k,'expected',w,'observed',g,'MATCH' if g==w else 'HOLD',file=o,flush=True)
    if g!=w:raise SystemExit(2)
def no(k,code,f):
    cause='unexpected-acceptance'
    try:f()
    except ValueError as e:cause=str(e)
    ck(k,code,cause)
def mod(name,raw,path):
    m=ModuleType(name)
    m.__file__=str(path)
    exec(compile(raw,str(path),'exec'),m.__dict__)
    return m

class Artificial:
    def __init__(self,b):self.b=b
    def resolve(self,strict=True):return self
    def is_file(self):return True
    def read_bytes(self):return self.b


def run():
    blobs={}
    for n,(p,h) in FILES.items():
        b=(T/p).read_bytes()
        ck('ordinary program or manifest '+n,h,sha(b))
        blobs[int(n)]=b
    original=mod('owner_next_r2',blobs[122],T/FILES['122'][0])
    sys.modules['owner_next_r2']=original
    review=mod('review_j',blobs[150],D/'review_j.py')
    temp=blobs[149]
    runtime=blobs[137]
    # These literals are syntactic examples. No valid host ID, release, pins or current authority.
    public=b"""events=[]
def take_verified():
    events.append('take')
    return provided
def retain_in_memory(value):
    events.append(('retain',value))
    return reply
"""
    root='/synthetic/root'
    interp='/synthetic/python'
    pin=sha(public)
    args=[temp,runtime,root,interp,pin]
    v=review.material(*args)
    command=(interp,'-I','-B',root+'/cl1328_wf_origin/p12_29h/fit_h/29i/29j/wf_worker_j.py',
             '--p12-meter-worker','Wayformer')
    ck('argv',command,v.argv)
    ck('original plus two',33,len(v.sources))
    ck('unique source count',33,len(set(k for k,h in v.sources)))
    ck('bound source and child',((command[3],sha(v.worker_bytes)),(root+'/'+review.PROVIDER,pin)),v.sources[-2:])
    ck('source one substitution',temp,v.worker_bytes.replace(repr(pin).encode(),b'None'))
    ck('only consumer arguments',('Wayformer',command[3]),review.match(v,v.sources,interp))
    ck('no files',(),review.RESULT_FILES)
    ck('administrative keys',('terminal','worker_exit','stages','sample_misses','unmeasured','failed_stages'),review.ADMIN)
    ck('stage keys',('seconds','tree_peak_rss_bytes','misses','status'),review.STAGE)
    def bad(index,item):
        trial=args.copy()
        trial[index]=item
        return review.material(*trial)
    for i,x in enumerate([temp+b' ',runtime+b' ','relative','/abc/../python','bad']):
        no('only item '+str(i)+' changed','WF_J_REVIEW',lambda:bad(i,x))
    no('changed provider in installed manifest','WF_J_REVIEW',
       lambda:review.match(v,v.sources[:-1]+((v.sources[-1][0],sha(public+b' ')),),interp))
    no('changed interpreter','WF_J_REVIEW',lambda:review.match(v,v.sources,interp+'x'))
    # Compare interface shape, no actual common controller call.
    sup=ast.parse(blobs[126])
    inv=[q for q in ast.walk(sup) if isinstance(q,ast.Call) and ast.unparse(q.func)=='subprocess.run']
    ck('shared child list',["[sys.executable, '-I', '-B', str(script), FLAG, cell]"],
       [ast.unparse(q.args[0]) for q in inv])
    ck('no new launcher',[],[ast.unparse(q.func) for raw in (temp,blobs[150]) for q in ast.walk(ast.parse(raw))
       if isinstance(q,ast.Call) and isinstance(q.func,ast.Attribute) and q.func.attr in
       ('supervise','after_wait','run','Popen','wayformer','read_cell','four','fit')])
    path=D/'wf_worker_j.py'
    sys.argv=[str(path),'--p12-meter-worker','Wayformer']
    closed=mod('unbound',temp,path)
    no('unbound template','WF_J_BIND',closed.main)
    app=mod('artificial',v.worker_bytes,path)
    no('one changed public source byte','WF_J_BIND',lambda:app.source(Artificial(public+b' '),pin))
    # Instead of the actual provider path, use a new immutable, process-local byte string.
    # The original check for SHA and the real from_authority packer still apply.
    original_source=app.source
    original_module=app.module
    calls=[]
    sentinel=object()
    current=dict(scope='fixture',pid=-1,executable='absent',lock='!',manifest='!',build='!')
    cleared={k:{key:'example-'+key for key in row} for k,row in original.FIELDS.items()}
    expected=dict(current,complete_no_label={k:tuple(row.values()) for k,row in cleared.items()})
    def fake_source(p,h):
        if p==app.ADAPTER:return original_source(Artificial(blobs[129]),h)
        if p==D/'wf_authority_j.py':return original_source(Artificial(public),h)
        raise AssertionError('not a declared code input')
    def fake_module(name,p,b):
        if p==app.ADAPTER:
            return SimpleNamespace(BASE=(p.parent/'owner_next_r2.py',FILES['122'][1]),worker=adapter)
        site=original_module(name,p,b)
        calls.append(site)
        site.provided=(current,cleared)
        site.reply=True
        return site
    def adapter(take,retain):
        ck('provider deferred',0,len(calls))
        no('no result before supply','WF_J_BIND',lambda:retain(sentinel))
        got=take()
        ck('external facts unchanged',True,expected==got)
        no('no second authority call','WF_J_BIND',take)
        ck('single owner memory acknowledgement',True,retain(sentinel))
        no('no second delivery','WF_J_BIND',lambda:retain(sentinel))
        ck('original object',True,len(calls)==1 and calls[0].events==['take',('retain',sentinel)])
        return 13
    app.source=fake_source
    app.module=fake_module
    ck('new child returns original adapter status',13,app.main())
    # One malformed input on a separate isolated, purely in-memory fixture. No second consume.
    malformed=app.External()
    app.module=lambda *unused:SimpleNamespace(take_verified=lambda:((current,cleared),),retain_in_memory=lambda x:True)
    no('wrong tuple shape','WF_J_BIND',malformed.take)
    no('malformed cannot retain','WF_J_BIND',lambda:malformed.retain(sentinel))
    declined=app.External()
    app.module=lambda *unused:SimpleNamespace(take_verified=lambda:(current,cleared),retain_in_memory=lambda x:1)
    declined.take()
    ck('numeric one not an acknowledgement',False,declined.retain(sentinel))
    no('decline remains consumed','WF_J_BIND',lambda:declined.retain(sentinel))
    sys.argv[-1]='Wrong'
    no('wrong cell','WF_J_BIND',app.main)
    ck('no extra supplier imports',1,len(calls))
    print('Only fictitious interface tokens. No provider file, supervisor, active operation or cell.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/accept_j.txt').open('x',encoding='utf8',newline='\n') as o:run()
