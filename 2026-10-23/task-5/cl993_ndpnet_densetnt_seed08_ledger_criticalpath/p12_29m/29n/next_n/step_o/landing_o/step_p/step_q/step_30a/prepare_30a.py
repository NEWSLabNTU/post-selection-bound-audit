"""PC-only new software audit. Does not invoke a wrapper, create an issue, or inspect another domain."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
from io import StringIO
import sys,os,json
D6=Path(__file__).resolve().parent
D5=D6
W=D5/'work'
T5=D5.parents[8]
I=W/'install_ready'
ref={"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7763":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/records/software.json","fa7209c35fff632b422dd53c21d4ba31d365a531e0630a0f1363d01c039acdb4"],"C7771":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/work/install_ready/contact_o.py","47fbcd386b2bae3d5d6128399b23c8a4adeb2fb12c1ba23265b279ed32cb82e8"],"C7775":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/work/install_ready/issue_o_r2.py","373bfd9c2e56c91a1c64c130c79a91c681a43f102ef96bdaaea44e62129905a9"],"C7783":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/records/software_checks.txt","b6236028f89b79ab57f246fe2e443dc5f1a00d5351088c0dac02531b58b7cb49"],"C7691":["cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md","6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"],"C7692":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt","3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"],"C7296":["cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md","a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"],"C7297":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt","51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"],"C0":["cl_mainline_coord_resume_20261226/takeover/DT_PREP_30A1.md","2bb62a6ab31eac50d2011ca8268de51769b27af4a50b8483b90cfb539a933b28"],"CR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_PREP_30A1.txt","b6954425853029999aa00e5046bc14030ce103749470555e5f0e5815fc3ae922"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C8203":["cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"],"C8204":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt","d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"],"C8131":["cl_mainline_coord_resume_20261226/takeover/DT_BUSINESS_30A_r2.md","e95d889f63fdba8594a332c6179ffc037675b65c5ceff40284acddc0d45611b2"],"C8132":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_BUSINESS_30A_r2.txt","fbc07659edeb68208f310abdf9d09bf5c92f0dce4deebb917a7ebaa65c935fdd"],"C8201":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/records/control.json","3ab356a269ae67ed9ee96981c7f42abf1a9d7f83744bb2c00cc1127080e8d93a"],"C8122":["cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt","7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd"]}
issuer=ref['C7775'][1]
step='start'
def sha(b):return sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def valid(b,h):
    return type(b) is bytes and type(h) is str and len(h)==64 and sha(b)==h
def fixed(f,h,label):
    b=f.read_bytes()
    eq(label,f.resolve(strict=True)==f and valid(b,h),True)
    return b
def setup():
    global step
    step='reference'
    documents={}
    for k in ['CR','C0']+[x for x in ref if x not in ('CR','C0')]:
        name,pin=ref[k]
        documents[k]=fixed(T5/name,pin,k)
    for k,v in [('C0','CR'),('C7296','C7297'),('C7691','C7692'),('C8203','C8204'),('C8131','C8132')]:
        lines=documents[v].decode('utf-8-sig').splitlines()
        eq('correspondence '+k,lines[1]=='draft sha256 after fill: '+ref[k][1] and lines[-1]=='RESULT: PASS',True)
    eq('in-memory negative',valid(documents['C7775']+b' ',issuer),False)
    step='software'
    cfg=json.loads(documents['C7763'])
    for name,(rel,h) in cfg['files'].items():fixed(W/rel,h,'static '+name)
    eq('issuer',cfg['issuer']==issuer and cfg['contact']==ref['C7771'][1],True)
    eq('attempt',cfg['attempt']=='P12_DT_INSTALL_30A01' and cfg['domain']=='P12_DT_30A_AUDIT01',True)
    eq('declared budget',(cfg['forecast_at_4096']<=4<<20 and cfg['software_nodes']<=256),True)
    eq('wire software fields',(cfg['software'],cfg['transport'],cfg['software_nodes']),(422712,296441,121))
    eq('exact transmission source',documents['C7783'].decode('utf8').splitlines()[71]=='PC candidate 296441 '+cfg['request'],True)
    eq('fixed environment',Path(sys.executable)==T5/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    sys.path.insert(0,str(I))
    import issue_o_r2 as u
    u.z.flags()
    eq('origin',Path(u.__file__)==I/'issue_o_r2.py' and u.T==T5,True)
    eq('source',u.z.ATTEMPT==cfg['attempt'] and u.j.DOMAIN==cfg['domain'] and
        u.j.BASE==cfg['wrapper'] and u.j.PIN==cfg['request'],True)
    return u,cfg
def absent(path):
    try:os.lstat(path)
    except FileNotFoundError:return True
    return False
def prepare():
    global step
    u,cfg=setup()
    p,j,z,x=u.p,u.j,u.z,u.x
    step='new-only'
    user=p.s.owner()
    root=p.private_root(user)
    support=u.section(user)
    eq('fixed local domain',root.parent==W and support.parent==W and root!=support,True)
    empty=absent(root)
    eq('fresh instance',empty,True)
    eq('support available',absent(support),True)
    captured=StringIO()
    if empty:
        step='exclusive-creation'
        with redirect_stdout(captured),redirect_stderr(captured):
            p.main()
    step='holder-check'
    with x.locked() as (actual,who):
        eq('current-holder',actual==root and who==user,True)
        data=z.opening(actual,who)
        eq('full payload',len(data)==cfg['transport'] and sha(data)==cfg['request'],True)
        eq('original check',sha(x.read(actual,who,'ssh_log.py'))==cfg['wrapper'],True)
        eq('empty audit',x.history(root/'ssh_log',user,0)==([],b''),True)
        step='support'
        p.folder(support,user)
        with p.held(support,user):
            p.write(support/'preparation.out',captured.getvalue().encode('utf8'),user)
            eq('private transcript',x.read(support,user,'preparation.out')==captured.getvalue().encode('utf8'),True)
    step='prior-unused'
    facts=z.software_only()
    eq('ready empty instance',facts==dict(key=z.KEY,bytes=cfg['transport'],request=j.PIN,
                                         wrapper=j.BASE,used=False,timeout=180),True)
    print('INITIALIZED' if empty else 'EXISTING VERIFIED','NO RESERVATION OR DISPATCH')
if __name__=='__main__':
    try:
        fixed(D6/'PLAN_PREP30.txt','2ad04542e0864030aa70a5b46f27c77a9d525a801bcfdf6a1b37b45f0cf7005e','plan')
        fixed(Path(__file__),sys.argv[1],'self')
        prepare()
    except BaseException as err:
        print('HALT',step,type(err).__name__,getattr(err,'winerror',None))
        sys.exit(1)
