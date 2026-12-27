"""One-time private registration. No field data or other objects in the diff."""
from pathlib import Path
import os,sys,hashlib,datetime,subprocess,re,json,urllib.request,urllib.error,contextlib
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def check(v,msg):
    if not v:raise RuntimeError(msg)
p=D/'offline_v2.py'
b=p.read_bytes()
check(H(b)=='43c703c989446127d702721cf02c8f1022cc2392e2f15d25d46eb0ca21331626','offline')
ns={'__file__':str(p),'__name__':'source'}
exec(compile(b,str(p),'exec'),ns)
T,REPO,URL,BASE,TITLE=[ns[k] for k in ('T','REPO','REMOTE','BASE','TITLE')]
M=T/'cl_mainline_operations_20261222'
REF='refs/heads/main'
APPROVAL='48f23acb3351eca3333aba4f1466973eb5ecf44457913e84163077d11fea2377'
NAME='WF7B_V2_PRIVATE_REGISTRATION_20261222_r2'
def verify_approval():
    body=(M/(NAME+'.md')).read_bytes()
    proof=(M/('CLAIMS_'+NAME+'.txt')).read_bytes()
    check(H(body)==APPROVAL and H(proof)=='1f6c8a30080173dc5c5c2778d5b0222d8f91d9267b56a31cfe0967c88cbdec57','approval')
    check(APPROVAL.encode() in proof and proof.strip().endswith(b'RESULT: PASS'),'claims')
    paths=re.findall(r'^C(\d+) \| sha \| T5\\([^|]+) \| ([a-f0-9]{64})$',body.decode().split('```claims')[-1].replace('\r',''),re.M)
    check([int(k) for k,_,_ in paths]==list(range(1,21)),'approval list')
    for k,r,d in paths:
        f=T/r
        check(f.resolve(strict=True).is_relative_to(T) and H(f.read_bytes())==d,'source '+k)
    doc=json.loads((M/'OWNER_PUSH_WF7B_V2_20261222.json').read_bytes())['item']
    check(doc['type']=='userMessage' and doc['id']=='01a29c26-9d08-7130-8c83-5fcdd2fb2df9' and '批准 v2 及上述两件私有登记，保留 T 两带' in doc['content'][0]['text'],'owner')
    note('AUTH',APPROVAL,doc['id'],'20/20')
def git(*args,at=REPO):
    return subprocess.run(['git','-C',str(at),'-c','push.followTags=false','-c','push.recurseSubmodules=no',*args],env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='Never'),check=True,capture_output=True,timeout=130).stdout
def g(*args,at=REPO):return git(*args,at=at).decode().strip()
def clean():
    check(g('symbolic-ref','HEAD')==REF and g('rev-parse','--show-toplevel')==REPO.as_posix(),'repo')
    check(not g('status','--porcelain','--untracked-files=all'),'status')
    for opt in [[],['--push']]:check(g('remote','get-url',*opt,'--all','origin')==URL,'address')
    ident=g('var','GIT_AUTHOR_IDENT').rsplit(' ',2)[0]
    check(ident==g('var','GIT_COMMITTER_IDENT').rsplit(' ',2)[0]==g('show','-s','--format=%cn <%ce>',BASE)==g('show','-s','--format=%an <%ae>',BASE),'identity')
def remote(rev):
    line=g('ls-remote','--exit-code',URL,REF)
    check(line==rev+'\t'+REF,'remote ref')
    note('REMOTE',URL,REF,rev)
def privacy():
    try:
        with urllib.request.urlopen(URL+'/info/refs?service=git-upload-pack',timeout=20) as s:
            raise RuntimeError('unexpected anonymous access')
    except urllib.error.HTTPError as e:
        check(e.code==401 and e.headers.get('x-github-request-id'),'access')
        note('ANONYMOUS_HTTP',e.code,'GitHub request id present')
def tree(at,rev,files):
    run=lambda *a:g(*a,at=at)
    check(run('rev-parse','HEAD')==rev and run('show','-s','--format=%P',rev)==BASE,'parent')
    check(run('diff','--no-renames','--name-status',BASE,rev).splitlines()==sorted('A\t'+k for k in files),'diff')
    for k,b in files.items():
        check(run('ls-tree',rev,'--',k).startswith('100644 blob ') and git('show',rev+':'+k,at=at)==b,'committed bytes')
    ident=lambda c:git('show','-s','--format=%an <%ae> %cn <%ce>',c,at=at)
    check(ident(rev)==ident(BASE),'committed identities')
    note('VERIFIED_TREE',rev,BASE,run('show','-s','--format=%cI',rev),run('rev-parse',rev+'^{tree}'),'A only 2 x 100644, identities matched')
def run():
    verify_approval()
    data=ns['inventory']()
    ns['check'](data)
    files={TITLE+'/'+k:b for k,b in data.items()}
    check(H(data['SHA256SUMS'])=='da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65','manifest')
    clean()
    privacy()
    remote(BASE)
    verify_dir=D/'clone_v2_01'
    check(not verify_dir.exists(),'clone dir')
    (REPO/TITLE).mkdir()
    for k,b in files.items():
        with (REPO/k).open('xb') as o:check(o.write(b)==len(b),'write')
    git('add','--',*files)
    check(g('diff','--cached','--name-status','--no-renames').splitlines()==sorted('A\t'+k for k in files),'index diff')
    for k,b in files.items():
        check(g('ls-files','--stage','--',k).startswith('100644 ') and git('show',':'+k)==b,'index bytes')
    check(g('rev-parse','HEAD')==BASE,'base')
    git('commit','--only','-m','Register Wayformer nuPlan 7b supplementary analysis plan v2','--',*files)
    rev=g('rev-parse','HEAD')
    clean()
    tree(REPO,rev,files)
    privacy()
    remote(BASE)
    note('PUSH_BEGIN',rev)
    report=g('push','--porcelain','--no-follow-tags','--recurse-submodules=no','origin',rev+':'+REF)
    note('PUSH_RETURN',rev,report.replace(URL,'origin'))
    remote(rev)
    git('clone','--no-checkout','--depth=2','--single-branch','--branch','main','--no-tags',URL,str(verify_dir),at=D)
    check(g('remote','get-url','origin',at=verify_dir)==URL,'clone remote')
    tree(verify_dir,rev,files)
    clean()
    check(g('rev-parse','origin/main')==rev,'tracking ref')
    note('INDEPENDENT_CLONE_PASS',rev)
def note(*a):
    print(datetime.datetime.now().astimezone().isoformat(),*a,flush=True)
if __name__=='__main__':
    check(sys.argv[1:]==['register-private-v2'],'action')
    with (D/'registration_v2_01.txt').open('x',encoding='utf8',newline='\n') as log,contextlib.redirect_stdout(log):
        note('PROGRAM',H(Path(__file__).read_bytes()))
        try:run()
        except Exception as e:
            note('HOLD',type(e).__name__,str(e) if isinstance(e,RuntimeError) else getattr(e,'returncode',None))
            sys.exit(1)
