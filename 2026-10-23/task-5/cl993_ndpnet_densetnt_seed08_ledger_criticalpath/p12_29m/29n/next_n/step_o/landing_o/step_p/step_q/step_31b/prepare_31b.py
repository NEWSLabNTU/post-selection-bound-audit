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
ref={"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C7296":["cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md","a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"],"C7297":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AUDIT_29O.txt","51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"],"C7691":["cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md","6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"],"C7692":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt","3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"],"C7795":["cl_mainline_coord_resume_20261226/takeover/P12_REAL_ADMISSION_29Q6.md","679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b"],"C7796":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_REAL_ADMISSION_29Q6.txt","d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1"],"C7763":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/records/software.json","7ca9d5c9ed36289a3d2c8a1b81a7bba6f4b7747b48914b8b5eb4ec68d7c9e1fc"],"C7783":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/records/software_checks.txt","ac3197e87e4da894d4964584a93c33f8b4325abf2841e3100f7c55f10bc5e024"],"C7785":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/build_31b.py","ca6cd7ae61cb0a9f1f519b7d9071a4eb9c4ca67ce0abeb5b1a746972692b8067"],"C7784":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/records/build_31b.pre","0defccab2e0e31d52ba75fc68171a047c0367c6c46ae653960fbb32df911f4be"],"C7791":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/records/build_31b.post","716e9072fc97bff605499c13195e436cf9c77126ba4ad228a567de1c68f31414"],"C7761":["cl_mainline_coord_resume_20261226/takeover/records/owner_DT_ND_TERM_31A.json","4a1e0aef702ae6c544e1fc2f94b646a938c82fff2e8480f087047da960eff849"],"C7762":["cl_mainline_coord_resume_20261226/takeover/DT_TERM_31B_r2.md","e27f6432b51b313063864c614e329d534b1fc77a0d805776c5bb4c2a1665769e"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7770":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/variant/SOFTWARE.tsv","e8e921a1f0684999ec5d395d80c547e3eff74e98c3497f88897481dd4605f411"],"C7771":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/install_ready/contact_o.py","fd5e94730c549ed76b82accf8337ad83b423b20f971672b0a56a1db30b107e35"],"C7772":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/control_o.py.in","b5ff7b91bff7ce29291ff3cab4d8f39e76939c74d9b8e90819839c68f92e4082"],"C7773":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/custody_o.py","cb8a653ad2021e064ca927bde8e703f4ec7273b46ce5f344f3da9f1f3f6d4978"],"C7774":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/install_o.py.in","d222951a2cd882de565c6b82aa1a658ec2e257dd3c6cb5e083d2d04da593bcbb"],"C7775":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/install_ready/issue_o_r2.py","37e4918a0e865b04d3c6392df1de98f2b91a9f0cc7bc1e8146e8b2413eab522c"],"C7776":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/journal_o.py","e2c855c132d31e96eb197880065341ab8e0a46dfdac000a69856e7c27e08e068"],"C7777":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/variant/launch_dense.py","baa31c306a43e2386bfb775199eff04149e1d31474bd9a596f7a9c9911452f1a"],"C7778":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/pack_o.py","7c1c6828a850ae312a92bb40f66443dc246810802ab0b54bff5f614c72d0e38e"],"C7779":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/private_o.py","d8fc4ff65da2cbff56730319242817fa1a161c80b6bd42d905f4da5fb4b758aa"],"C7780":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/seal_o.py","fcf6cec345843e65ff4077a93711548255cbe2fd92c1a63950f7c37dc5fb505f"],"C7781":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/software_o.py","b93eddc116ee31900118916512f322f64a49937d568693d10c22aad99b8523ca"],"C7782":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b/work/tree_o.py","49d8d99421acbe30024c627ccbeb49bbcd93138a6c4eebb443a1c5252b857e5f"],"C0":["cl_mainline_coord_resume_20261226/takeover/DT_INSTALL_31B1.md","f6cd3ad049858f98d66daaa5027cd7695fcd28abb410f419bb4931b83dc068f8"],"CR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_INSTALL_31B1.txt","a3843e1597e65fddcb7c328ec886cf35e656cea3406d6af5778b3abd2ed65bbe"]}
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
    for k,v in [('C0','CR'),('C7296','C7297'),('C7691','C7692'),('C7795','C7796')]:
        lines=documents[v].decode('utf-8-sig').splitlines()
        eq('correspondence '+k,lines[1]=='draft sha256 after fill: '+ref[k][1] and lines[-1]=='RESULT: PASS',True)
    eq('in-memory negative',valid(documents['C7775']+b' ',issuer),False)
    eq("public claims count",len(ref)-2,31)
    eq("original file count",len(documents["C7770"].splitlines()),61)
    step='software'
    cfg=json.loads(documents['C7763'])
    eq('local role count',len(cfg['files']),17)
    for name,(rel,h) in cfg['files'].items():fixed(W/rel,h,'static '+name)
    eq('issuer',cfg['issuer']==issuer and cfg['contact']==ref['C7771'][1],True)
    eq('attempt',cfg['attempt']=='P12_DT_INSTALL_31B01' and cfg['domain']=='P12_DT_31B_AUDIT01',True)
    eq('declared budget',(cfg['forecast_at_4096']<=4<<20 and cfg['software_nodes']<=256),True)
    eq('wire software fields',(cfg['software'],cfg['transport'],cfg['software_nodes']),(483194,338490,126))
    eq('exact transmission source',documents['C7783'].decode('utf8').splitlines()[76]=='PC candidate 338490 '+cfg['request'],True)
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
        fixed(D6/'PLAN_PREP31.txt','ded45447eb136084a654527dcfdc07d5e838c50d8606563130d689b9c8c676ec','plan')
        fixed(Path(__file__),sys.argv[1],'self')
        prepare()
    except BaseException as err:
        print('HALT',step,type(err).__name__,getattr(err,'winerror',None))
        sys.exit(1)
