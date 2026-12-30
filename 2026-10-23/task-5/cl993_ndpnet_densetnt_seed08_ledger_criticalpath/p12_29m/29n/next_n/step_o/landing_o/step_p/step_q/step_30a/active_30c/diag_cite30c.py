"""Administrative diagnosis only. No submitted code path or change to original bytes."""
import hashlib,sys,contextlib,io,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def match(p,h):
    if p.resolve()!=p or sha(p.read_bytes())!=h:raise ValueError
def missing(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
def inspect():
    match(Path(__file__),sys.argv[1])
    match(D/'instance_obs30c.py','f10a0b470374594e42e3e23b84504c3f0b2593d7446b9481602f77f98d8b339d')
    match(D/'observe30c.py','0355dbcb8dfd11484ab2d4d6f98bc3e74a2161fe845cae34bff521a90188bac0')
    match(D/'page_obs30c.py','6814a749ef968ea53d45a91d283023c20b92975e46993bfbed52f195a5d5b5b3')
    match(T/'cl_mainline_coord_resume_20261226/takeover/DT_OBSERVE_30C.md','da199c90b53e928959349a0b2b4c846714d310ca4fef1f4aca96b0376b0da5e8')
    match(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_OBSERVE_30C.txt','1106233ec84dd2e332aae667c3fd3edd7d920b8e938c68e071e6ca627d473486')
    sys.path.insert(0,str(D))
    import instance_obs30c as z
    u=z.p.s.owner()
    result={}
    with z.held_tree(u) as (root,_),z.p.held(root/'records',u):
        rec=root/'records'
        doc=z.x.read(rec,u,'access.md').decode('utf8')
        with z.x.inherited(rec/'CLAIMS_access.txt',u,False):
            claim=(rec/'CLAIMS_access.txt').read_text('utf-8-sig')
        raw=z.x.read(rec,u,'gate.out').decode('utf-8','replace')
        body,fixed=doc.split(chr(96)*3+'claims\n',1)
        defined=set(re.findall(r'^(C\d+) \| ',fixed,re.M))
        refs=set(re.findall(r'\[(C\d+)\]',body))
        unknown=refs-defined
        result['declared']=len(defined)
        result['undeclared_cites']=sorted(unknown)
        result['undeclared_lines']=[i for i,v in enumerate(body.splitlines(),1) if any('['+k+']' in v for k in unknown)]
        result['all_fixed_software']=all('Fixed software' in v for v in body.splitlines() if any('['+k+']' in v for k in unknown))
        result['diagnostic_ids']=[sorted(set(re.findall(r'\bC\d+\b',line))) for line in (raw+'\n'+claim).splitlines() if 'REFUS' in line or re.search(r'\b(?:131|139|140|141|142|143|144|145|146)\b',line) and 'MATCH' not in line]
        result['review_cites_C7870'] = 'C7870' in (raw+'\n'+claim)
        result['reason_tokens']=sorted({v for v in re.findall('[A-Za-z][A-Za-z_-]+',raw+'\n'+claim) if v.lower() in ('refuse','unknown','citation','missing','uncited','evidence','unmatched','not','absent','undefined','declaration','declared','reference','orphan','unresolved','unbound','cited','undocumented','undefined-citation','undefined-ref','unregistered','claimed','claim','unlisted','mismatch','line','lines')})
    return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=inspect()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)
