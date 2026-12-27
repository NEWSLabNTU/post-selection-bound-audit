"""One-time private registration. No field data or other objects in the diff."""
from pathlib import Path
import os,sys,hashlib,datetime,subprocess,re,json,urllib.request,urllib.error,contextlib
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def check(v,msg):
    if not v:raise RuntimeError(msg)
p=D/'offline_cal01.py'
b=p.read_bytes()
check(H(b)=='c25fbb7eaa8252961f119c56377012e294fcf9d3364f849e40099bb289266d85','offline')
ns={'__file__':str(p),'__name__':'source'}
exec(compile(b,str(p),'exec'),ns)
T,M,BASE,TITLE=[ns[k] for k in ('T','OPS','PARENT','TITLE')]
REPO=T/'cl141_timestamp_repo/repo'
URL='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
REF='refs/heads/main'
UID='01a29c46-45e8-7eb1-ae35-6a10ad0d5310'
def inventory():
    raw=ns['raw'](M/'OWNER_PUSH_CAL_AND_K7_20261222.json')
    check(H(raw)=='354cc8f7d35f5467182040dbc6cfc1c0167ddca6bdd0032c7082b1aa6f7a3bc6','owner document')
    doc=json.loads(raw)['item']
    check(doc['type']=='userMessage' and doc['id']==UID,'owner identity')
    reply=json.JSONDecoder().raw_decode(doc['content'][0]['text'].split('<send_user_message_question_reply>',1)[1].lstrip())[0][0]
    check(reply['answer']=='批准这两件独立私有登记，保留 E[AM]' and 'call_a1201e1047d84eb58d26b5147495d712' in reply['questionItemId'] and ns['PINS'][ns['NAME']][1] in reply['question'],'first answer')
    last=ns['raw'](D.parent/'timestamp_pc01/registration_v2_01.txt')
    check(H(last)=='c4f3c9c462a24e93826edb7a48ab652e31a80194af064283017eb1a3587c72d1' and last.splitlines()[-1].endswith(BASE.encode()),'prior receipt')
    data=ns['readset'](ns['DEST'])
    check(data==ns['readset'](ns['ORIGINAL']) and ns['raw'](M/ns['NAME'])==data[ns['NAME']],'staged')
    note('ONLY_TWO',BASE,TITLE,[(k,len(v),H(v)) for k,v in data.items()])
    return data
def verify_approval(name,pin,claims):
    check([name,pin,claims]==["WF7B_CAL_PRIVATE_REGISTRATION_20261222","18679a985396eadfac5258e889cabd5782f13ad04392f0647787e648486e4be5","55ccc406e891a47caf46b1623dcd902e021dfab2a91413a5fab1b256afb62edc"],'approved order')
    check(re.fullmatch('[a-zA-Z0-9_-]+',name) and all(re.fullmatch('[0-9a-f]{64}',s) for s in (pin,claims)),'grant args')
    body=ns['raw'](M/(name+'.md'))
    proof=ns['raw'](M/('CLAIMS_'+name+'.txt'))
    check(H(body)==pin and H(proof)==claims,'approval')
    check(('draft sha256 after fill: '+pin) in proof.decode().splitlines() and proof.strip().endswith(b'RESULT: PASS'),'claims')
    paths=re.findall(r'^C(\d+) \| sha \| T5\\([^|]+) \| ([a-f0-9]{64})$',body.decode().split('```claims')[-1].replace('\r',''),re.M)
    check([int(k) for k,_,_ in paths]==list(range(1,21)),'approval list')
    bound=set()
    for k,r,d in paths:
        f=T/r
        check(f.resolve(strict=True).is_relative_to(T) and H(ns['raw'](f))==d,'source '+k)
        bound.add(d)
    check({v[1] for v in ns['PINS'].values()}<=bound,'approved contents')
    note('AUTH',pin,claims,UID,'20/20')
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
def run(grant):
    data=inventory()
    verify_approval(*grant)
    files={TITLE+'/'+k:b for k,b in data.items()}
    clean()
    check(g('rev-parse','HEAD')==BASE and g('config','--get','core.autocrlf')=='false','base or newlines')
    check(not g('ls-tree',BASE,'--',TITLE) and not os.path.lexists(REPO/TITLE),'unused')
    privacy()
    remote(BASE)
    verify_dir=D/'clone_cal_01'
    check(not os.path.lexists(verify_dir),'clone dir')
    (REPO/TITLE).mkdir()
    for k,b in files.items():
        with (REPO/k).open('xb') as o:check(o.write(b)==len(b),'write')
    git('add','--',*files)
    check(g('diff','--cached','--name-status','--no-renames').splitlines()==sorted('A\t'+k for k in files),'index diff')
    for k,b in files.items():
        check(g('ls-files','--stage','--',k).startswith('100644 ') and git('show',':'+k)==b,'index bytes')
    check(g('rev-parse','HEAD')==BASE,'base')
    git('commit','--only','-m','Register Wayformer nuPlan 7b calibration and cosine analysis plan v1','--',*files)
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
    check(g('rev-parse',rev+'^{tree}',at=verify_dir)==g('rev-parse',rev+'^{tree}'),'clone tree')
    clean()
    check(g('rev-parse','origin/main')==rev,'tracking ref')
    note('INDEPENDENT_CLONE_PASS',rev)
def note(*a):
    print(datetime.datetime.now().astimezone().isoformat(),*a,flush=True)
if __name__=='__main__':
    check(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,'interpreter')
    if sys.argv[1:]==['offline']:
        inventory()
        verify_approval(*["WF7B_CAL_PRIVATE_REGISTRATION_20261222","18679a985396eadfac5258e889cabd5782f13ad04392f0647787e648486e4be5","55ccc406e891a47caf46b1623dcd902e021dfab2a91413a5fab1b256afb62edc"])
        check(not any(os.path.lexists(D/t) for t in ['registration_cal_01.txt','clone_cal_01']),'unused')
        note('OFFLINE ONLY, no repository or network')
    else:
        check(len(sys.argv)==5 and sys.argv[1]=='register-private-cal-v1','action')
        with (D/'registration_cal_01.txt').open('x',encoding='utf8',newline='\n') as log,contextlib.redirect_stdout(log):
            note('PROGRAM',H(Path(__file__).read_bytes()))
            try:run(sys.argv[2:])
            except Exception as e:
                note('HOLD',type(e).__name__,str(e) if isinstance(e,RuntimeError) else getattr(e,'returncode',None))
                sys.exit(1)
